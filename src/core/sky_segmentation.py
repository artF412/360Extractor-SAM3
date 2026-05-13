import cv2
import numpy as np
import torch
from PIL import Image
from transformers import SegformerImageProcessor, SegformerForSemanticSegmentation
from utils.logger import logger

# ADE20K class indices
_SKY_CLASS_ID = 2
_TREE_CLASS_ID = 4
_MODEL_NAME = "nvidia/segformer-b5-finetuned-ade-640-640"


class SkySegmentationService:
    """Segformer-b5 semantic masking (sky, vegetation) for photogrammetry dataset cleanup."""

    def __init__(self, mask_sky=True, mask_vegetation=False):
        self.mask_classes = []
        if mask_sky:
            self.mask_classes.append(_SKY_CLASS_ID)
        if mask_vegetation:
            self.mask_classes.append(_TREE_CLASS_ID)

        if torch.backends.mps.is_available():
            self.device = "mps"
        elif torch.cuda.is_available():
            self.device = "cuda"
        else:
            self.device = "cpu"
            logger.warning("No GPU detected — sky segmentation will be slow on CPU.")

        logger.info(f"Loading sky segmentation model ({_MODEL_NAME}) on {self.device}...")
        try:
            self.processor = SegformerImageProcessor.from_pretrained(_MODEL_NAME)
            self.model = (
                SegformerForSemanticSegmentation
                .from_pretrained(_MODEL_NAME)
                .to(self.device)
                .eval()
            )
            logger.info(f"✅ Sky segmentation model loaded on {self.device}")
        except Exception as e:
            logger.error(f"Failed to load sky segmentation model: {e}")
            self.processor = None
            self.model = None

    def _to_pil(self, image_bgr: np.ndarray) -> Image.Image:
        return Image.fromarray(cv2.cvtColor(image_bgr, cv2.COLOR_BGR2RGB))

    def process_image(self, image_bgr: np.ndarray) -> np.ndarray:
        """
        Returns a hard mask matching the YOLO convention:
          255 = keep (not sky), 0 = masked (sky).
        Falls back to all-white mask if model is unavailable.
        """
        if self.model is None:
            h, w = image_bgr.shape[:2]
            return np.full((h, w), 255, dtype=np.uint8)

        return self.process_batch([image_bgr])[0]

    def process_batch(self, images_bgr: list) -> list:
        """
        Returns a list of hard masks (255=keep, 0=sky) for each input image.
        All images in the batch are expected to be the same resolution,
        which is guaranteed by the reprojection pipeline.
        """
        if self.model is None or not images_bgr:
            return [np.full(img.shape[:2], 255, dtype=np.uint8) for img in images_bgr]

        h, w = images_bgr[0].shape[:2]
        pil_images = [self._to_pil(img) for img in images_bgr]

        inputs = self.processor(images=pil_images, return_tensors="pt").to(self.device)
        with torch.no_grad():
            logits = self.model(**inputs).logits  # (B, 150, Hf, Wf)

        # Upsample one image at a time — batch upsample to 2048×2048 exceeds INT_MAX
        masks = []
        for i in range(logits.shape[0]):
            upsampled = torch.nn.functional.interpolate(
                logits[i:i+1], size=(h, w), mode="bilinear", align_corners=False
            )  # (1, 150, H, W)
            seg = upsampled.argmax(dim=1).squeeze().cpu().numpy()
            combined = np.zeros(seg.shape, dtype=bool)
            for cls_id in self.mask_classes:
                combined |= (seg == cls_id)
            hard_mask = np.where(combined, 0, 255).astype(np.uint8)
            masks.append(hard_mask)

        return masks

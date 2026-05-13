# Settings and Configuration Guide

This guide explains the various settings available in the 360 Extractor Pro GUI and how to use JSON configuration files for batch processing and CLI mode.

## Core Settings

*   **Extraction Interval:** Choose how often to extract frames.
    *   *Seconds:* Good for time-based sampling (e.g., every 1.0s).
    *   *Frames:* Good for exact frame stepping (e.g., every 30 frames).
*   **Camera Count:** Number of virtual pinhole cameras (2-36).
*   **Camera Layout:** Select the geometric arrangement of cameras.
    *   *Ring:* Evenly spaced along the horizon.
    *   *Cube Map:* Fixed 6 cameras (Front, Right, Back, Left, Up, Down). Ignores camera count (forces 6).
    *   *Fibonacci:* Evenly distributed on a sphere.
*   **Camera Inclination:** Adjust the vertical tilt of horizontal cameras.
    *   *Standard (0°):* Horizon level.
    *   *High / Perch (-20°):* Tilted down (good for cameras on a high stick).
    *   *Low / Ground (+20°):* Tilted up (good for low-angle captures).

## Export Settings

*   **Image Format:** `jpg`, `png`, `tiff`, or `exr`.
    *   *JPG:* Lossy compression. Configurable quality (1-100). Best for storage efficiency.
    *   *PNG:* Lossless compression. Good balance of quality and size.
    *   *TIFF:* Uncompressed lossless. Best for archival or post-processing pipelines.
    *   *EXR:* 32-bit HDR float format. Required for VFX/compositing pipelines (Nuke, Blender, etc.).
*   **Output Folder:** Destination directory for processed images. Defaults to a `<videoname>_processed` subfolder next to the source file.
*   **File Naming:** See [File Naming](#file-naming) section below.

## Advanced Processing

*   **Blur Filter:**
    *   *Enable:* Toggle the blur detection system.
    *   *Threshold:* Adjust sensitivity (0-1000). Higher values are stricter (require sharper images). Default is 100.
    *   *Smart Mode:* Adaptive threshold — dynamically adjusts based on the rolling average sharpness of recent frames. Automatically forces acceptance if too many consecutive frames are skipped.
    *   *Analyze Selected Video (GUI Only):* Click this button to scan a sample frame from the current video. It calculates the sharpness and recommends an optimal threshold value.

*   **AI Operator Removal (YOLO):**
    *   *None:* No AI processing.
    *   *Skip Frame:* Discard frames where a target is detected.
    *   *Generate Mask:* Create a mask file alongside each image for inpainting in photogrammetry software.
    *   *Detection Targets:* Choose from preset groups (Humans, Vehicles, Plants) or type custom COCO class names (e.g., `dog, umbrella, cup`).
    *   *Invert Masks:* When enabled (default), mask convention is Black=Target, White=Keep — standard for RealityScan/COLMAP.
    *   *Soft Mask:* Uses probabilistic alpha values instead of hard edges. Produces smoother mask boundaries at the cost of precision.
    *   *Confidence Level:* Detection confidence threshold (0.01–1.0). Lower values detect more objects but increase false positives. Default is 0.25.

*   **Sky Masking (Segformer-b5):**
    *   *Enable Sky Masking:* Uses `nvidia/segformer-b5-finetuned-ade-640-640` to detect and mask sky regions (ADE20K class 2). Downloads model on first use (~340 MB).
    *   *Enable Vegetation Masking:* Masks trees and vegetation (ADE20K class 4) using the same model.
    *   Sky and vegetation masks are combined with YOLO masks when both are active.
    *   **GPU strongly recommended** — CPU inference is significantly slower for Segformer.

*   **Post-Processing:**
    *   *High Quality (Lanczos):* Uses Lanczos4 interpolation during equirectangular reprojection instead of bilinear. Produces sharper edges at the cost of slightly higher processing time.
    *   *Enable Sharpening:* Applies unsharp mask after reprojection. Useful for recovering softness introduced by reprojection.
    *   *Strength:* Sharpening intensity (0.0–2.0). Default is 0.5.

*   **Intelligent Keyframing (Adaptive Interval):**
    *   *Enable:* Toggle adaptive extraction.
    *   *Motion Threshold:* Sensitivity (0.0–10.0). Higher values require more motion between frames to trigger extraction. Default is 0.5.

*   **Export GPS/IMU:** Extracts GPS and IMU telemetry from the video (GoPro GPMF, DJI, Qoocam GPX sidecar) and embeds coordinates into the EXIF data of each output image.

## File Naming

The application supports three naming conventions:

| Mode | Image | Mask |
|------|-------|------|
| **RealityScan** | `video_frame000001_View_0.jpg` | `video_frame000001_View_0.jpg.mask.png` |
| **Simple Suffix** | `video_frame000001_View_0.jpg` | `video_frame000001_View_0_mask.png` |
| **Custom** | User-defined pattern | User-defined pattern |

### Custom Pattern Placeholders:
- `{filename}` — Original video name (no extension)
- `{frame}` — 6-digit zero-padded frame number
- `{camera}` — Camera name (e.g., `View_0`, `Front`, `Back`)
- `{ext}` — File extension including the dot (e.g., `.jpg`)
- `{image_name}` — Full image filename (mask patterns only)

---

## Configuration Files (JSON)

You can define job settings in a JSON file for reuse or complex configurations. CLI arguments override settings found in the configuration file.

### Structure Example (`config.json`):

```json
{
    "input": "videos/holiday.mp4",
    "output": "processed/holiday",
    "interval": 2.0,
    "format": "png",
    "camera_count": 6,
    "active_cameras": [0, 1, 2, 3],
    "resolution": 2048,
    "quality": 100,
    "ai_mode": "Generate Mask",
    "ai_detect_humans": true,
    "ai_detect_vehicles": false,
    "sky_masking_enabled": true,
    "vegetation_masking_enabled": false,
    "adaptive": false,
    "naming_mode": "realityscan"
}
```

# CLI Mode Documentation

This document provides detailed information about using the 360 Extractor Pro in headless mode. This is ideal for automation or server environments.

## Overview

Run the application in headless mode by providing the `--input` argument or a configuration file.

> **Note on Flags:** Boolean flags (like `--ai-mask`, `--ai-skip`, `--adaptive`, `--export-telemetry`) are toggles. Including them enables the feature; they do not take a value (e.g., use `--ai-mask`, not `--ai-mask true`).

## Visual Progress

The CLI displays a real-time progress bar (via `tqdm`) showing the completion percentage and estimated time remaining for both individual files and the entire batch.

## Basic Syntax

```bash
python src/main.py --input <video_path> --output <output_dir> [options]
```

## CLI Arguments Reference

| Flag | Description | Default |
| :--- | :--- | :--- |
| `--input`, `-i` | Path to input video file or directory. **(Required)** | — |
| `--output`, `-o` | Path to output directory. | `./output` |
| `--config` | Path to a JSON configuration file. | — |
| `--interval` | Extraction interval in seconds. | `1.0` |
| `--format` | Output image format: `jpg`, `png`, `tiff`, or `exr`. | `jpg` |
| `--camera-count` | Number of virtual cameras (2-36). | `6` |
| `--active-cameras` | Comma-separated list of camera indices to extract (e.g., `0,2,4`). | All |
| `--resolution` | Output image resolution in pixels (width = height). | `2048` |
| `--layout` | Camera layout mode: `ring`, `cube`, or `fibonacci`. | `ring` |
| `--quality` | JPEG quality (1-100). Only applies to `--format jpg`. | `95` |
| `--ai-mask` | Enable YOLO AI masking (Generate Mask) for operator removal. | `False` |
| `--ai-skip` | Enable YOLO AI frame skipping (discard frames with targets). | `False` |
| `--ai` | Alias for `--ai-mask` (backward compatibility). | `False` |
| `--targets` | Comma-separated target groups: `humans`, `vehicles`, `plants`. | `humans` |
| `--custom-classes` | Custom COCO class names to detect (e.g., `dog,umbrella`). | — |
| `--sky-mask` | Enable Segformer-b5 sky masking (ADE20K class 2). Downloads model on first use. | `False` |
| `--vegetation-mask` | Enable Segformer-b5 vegetation/tree masking (ADE20K class 4). | `False` |
| `--adaptive` | Enable intelligent keyframing (skip static scenes). | `False` |
| `--motion-threshold` | Sensitivity for adaptive motion detection (0.0–10.0). | `0.5` |
| `--export-telemetry` | Extract GPS/IMU metadata and embed it into output images (EXIF). | `False` |
| `--naming-mode` | Naming convention: `realityscan`, `simple`, or `custom`. | `realityscan` |
| `--image-pattern` | Custom image filename pattern (e.g., `{filename}_{frame}`). | — |
| `--mask-pattern` | Custom mask filename pattern (e.g., `{image_name}_mask`). | — |

## Examples

### 1. Basic Extraction
Extract frames every 1.0 seconds from a video.
```bash
python src/main.py --input videos/trip.mp4 --output frames/trip --interval 1.0
```

### 2. Selective Cameras
Extract only cameras 0 and 2 from a standard 6-camera ring layout.
```bash
python src/main.py --input videos/trip.mp4 --output frames/trip --active-cameras "0,2"
```
*Camera indices for 6-camera ring: 0=View_0, 1=View_1, … 5=View_5. For cube layout: 0=Front, 1=Right, 2=Back, 3=Left, 4=Up, 5=Down.*

### 3. Using a Config File
Run a job defined in a JSON file.
```bash
python src/main.py --config my_job.json
```

### 4. YOLO Operator Removal
Generate masks for humans and vehicles.
```bash
python src/main.py --input videos/trip.mp4 --output frames/trip \
  --ai-mask --targets humans,vehicles
```

### 5. Sky + Vegetation + YOLO (Full Masking Pipeline)
Recommended setup for photogrammetry dataset cleanup.
```bash
python src/main.py --input videos/trip.mp4 --output frames/trip \
  --ai-mask --targets humans \
  --sky-mask --vegetation-mask
```

### 6. EXR Output for VFX Pipelines
Export 32-bit HDR images for use in Nuke, Blender, or DaVinci Resolve.
```bash
python src/main.py --input videos/trip.mp4 --output frames/trip \
  --format exr --camera-count 6
```

### 7. High-Volume Batch with Adaptive Keyframing
Process all videos in a directory, skipping static frames.
```bash
python src/main.py --input videos/ --output frames/ \
  --interval 0.5 --adaptive --motion-threshold 0.3
```

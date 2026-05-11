# 360 Extractor Pro

High-performance desktop application and command-line tool for 360° video and image preprocessing. This tool generates optimized datasets for Gaussian Splatting and photogrammetry (COLMAP, RealityScan) by converting equirectangular media into rectilinear pinhole views and removing operators using AI.

> **v2.5.0** - Premium UI/UX overhaul with adaptive preview resolution, glassmorphism theme, and **native 360° image support**.

## Fork Notice

This project is a modified fork of 360Extractor by Nicolas Diolez:
https://github.com/nicolasdiolez/360Extractor

This fork adds a SAM3-based masking/removal pipeline for sky, trees,
and selected objects.

The original project is licensed under AGPL-3.0.
This modified version is also distributed under AGPL-3.0.

SAM3 is distributed under Meta's SAM License.

## Key Features

- **360° to Rectilinear:** Reproject equirectangular video and images to pinhole views with configurable FOV and overlap.
- **Dual Interface:** Graphical UI for ease of use and CLI for automation.
- **Advanced Control:** Multiple layouts (Ring, Cube Map, Fibonacci), inclination settings, and selective camera extraction.
- **AI-Powered:** Automatic operator/object removal (supports 80 COCO classes like humans, vehicles, plants) with adjustable confidence, mask inversion, and intelligent motion-based keyframing.
- **Metadata Integration:** Extract GPS/IMU data (GoPro, Insta360, DJI) and embed into EXIF.
- **Quality Control:** Automatic blur detection, filtering, and optional **Lanczos interpolation** for maximum sharpness.
- **AI-Powered Masking:** Next-gen operator removal with **Native Softness** (probabilistic alpha blending) for seamless photogrammetry integration.

## Installation

1.  **Clone the repository**
2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
3.  **Verify environment:**
    ```bash
    python3 check_env.py
    ```

## Quick Start

### GUI Mode
Launch the graphical interface for interactive processing:
```bash
python3 src/main.py
```

### CLI Mode
Process videos via command line for automation:
```bash
python3 src/main.py --input <video_path> --output <output_dir> --interval 1.0
```

## Documentation

For detailed information on configuration and usage, please refer to:

- 🖥️ **[GUI & Settings Guide](docs/SETTINGS.md)**: Detailed explanation of all processing parameters, layout modes, AI filters, and JSON configuration.
- ⌨️ **[CLI Reference](docs/CLI.md)**: Complete list of command-line arguments, flags, and automation examples.

## Author

**Nicolas Diolez**

Modified fork maintained by **artF412**.

## License

This project is licensed under the **GNU Affero General Public License v3.0 (AGPL-3.0)**.
Required by usage of YOLO26 (Ultralytics). See [LICENSE](LICENSE) for details.

SAM3 is distributed separately under Meta's SAM License. Review the SAM3
license terms before downloading, redistributing, or modifying SAM3 materials.

## Credits

Original project: **Nicolas Diolez** - https://github.com/nicolasdiolez/360Extractor

Special thanks to **Ultralytics** (YOLO26), **Meta** (SAM3), **The Qt Company** (PySide6), and **OpenCV**.

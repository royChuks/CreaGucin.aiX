# CreaGucin.aiX

AI-powered mobile business application for intelligent media compression and pattern recognition.

## Version: 0.1
## Author: royChuks

## Features

- **Media Capture**: Photo, video, and document scanning
- **AI Compression**: Intelligent compression with quality preservation
- **Pattern Recognition**: ML-based visual pattern analysis
- **OCR**: Text extraction from images and videos
- **Secure Storage**: Encrypted local storage with optional cloud sync

## Requirements

See `requirements.txt` for full dependencies.

## Installation

### For Desktop Development
1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python main.py
```

### For Android Build
See [Android Build Guide](docs/android_build_guide.md) for detailed instructions on building APK with Buildozer.

**Quick start (Linux/WSL2)**:
```bash
pip install buildozer
buildozer android debug
buildozer android deploy run
```

## Project Structure

- `main.py` - Application entry point
- `src/app/` - Core application code
- `src/ui/` - UI screens and widgets
- `src/core/` - Camera and gallery management
- `src/ai_ml/` - AI/ML modules for compression and pattern recognition
- `src/storage/` - Data storage management
- `config/` - Configuration files
- `data/` - Application data storage

## License

Copyright © 2025 royChuks

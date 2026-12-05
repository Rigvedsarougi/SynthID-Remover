# SynthID Remover

Python toolkit for image metadata cleaning and privacy. **Despite the repository name, this tool does not remove or verify Google SynthID pixel watermarks.**

[![Tests](https://github.com/Rigvedsarougi/SynthID-Remover/actions/workflows/tests.yml/badge.svg)](https://github.com/Rigvedsarougi/SynthID-Remover/actions/workflows/tests.yml)
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Rigvedsarougi/SynthID-Remover/blob/main/notebooks/ImageMeta_Cleaner.ipynb)

## Features
- Batch CLI and Google Colab upload/download
- Removes conventional EXIF, GPS, XMP and PNG text metadata
- Preserves displayed orientation and transparency
- Lossless PNG encoding; avoids overwriting CLI outputs

## Installation
```bash
git clone https://github.com/Rigvedsarougi/SynthID-Remover.git
cd SynthID-Remover
pip install -r requirements.txt
```

## Usage
```bash
python -m src.cleaner input/photo.jpg --output-dir output
python -m src.cleaner input/*.png --output-dir output
```

## Tests
```bash
python -m unittest discover -s tests
```

## Limitations
SynthID is embedded in pixels. Metadata removal does not guarantee removal of AI labels or watermarks. Re-encoding may discard color profiles and provenance credentials. RGB/RGBA conversion can change high-bit-depth or color-managed images. Animated images are unsupported. Keep original files and disclose AI-generated content when required.

## License
MIT.

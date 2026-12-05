"""Remove conventional image metadata, not pixel watermarks."""
import argparse
from pathlib import Path
from PIL import Image, ImageOps

def clean_image(source, destination):
    source, destination = Path(source), Path(destination)
    if source.resolve() == destination.resolve():
        raise ValueError("Source and destination must differ.")
    with Image.open(source) as original:
        if getattr(original, "n_frames", 1) != 1:
            raise ValueError("Multi-frame images are unsupported.")
        img = ImageOps.exif_transpose(original)
        mode = "RGBA" if "A" in img.getbands() or "transparency" in img.info else "RGB"
        img = img.convert(mode)
        clean = Image.frombytes(mode, img.size, img.tobytes())
        destination.parent.mkdir(parents=True, exist_ok=True)
        clean.save(destination, format="PNG")
    return destination

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", nargs="+", type=Path)
    parser.add_argument("--output-dir", type=Path, default=Path("output"))
    args = parser.parse_args()
    for source in args.inputs:
        target = args.output_dir / f"{source.stem}_cleaned.png"
        i = 0
        while target.exists():
            i += 1
            target = args.output_dir / f"{source.stem}_cleaned_{i}.png"
        print(clean_image(source, target))

if __name__ == "__main__":
    main()

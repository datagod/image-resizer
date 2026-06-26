#!/usr/bin/env python3
"""Resize all images in a folder and save them to a Processed subfolder."""

import argparse
import sys
from pathlib import Path

from PIL import Image

SUPPORTED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".tif", ".tiff", ".gif"}
JPEG_EXTENSIONS = {".jpg", ".jpeg"}
QUALITY_FORMATS = {".jpg", ".jpeg", ".webp"}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Resize images in a folder and save them to a Processed subfolder."
    )
    parser.add_argument(
        "folder",
        nargs="?",
        default=".",
        help="Target folder containing images (default: current directory)",
    )
    parser.add_argument(
        "-w",
        "--width",
        type=int,
        default=1600,
        help="Target width in pixels, height scales proportionally (default: 1600)",
    )
    parser.add_argument(
        "-q",
        "--quality",
        type=int,
        default=90,
        help="Output quality for JPEG/WebP, 1-100 (default: 90)",
    )
    return parser.parse_args()


def is_image(path: Path) -> bool:
    return path.is_file() and path.suffix.lower() in SUPPORTED_EXTENSIONS


def resize_image(src: Path, dst: Path, width: int, quality: int) -> None:
    with Image.open(src) as img:
        if img.width <= width:
            resized = img.copy()
        else:
            height = max(1, round(img.height * width / img.width))
            resized = img.resize((width, height), Image.Resampling.LANCZOS)

        if resized.mode in ("RGBA", "LA", "P") and dst.suffix.lower() in JPEG_EXTENSIONS:
            resized = resized.convert("RGB")

        save_kwargs: dict = {}
        suffix = dst.suffix.lower()
        if suffix in QUALITY_FORMATS:
            save_kwargs["quality"] = quality
            if suffix in JPEG_EXTENSIONS:
                save_kwargs["optimize"] = True

        resized.save(dst, **save_kwargs)


def main() -> int:
    args = parse_args()

    if args.width < 1:
        print("Error: width must be at least 1.", file=sys.stderr)
        return 1
    if not 1 <= args.quality <= 100:
        print("Error: quality must be between 1 and 100.", file=sys.stderr)
        return 1

    folder = Path(args.folder).resolve()
    if not folder.is_dir():
        print(f"Error: folder not found: {folder}", file=sys.stderr)
        return 1

    output_dir = folder / "Processed"
    output_dir.mkdir(exist_ok=True)

    images = sorted(
        p for p in folder.iterdir() if is_image(p) and p.parent == folder
    )

    if not images:
        print(f"No images found in {folder}")
        return 0

    processed = 0
    for src in images:
        dst = output_dir / src.name
        try:
            resize_image(src, dst, args.width, args.quality)
            processed += 1
            print(f"OK  {src.name} -> Processed/{src.name}")
        except Exception as exc:
            print(f"FAIL {src.name}: {exc}", file=sys.stderr)

    print(f"\nDone. {processed}/{len(images)} image(s) saved to {output_dir}")
    return 0 if processed == len(images) else 1


if __name__ == "__main__":
    raise SystemExit(main())
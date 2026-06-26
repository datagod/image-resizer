#!/usr/bin/env python3
"""Generate a before/after demo image for the README."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).parent / "demo.png"
ORIGINAL_SIZE = (3840, 2160)
TARGET_WIDTH = 1600
TARGET_HEIGHT = round(ORIGINAL_SIZE[1] * TARGET_WIDTH / ORIGINAL_SIZE[0])
PREVIEW_HEIGHT = 360
PADDING = 40
GAP = 30
HEADER = 56
FOOTER = 44


def make_sample(width: int, height: int) -> Image.Image:
    img = Image.new("RGB", (width, height))
    draw = ImageDraw.Draw(img)
    for y in range(height):
        ratio = y / max(height - 1, 1)
        r = int(30 + 180 * ratio)
        g = int(90 + 80 * (1 - ratio))
        b = int(200 - 120 * ratio)
        draw.line([(0, y), (width, y)], fill=(r, g, b))

    block = max(24, width // 28)
    for x in range(0, width, block * 2):
        for y in range(0, height, block * 2):
            draw.rectangle([x, y, x + block - 2, y + block - 2], fill=(255, 255, 255, 40))
            draw.rectangle(
                [x + block, y + block, x + block * 2 - 2, y + block * 2 - 2],
                fill=(0, 0, 0, 40),
            )

    draw.rectangle([width // 10, height // 10, width * 9 // 10, height * 9 // 10], outline="white", width=max(4, width // 400))
    draw.ellipse(
        [width * 3 // 10, height * 3 // 10, width * 7 // 10, height * 7 // 10],
        fill=(255, 210, 80),
        outline="white",
        width=max(4, width // 400),
    )
    return img


def load_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for name in ("arial.ttf", "segoeui.ttf", "calibri.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def add_label(canvas: Image.Image, box: tuple[int, int, int, int], title: str, subtitle: str) -> None:
    draw = ImageDraw.Draw(canvas)
    title_font = load_font(28)
    sub_font = load_font(20)
    draw.text((box[0], box[1] - 34), title, fill=(30, 30, 30), font=title_font)
    draw.text((box[0], box[3] + 8), subtitle, fill=(80, 80, 80), font=sub_font)


def main() -> None:
    original = make_sample(*ORIGINAL_SIZE)
    processed = original.resize((TARGET_WIDTH, TARGET_HEIGHT), Image.Resampling.LANCZOS)

    before_preview = original.resize(
        (round(ORIGINAL_SIZE[0] * PREVIEW_HEIGHT / ORIGINAL_SIZE[1]), PREVIEW_HEIGHT),
        Image.Resampling.LANCZOS,
    )
    after_preview = processed.resize(
        (round(TARGET_WIDTH * PREVIEW_HEIGHT / TARGET_HEIGHT), PREVIEW_HEIGHT),
        Image.Resampling.LANCZOS,
    )

    canvas_w = PADDING * 2 + before_preview.width + GAP + after_preview.width
    canvas_h = PADDING + HEADER + PREVIEW_HEIGHT + FOOTER + PADDING
    canvas = Image.new("RGB", (canvas_w, canvas_h), (248, 248, 248))
    draw = ImageDraw.Draw(canvas)

    title_font = load_font(34)
    draw.text((PADDING, PADDING), "Image Resizer Demo", fill=(20, 20, 20), font=title_font)

    y = PADDING + HEADER
    before_box = (PADDING, y, PADDING + before_preview.width, y + PREVIEW_HEIGHT)
    after_box = (PADDING + before_preview.width + GAP, y, PADDING + before_preview.width + GAP + after_preview.width, y + PREVIEW_HEIGHT)

    canvas.paste(before_preview, (before_box[0], before_box[1]))
    canvas.paste(after_preview, (after_box[0], after_box[1]))

    for box, color in ((before_box, (220, 70, 70)), (after_box, (40, 140, 70))):
        draw.rectangle(box, outline=color, width=3)

    arrow_x = before_box[2] + 6
    arrow_y = y + PREVIEW_HEIGHT // 2
    draw.polygon(
        [
            (arrow_x, arrow_y - 16),
            (arrow_x + GAP - 12, arrow_y),
            (arrow_x, arrow_y + 16),
        ],
        fill=(90, 90, 90),
    )

    add_label(canvas, before_box, "Before", f"{ORIGINAL_SIZE[0]} x {ORIGINAL_SIZE[1]} px")
    add_label(canvas, after_box, "After (Processed)", f"{TARGET_WIDTH} x {TARGET_HEIGHT} px @ 90% quality")

    canvas.save(OUT, optimize=True)
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()
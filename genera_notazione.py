#!/usr/bin/env python3
"""Compose the icons in icons/ into a single image in the style of notation.webp."""

from io import BytesIO
from pathlib import Path

import cairosvg
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
ICONS = ROOT / "icons"
OUTPUT = ROOT / "notation-icons.webp"
TITLE = "Rubik's Cube Notation"
FOOTER = "daniele.olmisani@gmail.com"

# Same move order as notation.webp
GROUPS = [
    ["U", "D", "R", "L", "F", "B"],
    ["Uw", "Dw", "Rw", "Lw", "Fw", "Bw"],
    ["x", "y", "z", "M", "E", "S"],
]
# Clockwise, counterclockwise, half turn
SUFFIXES = ["", "'", "2"]

CELL_WIDTH, CELL_HEIGHT = 162, 180
ICON_SIZE = 112
MARGIN = 16
GROUP_GAP = 32
TITLE_HEIGHT = 80
FOOTER_HEIGHT = 56


def label(move, suffix):
    """Return the caption of a move; wide moves also show the lowercase form."""
    if move.endswith("w"):
        return f"{move}{suffix} / {move[0].lower()}{suffix}"
    return move + suffix


def render_icon(name):
    png = cairosvg.svg2png(
        url=str(ICONS / f"notation-{name}.svg"),
        output_width=ICON_SIZE,
        output_height=ICON_SIZE,
    )
    return Image.open(BytesIO(png)).convert("RGBA")


def main():
    columns = len(GROUPS[0])
    rows = len(GROUPS) * len(SUFFIXES)
    width = 2 * MARGIN + columns * CELL_WIDTH
    height = (
        2 * MARGIN
        + TITLE_HEIGHT
        + rows * CELL_HEIGHT
        + (len(GROUPS) - 1) * GROUP_GAP
        + FOOTER_HEIGHT
    )
    image = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(image)
    title_font = ImageFont.load_default(size=44)
    label_font = ImageFont.load_default(size=28)
    footer_font = ImageFont.load_default(size=22)

    draw.text(
        (width // 2, MARGIN + TITLE_HEIGHT // 2),
        TITLE,
        fill="black",
        font=title_font,
        anchor="mm",
    )

    top = MARGIN + TITLE_HEIGHT
    for group in GROUPS:
        for suffix in SUFFIXES:
            for column, move in enumerate(group):
                center = MARGIN + column * CELL_WIDTH + CELL_WIDTH // 2
                icon = render_icon(move + suffix)
                image.paste(icon, (center - ICON_SIZE // 2, top + 8), icon)
                draw.text(
                    (center, top + ICON_SIZE + 36),
                    label(move, suffix),
                    fill="black",
                    font=label_font,
                    anchor="mm",
                )
            top += CELL_HEIGHT
        top += GROUP_GAP

    draw.text(
        (width // 2, height - MARGIN - FOOTER_HEIGHT // 2),
        FOOTER,
        fill="black",
        font=footer_font,
        anchor="mm",
    )
    image.save(OUTPUT, lossless=True)
    print(f"Written {OUTPUT}")


if __name__ == "__main__":
    main()

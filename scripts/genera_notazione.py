#!/usr/bin/env python3
"""Compose the icons in icons/ into a single image in the style of
terze-parti/notation.webp.

A first row of cube diagrams from diagrams/ illustrates the moves below it.
"""

from io import BytesIO
from pathlib import Path

import cairosvg
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
ICONS = ROOT / "icons"
DIAGRAMS = ROOT / "diagrams"
OUTPUT = ROOT / "docs" / "notation-icons.webp"  # served by GitHub Pages
TITLE = "Rubik's Cube Notation"
FOOTER = "daniele.olmisani@gmail.com"

# Same move order as terze-parti/notation.webp
GROUPS = [
    ["U", "D", "R", "L", "F", "B"],
    ["Uw", "Dw", "Rw", "Lw", "Fw", "Bw"],
    ["x", "y", "z", "M", "E", "S"],
]
# Clockwise, counterclockwise, half turn
SUFFIXES = ["", "'", "2"]

CELL_WIDTH, CELL_HEIGHT = 162, 180
ICON_SIZE = 112
CUBE_SIZE = 148
CUBE_ROW_HEIGHT = CUBE_SIZE + 16
MARGIN = 16
GROUP_GAP = 32
TITLE_HEIGHT = 80
FOOTER_HEIGHT = 56


def label(move, suffix):
    """Return the caption of a move; wide moves also show the lowercase form."""
    if move.endswith("w"):
        return f"{move}{suffix} / {move[0].lower()}{suffix}"
    return move + suffix


def render(path, size):
    png = cairosvg.svg2png(url=str(path), output_width=size, output_height=size)
    return Image.open(BytesIO(png)).convert("RGBA")


def main():
    columns = len(GROUPS[0])
    rows = len(GROUPS) * len(SUFFIXES)
    width = 2 * MARGIN + columns * CELL_WIDTH
    height = (
        2 * MARGIN
        + TITLE_HEIGHT
        + CUBE_ROW_HEIGHT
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
    for column, move in enumerate(GROUPS[0]):
        center = MARGIN + column * CELL_WIDTH + CELL_WIDTH // 2
        cube = render(DIAGRAMS / f"notazione-{move}.svg", CUBE_SIZE)
        image.paste(cube, (center - CUBE_SIZE // 2, top), cube)
    top += CUBE_ROW_HEIGHT

    for group in GROUPS:
        for suffix in SUFFIXES:
            for column, move in enumerate(group):
                center = MARGIN + column * CELL_WIDTH + CELL_WIDTH // 2
                icon = render(ICONS / f"notation-{move}{suffix}.svg", ICON_SIZE)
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

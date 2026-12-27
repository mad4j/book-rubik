#!/usr/bin/env python3
"""Generate the move icons in icons/.

Each icon shows the three layers of one axis: dark arrows mark the moving
layers, grey tracks the still ones.
"""

from pathlib import Path

ICONS = Path(__file__).resolve().parent.parent / "icons"
MOVING = "#44454d"
STILL = "#d4d5da"
HEAD = 6  # size of the arrowhead
DOUBLE_GAP = 14  # distance between the two heads of a half turn

# Distance of the outer diagonal tracks from the middle one, on each coordinate;
# it keeps diagonal tracks as far apart as straight ones (19 units).
D = 13.435

# Three tracks per axis as (tail, tip), oriented like the x, y and z rotations
TRACKS = {
    "x": [((x, 54), (x, 10)) for x in (13, 32, 51)],  # L, M, R
    "y": [((54, y), (10, y)) for y in (13, 32, 51)],  # U, E, D
    "z": [  # F, S, B
        ((32 + k - D, 32 - k - D), (32 + k + D, 32 - k + D))
        for k in (-D, 0, D)
    ],
}

# move: (axis, moving tracks, direction relative to the axis)
MOVES = {
    "R": ("x", (2,), 1),
    "L": ("x", (0,), -1),
    "M": ("x", (1,), -1),
    "Rw": ("x", (1, 2), 1),
    "Lw": ("x", (0, 1), -1),
    "x": ("x", (0, 1, 2), 1),
    "U": ("y", (0,), 1),
    "D": ("y", (2,), -1),
    "E": ("y", (1,), -1),
    "Uw": ("y", (0, 1), 1),
    "Dw": ("y", (1, 2), -1),
    "y": ("y", (0, 1, 2), 1),
    "F": ("z", (0,), 1),
    "B": ("z", (2,), -1),
    "S": ("z", (1,), 1),
    "Fw": ("z", (0, 1), 1),
    "Bw": ("z", (1, 2), -1),
    "z": ("z", (0, 1, 2), 1),
}


def point(x, y):
    return f"{round(x, 1):g} {round(y, 1):g}"


def line(tail, tip):
    return f"M{point(*tail)}L{point(*tip)}"


def arrow(tail, tip, heads):
    """Return the path of a shaft with one or two chevrons at its tip."""
    dx, dy = tip[0] - tail[0], tip[1] - tail[1]
    length = (dx * dx + dy * dy) ** 0.5
    dx, dy = dx / length, dy / length
    path = line(tail, tip)
    for index in range(heads):
        x = tip[0] - dx * DOUBLE_GAP * index
        y = tip[1] - dy * DOUBLE_GAP * index
        arms = [
            point(x + HEAD * (-dx - side * dy), y + HEAD * (-dy + side * dx))
            for side in (1, -1)
        ]
        path += f"M{arms[0]}L{point(x, y)}L{arms[1]}"
    return path


def icon(move, suffix):
    axis, moving, direction = MOVES[move]
    if suffix == "'":
        direction = -direction
    heads = 2 if suffix == "2" else 1
    still, arrows = "", ""
    for index, track in enumerate(TRACKS[axis]):
        if index in moving:
            arrows += arrow(*track[::direction], heads)
        else:
            still += line(*track)

    paths = [(still, STILL, 7), (arrows, MOVING, 5.5)]
    body = "".join(
        f'    <path d="{path}" stroke="{color}" stroke-width="{width}"/>\n'
        for path, color, width in paths
        if path
    )
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" '
        'width="64" height="64">\n'
        f"  <title>{move}{suffix}</title>\n"
        '  <g fill="none" stroke-linecap="round" stroke-linejoin="round">\n'
        f"{body}"
        "  </g>\n"
        "</svg>\n"
    )


def main():
    for move in MOVES:
        for suffix in ("", "'", "2"):
            path = ICONS / f"notation-{move}{suffix}.svg"
            path.write_text(icon(move, suffix), encoding="utf-8")
    print(f"Written {len(MOVES) * 3} icons to {ICONS}")


if __name__ == "__main__":
    main()

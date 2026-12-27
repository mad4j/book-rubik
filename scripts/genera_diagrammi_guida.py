#!/usr/bin/env python3
"""Generate the cube diagrams of the 60-second guide in docs/diagrams/.

Facelets and views are those of genera_diagrammi.py. The files live under
docs/ because GitHub Pages only serves that folder.
"""

from math import hypot
from pathlib import Path

from genera_diagrammi import SIZE, VISUALCUBE, svg, view_3d, view_plan

DIAGRAMS = Path(__file__).resolve().parent.parent / "docs" / "diagrams"

# name: (view, facelets of U, R, F, D, L, B)
CUBES = {
    # White cross, shown upside down
    "croce-bianca": (
        "3d",
        "dwdwwwdwd doddodddd dbddbdddd ddddydddd drddrdddd dgddgdddd",
    ),
    "croce-sopra-bianco-alto": (
        "3d",
        "ddddyddwd ddddrddrd dbddbdddd dddwwwdwd ddddoddod ddddgddgd",
    ),
    "croce-sopra-bianco-davanti": (
        "3d",
        "ddddyddbd ddddrddrd dwddbdddd dddwwwdwd ddddoddod ddddgddgd",
    ),
    "croce-mezzo-bianco-destra": (
        "3d",
        "ddddydddd dddwrddrd ddddbbddd dddwwwdwd ddddoddod ddddgddgd",
    ),
    "croce-mezzo-bianco-davanti": (
        "3d",
        "ddddydddd dddbrddrd ddddbwddd dddwwwdwd ddddoddod ddddgddgd",
    ),
    "f2l-separati-bianco-destra": (
        "3d",
        "dbddydddr wdddrrdrr ddbbbdbbd wwdwwwwww dddoooooo drdgggggg",
    ),
    "f2l-separati-bianco-davanti": (
        "3d",
        "dddrydddb rdddrrdrr ddwbbdbbd wwdwwwwww dbdoooooo dddgggggg",
    ),
    "f2l-coppia-bianco-davanti": (
        "3d",
        "ddddybddb rrddrrdrr ddwbbdbbd wwdwwwwww dddoooooo dddgggggg",
    ),
    "f2l-coppia-bianco-destra": (
        "3d",
        "ddddyddrr wdddrrdrr dbbbbdbbd wwdwwwwww dddoooooo dddgggggg",
    ),
    "f2l-bianco-alto": (
        "3d",
        "ddddybddw brddrrdrr ddrbbdbbd wwdwwwwww dddoooooo dddgggggg",
    ),
    "oll-linea": (
        "plan",
        "dddyyyddd dddrrrrrr dydbbbbbb wwwwwwwww dddoooooo dydgggggg",
    ),
    "oll-elle": (
        "plan",
        "ddddyydyd dddrrrrrr dddbbbbbb wwwwwwwww dydoooooo dydgggggg",
    ),
    "oll-punto": (
        "plan",
        "ddddydddd dydrrrrrr dydbbbbbb wwwwwwwww dydoooooo dydgggggg",
    ),
    "oll-sune": (
        "plan",
        "dydyyyyyd ddyrrrrrr ddybbbbbb wwwwwwwww dddoooooo ddygggggg",
    ),
    "oll-antisune": (
        "plan",
        "dyyyyydyd yddrrrrrr yddbbbbbb wwwwwwwww yddoooooo dddgggggg",
    ),
    "oll-h": (
        "plan",
        "dydyyydyd ydyrrrrrr dddbbbbbb wwwwwwwww ydyoooooo dddgggggg",
    ),
    "oll-pi": (
        "plan",
        "dydyyydyd dddrrrrrr ddybbbbbb wwwwwwwww ydyoooooo yddgggggg",
    ),
    "oll-fari": (
        "plan",
        "yyyyyydyd dddrrrrrr ydybbbbbb wwwwwwwww dddoooooo dddgggggg",
    ),
    "oll-t": (
        "plan",
        "dyyyyydyy dddrrrrrr yddbbbbbb wwwwwwwww dddoooooo ddygggggg",
    ),
    "oll-papillon": (
        "plan",
        "dyyyyyyyd dddrrrrrr ddybbbbbb wwwwwwwww yddoooooo dddgggggg",
    ),
    "pll-t": (
        "plan",
        "ydydydydy gdbrrrrrr bdrbbbbbb wwwwwwwww odooooooo rdggggggg",
    ),
    "pll-y": (
        "plan",
        "ydydydydy odrrrrrrr bdgbbbbbb wwwwwwwww rdooooooo gdbgggggg",
    ),
    "pll-ua": (
        "plan",
        "yyyyyyyyy rorrrrrrr brbbbbbbb wwwwwwwww obooooooo ggggggggg",
    ),
    "pll-ub": (
        "plan",
        "yyyyyyyyy rbrrrrrrr bobbbbbbb wwwwwwwww orooooooo ggggggggg",
    ),
    "pll-h": (
        "plan",
        "yyyyyyyyy rorrrrrrr bgbbbbbbb wwwwwwwww orooooooo gbggggggg",
    ),
    "pll-z": (
        "plan",
        "yyyyyyyyy rgrrrrrrr bobbbbbbb wwwwwwwww obooooooo grggggggg",
    ),
    "risolto": (
        "3d",
        "yyyyyyyyy rrrrrrrrr bbbbbbbbb wwwwwwwww ooooooooo ggggggggg",
    ),
}

# name: moves of the top pieces, as (from, to) facelets of U
ARROWS = {
    "pll-t": [(2, 8), (8, 2)],
    "pll-y": [(0, 8), (8, 0)],
    "pll-ua": [(7, 5), (5, 3), (3, 7)],
    "pll-ub": [(7, 3), (3, 5), (5, 7)],
    "pll-h": [(1, 7), (7, 1), (3, 5), (5, 3)],
    "pll-z": [(7, 3), (3, 7), (1, 5), (5, 1)],
}


def plan_arrows(moves):
    """Draw arrows between sticker centres of the plan view."""
    path = ""
    for start, end in moves:
        (ay, ax), (by, bx) = divmod(start, 3), divmod(end, 3)
        dx, dy = bx - ax, by - ay
        length = hypot(dx, dy)
        dx, dy = dx / length, dy / length
        x, y = bx + 0.5, by + 0.5
        left, right = (
            f"{x + 0.3 * (-dx - side * dy):.3f} {y + 0.3 * (-dy + side * dx):.3f}"
            for side in (1, -1)
        )
        path += f"M{ax + 0.5} {ay + 0.5}L{x} {y}M{left}L{x} {y}L{right}"
    # One path for all arrows, so that no halo covers another arrow
    return "".join(
        f'  <path d="{path}" fill="none" stroke="{stroke}" stroke-width="{width}" '
        'stroke-linecap="round" stroke-linejoin="round"/>\n'
        for stroke, width in (("#fff", 0.22), ("#000", 0.11))
    )


def diagram(name):
    view, facelets = CUBES[name]
    faces = dict(zip("URFDLB", facelets.split()))
    box, body = {"3d": view_3d, "plan": view_plan}[view](faces)
    if name in ARROWS:
        body += plan_arrows(ARROWS[name])
    return svg(box, body)


def visualcube_url(name):
    """Return the VisualCube URL equivalent to a diagram."""
    view, facelets = CUBES[name]
    url = f"{VISUALCUBE}?fmt=svg&size={SIZE}&bg=t&fc={facelets.replace(' ', '')}"
    if view == "plan":
        url += "&view=plan"
    if name in ARROWS:
        arrows = ",".join(f"U{start}U{end}" for start, end in ARROWS[name])
        url += f"&arw={arrows}&ac=black"
    return url


def main():
    DIAGRAMS.mkdir(exist_ok=True)
    for name in CUBES:
        (DIAGRAMS / f"{name}.svg").write_text(diagram(name), encoding="utf-8")
    urls = "".join(f"{name}.svg {visualcube_url(name)}\n" for name in CUBES)
    (DIAGRAMS / "urls.txt").write_text(urls, encoding="utf-8")
    print(f"Written {len(CUBES)} diagrams and urls.txt to {DIAGRAMS}")


if __name__ == "__main__":
    main()

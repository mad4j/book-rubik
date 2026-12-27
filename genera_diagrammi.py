#!/usr/bin/env python3
"""Generate the cube diagrams of GUIDA.md in diagrams/.

A cube is described by 54 facelets in URFDLB order, one letter per colour
(d marks the irrelevant ones). The "3d" view shows the U, F and R faces, the
"plan" view shows U from above with the top row of each side around it.
The move diagrams colour only the moving layers and add arrows. The notation
diagrams use the greys of the move icons: dark moving layers, light still ones.
"""

from math import cos, radians, sin
from pathlib import Path

from genera_icone import MOVING, STILL

DIAGRAMS = Path(__file__).resolve().parent / "diagrams"
SIZE = 150
VISUALCUBE = "https://cube.rider.biz/visualcube.php"
BODY = "#000"
COLORS = {
    "y": "#fefe00",
    "w": "#fff",
    "r": "#e00",
    "o": "#ffa100",
    "b": "#0000f2",
    "g": "#00d800",
    "d": "#404040",
    "m": MOVING,
    "s": STILL,
}

# name: (view, facelets of U, R, F, D, L, B)
CUBES = {
    "croce-bianca": (
        "3d",
        "dwdwwwdwd drddrdddd dgddgdddd ddddydddd doddodddd dbddbdddd",
    ),
    "bordo-bianco-sopra": (
        "3d",
        "ddddyddwd ddddrddrd dbddbdddd dddwwwdwd ddddoddod ddddgddgd",
    ),
    "bordo-bianco-fronte": (
        "3d",
        "ddddyddbd ddddrddrd dwddbdddd dddwwwdwd ddddoddod ddddgddgd",
    ),
    "angolo-bianco": (
        "3d",
        "ddddydddr wdddrddrr ddbdbdbbd wwdwwwwww ddddodooo ddddgdggg",
    ),
    "primo-strato": (
        "3d",
        "wwwwwwwww rrrdrdddd gggdgdddd ddddydddd ooododddd bbbdbdddd",
    ),
    "carpiato-destra": (
        "3d",
        "ddddyddrd ddddrrrrr dbdbbdbbb wwwwwwwww dddoooooo dddgggggg",
    ),
    "carpiato-sinistra": (
        "3d",
        "ddddyddod dddrrrrrr dbddbbbbb wwwwwwwww dddoodooo dddgggggg",
    ),
    "due-strati": (
        "3d",
        "ddddydddd dddrrrrrr dddbbbbbb wwwwwwwww dddoooooo dddgggggg",
    ),
    "croce-punto": (
        "plan",
        "ddddydddd ddddddddd ddddddddd ddddddddd ddddddddd ddddddddd",
    ),
    "croce-elle": (
        "plan",
        "dydyydddd ddddddddd ddddddddd ddddddddd ddddddddd ddddddddd",
    ),
    "croce-linea": (
        "plan",
        "dddyyyddd ddddddddd ddddddddd ddddddddd ddddddddd ddddddddd",
    ),
    "croce-gialla": (
        "plan",
        "dydyyydyd ddddddddd ddddddddd ddddddddd ddddddddd ddddddddd",
    ),
    "bordi-vicini": (
        "plan",
        "dydyyydyd drddddddd ddddddddd ddddddddd ddddddddd dgddddddd",
    ),
    "bordi-opposti": (
        "plan",
        "dydyyydyd ddddddddd dbddddddd ddddddddd ddddddddd dgddddddd",
    ),
    "bordi-tutti": (
        "plan",
        "dydyyydyd drddddddd dbddddddd ddddddddd doddddddd dgddddddd",
    ),
    "angolo-giallo-posizionato": (
        "3d",
        "dydyyydyy rrdrrrrrr dbbbbbbbb wwwwwwwww dodoooooo dgdgggggg",
    ),
    "angolo-giallo-da-orientare": (
        "3d",
        "yygyyyyyb yryrrrrrr bbrbbbbbb wwwwwwwww ooooooooo rgggggggg",
    ),
    "risolto": (
        "3d",
        "yyyyyyyyy rrrrrrrrr bbbbbbbbb wwwwwwwww ooooooooo ggggggggg",
    ),
}

# Facelets of U, R, F only: the other faces are not visible in the 3d view
MOVE_CUBES = {
    "mossa-U": "yyyyyyyyy rrrdddddd bbbdddddd",
    "mossa-D": "ddddddddd ddddddrrr ddddddbbb",
    "mossa-R": "ddyddyddy rrrrrrrrr ddbddbddb",
    "mossa-L": "yddyddydd ddddddddd bddbddbdd",
    "mossa-F": "ddddddyyy rddrddrdd bbbbbbbbb",
    "mossa-y": "yyyyyyyyy rrrrrrrrr bbbbbbbbb",
    "mossa-R'": "ddyddyddy rrrrrrrrr ddbddbddb",
    "mossa-U2": "yyyyyyyyy rrrdddddd bbbdddddd",
}
CUBES.update({name: ("3d", facelets) for name, facelets in MOVE_CUBES.items()})


def row_left(v):
    return [(2.7, v), (0.3, v)]


# Clockwise turn seen from the front, as (column, row) points of the F face
CLOCKWISE = [
    (1.5 + 0.9 * cos(radians(a)), 1.5 + 0.9 * sin(radians(a)))
    for a in range(150, 421, 10)
]

# name: (arrowheads, paths on the F face)
ARROWS = {
    "mossa-U": (1, [row_left(0.5)]),
    "mossa-D": (1, [[(0.3, 2.5), (2.7, 2.5)]]),
    "mossa-R": (1, [[(2.5, 2.7), (2.5, 0.3)]]),
    "mossa-L": (1, [[(0.5, 0.3), (0.5, 2.7)]]),
    "mossa-F": (1, [CLOCKWISE]),
    "mossa-y": (1, [row_left(0.5), row_left(1.5), row_left(2.5)]),
    "mossa-R'": (1, [[(2.5, 0.3), (2.5, 2.7)]]),
    "mossa-U2": (2, [row_left(0.5)]),
}

# move: (facelets of U, R, F, arrow as two (face, points) stretches along the layer)
NOTATION = {
    "U": (
        "mmmmmmmmm mmmssssss mmmssssss",
        (("R", [(2.4, 0.5), (0, 0.5)]), ("F", [(3, 0.5), (0.4, 0.5)])),
    ),
    "D": (
        "sssssssss ssssssmmm ssssssmmm",
        (("F", [(0.6, 2.5), (3, 2.5)]), ("R", [(0, 2.5), (2.6, 2.5)])),
    ),
    "R": (
        "ssmssmssm mmmmmmmmm ssmssmssm",
        (("F", [(2.5, 2.4), (2.5, 0)]), ("U", [(2.5, 3), (2.5, 0.4)])),
    ),
    "L": (
        "mssmssmss sssssssss mssmssmss",
        (("U", [(0.5, 0.6), (0.5, 3)]), ("F", [(0.5, 0), (0.5, 2.6)])),
    ),
    "F": (
        "ssssssmmm mssmssmss mmmmmmmmm",
        (("U", [(0.6, 2.5), (3, 2.5)]), ("R", [(0.5, 0), (0.5, 2.6)])),
    ),
    "B": (
        "mmmssssss ssmssmssm sssssssss",
        (("R", [(2.5, 2.4), (2.5, 0)]), ("U", [(3, 0.5), (0.4, 0.5)])),
    ),
}

# Visible faces: (top left corner, rightward step, downward step)
FACES = {
    "U": ((-1.5, 1.5, -1.5), (1, 0, 0), (0, 0, 1)),
    "R": ((1.5, 1.5, 1.5), (0, 0, -1), (0, -1, 0)),
    "F": ((-1.5, 1.5, 1.5), (1, 0, 0), (0, -1, 0)),
}


def project(point):
    """Turn the cube by 45°, tilt it by 34° and apply perspective."""
    x, y, z = point
    turn, tilt, distance = radians(-45), radians(34), 15
    x, z = x * cos(turn) + z * sin(turn), z * cos(turn) - x * sin(turn)
    y, z = y * cos(tilt) - z * sin(tilt), y * sin(tilt) + z * cos(tilt)
    scale = distance / (distance - z)
    return x * scale, -y * scale


def polygon(points, color):
    coords = " ".join(f"{x:.3f},{y:.3f}" for x, y in points)
    return f'  <polygon points="{coords}" fill="{color}"/>\n'


def on_face(face, points):
    """Project (column, row) points of a face."""
    corner, right, down = face
    return [
        project(tuple(c + u * r + v * d for c, r, d in zip(corner, right, down)))
        for u, v in points
    ]


def quad(face, u0, v0, u1, v1):
    """Project the rectangle (u0, v0)-(u1, v1) of a face."""
    return on_face(face, ((u0, v0), (u1, v0), (u1, v1), (u0, v1)))


def arrow(points, heads, face="F", lead=(), color="#000"):
    """Draw a path on a face ending with one or two chevrons.

    The projected points in lead, usually on another face, start the path.
    """
    (ax, ay), (bx, by) = points[-2:]
    length = ((bx - ax) ** 2 + (by - ay) ** 2) ** 0.5
    dx, dy = (bx - ax) / length, (by - ay) / length
    lines = [points]
    for index in range(heads):
        x, y = bx - dx * 0.5 * index, by - dy * 0.5 * index
        arms = [
            (x + 0.35 * (-dx - side * dy), y + 0.35 * (-dy + side * dx))
            for side in (1, -1)
        ]
        lines.append([arms[0], (x, y), arms[1]])
    path = ""
    for index, line in enumerate(lines):
        projected = on_face(FACES[face], line)
        if index == 0:
            projected = [*lead, *projected]
        path += "M" + "L".join(f"{x:.3f} {y:.3f}" for x, y in projected)
    # A white halo keeps the arrow visible on every colour
    return "".join(
        f'  <path d="{path}" fill="none" stroke="{color}" stroke-width="{width}" '
        'stroke-linecap="round" stroke-linejoin="round"/>\n'
        for color, width in (("#fff", 0.3), (color, 0.16))
    )


def view_3d(faces, frame=BODY):
    body = ""
    for name, face in FACES.items():
        body += polygon(quad(face, 0, 0, 3, 3), frame)
        for index, letter in enumerate(faces[name]):
            row, col = divmod(index, 3)
            sticker = quad(face, col + 0.07, row + 0.07, col + 0.93, row + 0.93)
            body += polygon(sticker, COLORS[letter])
    return "-2.6 -2.6 5.2 5.2", body


def view_plan(faces):
    body = '  <rect width="3" height="3" fill="#000"/>\n'
    for index, letter in enumerate(faces["U"]):
        row, col = divmod(index, 3)
        body += (
            f'  <rect x="{col + 0.06:g}" y="{row + 0.06:g}" width="0.88" '
            f'height="0.88" fill="{COLORS[letter]}"/>\n'
        )
    # Top row of each side, listed left to right or top to bottom as seen here
    sides = {
        "B": faces["B"][2::-1],
        "F": faces["F"][:3],
        "L": faces["L"][:3],
        "R": faces["R"][2::-1],
    }
    for name, letters in sides.items():
        for index, letter in enumerate(letters):
            # (position along the edge, distance from the U face)
            flare = (index - 1) * 0.12
            shape = [
                (index + 0.06, 0.08),
                (index + 0.94, 0.08),
                (index + 0.94 + flare, 0.55),
                (index + 0.06 + flare, 0.55),
            ]
            points = {
                "B": [(a, -out) for a, out in shape],
                "F": [(a, 3 + out) for a, out in shape],
                "L": [(-out, a) for a, out in shape],
                "R": [(3 + out, a) for a, out in shape],
            }[name]
            body += polygon(points, COLORS[letter]).replace(
                "/>", ' stroke="#000" stroke-width="0.06"/>'
            )
    return "-0.7 -0.7 4.4 4.4", body


def diagram(name):
    view, facelets = CUBES[name]
    faces = dict(zip("URFDLB", facelets.split()))
    box, body = {"3d": view_3d, "plan": view_plan}[view](faces)
    if name in ARROWS:
        heads, paths = ARROWS[name]
        body += "".join(arrow(path, heads) for path in paths)
    return svg(box, body)


def notation_diagram(move):
    facelets, ((first, start), (last, end)) = NOTATION[move]
    box, body = view_3d(dict(zip("URF", facelets.split())), frame="#fff")
    lead = on_face(FACES[first], start)
    body += arrow(end, 1, face=last, lead=lead, color=MOVING)
    return svg(box, body)


def svg(box, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}" '
        f'width="{SIZE}" height="{SIZE}">\n'
        f"{body}"
        "</svg>\n"
    )


def visualcube_url(name):
    """Return the VisualCube URL equivalent to a diagram."""
    view, facelets = CUBES[name]
    fc = facelets.replace(" ", "").ljust(54, "d")
    url = f"{VISUALCUBE}?fmt=svg&size={SIZE}&bg=t&fc={fc}"
    if view == "plan":
        url += "&view=plan"
    if name in ARROWS:
        arrows = []
        for path in ARROWS[name][1]:
            if path is CLOCKWISE:
                # VisualCube curves an arrow towards a third facelet
                arrows.append("F3F5F1")
            else:
                ends = [int(row) * 3 + int(col) for col, row in (path[0], path[-1])]
                arrows.append("F{}F{}".format(*ends))
        url += "&arw=" + ",".join(arrows)
    return url


def main():
    DIAGRAMS.mkdir(exist_ok=True)
    for name in CUBES:
        (DIAGRAMS / f"{name}.svg").write_text(diagram(name), encoding="utf-8")
    urls = "".join(f"{name}.svg {visualcube_url(name)}\n" for name in CUBES)
    (DIAGRAMS / "urls.txt").write_text(urls, encoding="utf-8")
    for move in NOTATION:
        path = DIAGRAMS / f"notazione-{move}.svg"
        path.write_text(notation_diagram(move), encoding="utf-8")
    print(f"Written {len(CUBES) + len(NOTATION)} diagrams and urls.txt to {DIAGRAMS}")


if __name__ == "__main__":
    main()

# book-rubik
Resolve Rubik cube under 60s

Guida per principianti in italiano: [GUIDA.md](GUIDA.md).

Per scendere sotto il minuto:
[Risolvere il cubo in 60 secondi](docs/risolvere-in-60-secondi.md).


https://cube.rider.biz/visualcube.php

## Layout

| Path | Content |
|:-|:-|
| `docs/` | GitHub Pages site: the notation image and the 60-second guide |
| `scripts/` | Python generators |
| `diagrams/`, `icons/` | Generated SVG files |
| `excalidraw/` | Excalidraw sources, library and exports |
| `terze-parti/` | Third-party material, owned by its respective authors (not covered by this repository's license) |

## GitHub Pages

The home page (`docs/index.html`) shows the notation image and uses
`docs/favicon.svg` as its icon. To publish it, in
*Settings → Pages* choose *Deploy from a branch*, branch `main`, folder `/docs`.

## Cube diagrams

Regenerate the SVG files in `diagrams/` used by the guide (no dependencies):

```sh
python3 scripts/genera_diagrammi.py
```

The script also writes `diagrams/urls.txt`, with the equivalent [VisualCube](https://cube.rider.biz/visualcube.php) URL of each diagram. The SVG files are drawn locally, not downloaded from those URLs; arrows may look slightly different (`mossa-F` is a shorter curve, `mossa-U2` has a single head).

The same script draws `diagrams/notazione-*.svg`, the grey cubes of the notation image (dark layers move, light ones stay still). They have no VisualCube URL.

The diagrams of the 60-second guide go to `docs/diagrams/`, with their own `urls.txt`:

```sh
python3 scripts/genera_diagrammi_guida.py
```

## Move icons

Regenerate the SVG files in `icons/` (no dependencies):

```sh
python3 scripts/genera_icone.py
```

## Notation image

Generate `docs/notation-icons.webp` from the icons in `icons/` and the cubes in `diagrams/` (requires the Cairo system library):

```sh
pip install -r requirements.txt
python3 scripts/genera_notazione.py
```

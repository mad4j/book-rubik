# book-rubik
Resolve Rubik cube under 60s

Guida per principianti in italiano: [GUIDA.md](GUIDA.md).


https://cube.rider.biz/visualcube.php


## Cube diagrams

Regenerate the SVG files in `diagrams/` used by the guide (no dependencies):

```sh
python3 genera_diagrammi.py
```

The script also writes `diagrams/urls.txt`, with the equivalent [VisualCube](https://cube.rider.biz/visualcube.php) URL of each diagram. The SVG files are drawn locally, not downloaded from those URLs; arrows may look slightly different (`mossa-F` is a shorter curve, `mossa-U2` has a single head).

The same script draws `diagrams/notazione-*.svg`, the grey cubes of the notation image (dark layers move, light ones stay still). They have no VisualCube URL.

## Move icons

Regenerate the SVG files in `icons/` (no dependencies):

```sh
python3 genera_icone.py
```

## Notation image

Generate `notation-icons.webp` from the icons in `icons/` and the cubes in `diagrams/` (requires the Cairo system library):

```sh
pip install -r requirements.txt
python3 genera_notazione.py
```

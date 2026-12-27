# book-rubik
Resolve Rubik cube under 60s

Guida per principianti in italiano: [GUIDA.md](GUIDA.md).


https://cube.rider.biz/visualcube.php


## Cube diagrams

Regenerate the SVG files in `diagrams/` used by the guide (no dependencies):

```sh
python3 genera_diagrammi.py
```

## Move icons

Regenerate the SVG files in `icons/` (no dependencies):

```sh
python3 genera_icone.py
```

## Notation image

Generate `notation-icons.webp` from the icons in `icons/` (requires the Cairo system library):

```sh
pip install -r requirements.txt
python3 genera_notazione.py
```

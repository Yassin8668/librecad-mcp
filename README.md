# LibreCAD MCP Server

An MCP (Model Context Protocol) server that lets AI agents draw 2D CAD
drawings that open in [LibreCAD](https://librecad.org/), built on
[ezdxf](https://ezdxf.mozman.at/).

LibreCAD has no scripting/API surface for external agents, so this server
generates standards-compliant DXF (millimetres) that LibreCAD opens and
edits natively.

## Tools

- `new_drawing` — start a fresh drawing (mm)
- `draw_line`, `draw_rectangle`, `draw_circle` — basic geometry, with layers
- `add_text`, `add_dimension` — labels and linear dimensions
- `three_views_box` — first-angle three views (front/top/left) of a box
- `list_entities`, `save_drawing` — inspect and write DXF

## Run

```bash
python -m venv .venv && .venv/bin/pip install mcp ezdxf
.venv/bin/python server.py   # stdio MCP server
```

## Roadmap

- Orthographic projection of parametric 3D solids (build123d) into
  first-angle three views with hidden lines
- Dimensioning styles, title blocks, hatch, blocks
- Live sync with a running LibreCAD instance, if an API becomes available

Contributions and guidance from the LibreCAD community are very welcome.

made by Ghost

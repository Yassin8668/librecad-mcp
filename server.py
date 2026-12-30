"""LibreCAD MCP server: draw DXF files LibreCAD can open, via ezdxf.

Tools: new_drawing, draw_line, draw_rectangle, draw_circle, add_text,
add_dimension, three_views_box, save_drawing, list_entities.
State: one current drawing held in memory; save_drawing writes DXF.
"""
import os
import ezdxf
from mcp.server.mcpserver import MCPServer as FastMCP

mcp = FastMCP("librecad")
_doc = None
_path = None


def _ensure():
    global _doc
    if _doc is None:
        _doc = ezdxf.new("R2010")
        _doc.units = ezdxf.units.MM
    return _doc


@mcp.tool()
def new_drawing(path: str = "") -> str:
    """Start a fresh drawing (millimetres). Optional output DXF path."""
    global _doc, _path
    _doc = ezdxf.new("R2010")
    _doc.units = ezdxf.units.MM
    _path = path or None
    return "new drawing ready (mm)"


@mcp.tool()
def draw_line(x1: float, y1: float, x2: float, y2: float, layer: str = "0") -> str:
    """Draw a line between two points."""
    doc = _ensure()
    if layer not in doc.layers:
        doc.layers.add(layer)
    doc.modelspace().add_line((x1, y1), (x2, y2), dxfattribs={"layer": layer})
    return f"line ({x1},{y1})->({x2},{y2}) on {layer}"


@mcp.tool()
def draw_rectangle(x: float, y: float, width: float, height: float, layer: str = "0") -> str:
    """Draw a rectangle from its lower-left corner."""
    doc = _ensure()
    if layer not in doc.layers:
        doc.layers.add(layer)
    pts = [(x, y), (x + width, y), (x + width, y + height), (x, y + height)]
    doc.modelspace().add_lwpolyline(pts, close=True, dxfattribs={"layer": layer})
    return f"rectangle {width}x{height} at ({x},{y})"


@mcp.tool()
def draw_circle(cx: float, cy: float, radius: float, layer: str = "0") -> str:
    """Draw a circle by centre and radius."""
    doc = _ensure()
    if layer not in doc.layers:
        doc.layers.add(layer)
    doc.modelspace().add_circle((cx, cy), radius, dxfattribs={"layer": layer})
    return f"circle r={radius} at ({cx},{cy})"


@mcp.tool()
def add_text(text: str, x: float, y: float, height: float = 5.0) -> str:
    """Add a text label."""
    doc = _ensure()
    doc.modelspace().add_text(text, dxfattribs={"height": height}).set_placement((x, y))
    return f"text '{text}' at ({x},{y})"


@mcp.tool()
def add_dimension(x1: float, y1: float, x2: float, y2: float, offset: float = 10.0) -> str:
    """Add a linear dimension between two points, offset perpendicular."""
    doc = _ensure()
    dim = doc.modelspace().add_linear_dim(
        base=(x1, y1 + offset), p1=(x1, y1), p2=(x2, y2))
    dim.render()
    return f"dimension ({x1},{y1})->({x2},{y2})"


@mcp.tool()
def three_views_box(length: float, depth: float, height: float, gap: float = 20.0) -> str:
    """First-angle three views of a box: front upper-left, top below, left right."""
    draw_rectangle(0, depth + gap, length, height)          # front
    draw_rectangle(0, 0, length, depth)                     # top
    draw_rectangle(length + gap, depth + gap, depth, height)  # left
    return f"three views {length}x{depth}x{height}, gap {gap}"


@mcp.tool()
def list_entities() -> str:
    """List entities in the current drawing."""
    doc = _ensure()
    items = [f"{e.dxftype()} layer={e.dxf.layer}" for e in doc.modelspace()]
    return "\n".join(items) if items else "(empty)"


@mcp.tool()
def save_drawing(path: str = "") -> str:
    """Save the current drawing as DXF (opens in LibreCAD)."""
    global _path
    doc = _ensure()
    out = path or _path or os.path.expanduser("~/workspace/your_files/librecad-mcp.dxf")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    doc.saveas(out)
    _path = out
    return f"saved {out}"


if __name__ == "__main__":
    mcp.run()

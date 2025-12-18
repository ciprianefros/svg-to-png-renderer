# SVG to PNG Renderer

A Python-based SVG renderer that converts vector graphics to PNG images from scratch - no external rendering libraries, just pure math and pixel manipulation.

Built this for my Python class @ FII to understand how SVG rendering actually works under the hood.

## What it does

- **Parses SVG files** - reads the XML, extracts shapes, paths, colors, transforms
- **Renders to pixels** - draws everything onto a NumPy array buffer
- **Exports to PNG** - saves the result using Pillow

All the rendering math (Bézier curves, arc approximation, scanline fill, anti-aliasing) is implemented manually.

## Features

**Shapes:**
- Rectangles (with rounded corners)
- Circles and ellipses
- Lines and polylines
- Polygons
- Paths with Bézier curves and arcs

**Styling:**
- Fill and stroke colors (hex, rgb, named colors)
- Opacity and transparency
- Stroke width, dash patterns, line caps/joins

**Transforms:**
- translate, rotate, scale
- skewX, skewY
- matrix transforms
- Nested group transforms

**Extras:**
- Random art generator (geometric, organic, cosmic styles)
- Interactive TUI for easy use
- Batch conversion

## Installation

```bash
# Clone it
git clone https://github.com/ciprianefros/svg-to-png-renderer.git
cd svg-to-png-renderer

# Install dependencies
pip install -r src/requirements.txt
```

Dependencies are just:
- `numpy` - pixel buffer
- `pillow` - PNG export
- `inquirerpy` - interactive menus
- `rich` - pretty terminal output

## Usage

### Interactive Mode (recommended)

```bash
cd src
python app.py
```

This opens a menu where you can:
- Render SVG files
- Generate random art
- Batch convert folders
- Preview SVG info

### As a library

```python
from core import SVGRenderer

renderer = SVGRenderer(output_dir="./output")

# Render a file
result = renderer.render_file("drawing.svg", "output.png", scale=2.0)

if result.success:
    print(f"Saved to {result.output_path}")
    print(f"Size: {result.width}x{result.height}")
```

### Generate random art

```python
from generator import generate_art

svg_content = generate_art(
    style="cosmic",      # geometric, organic, cosmic, minimal, waves, crystals
    palette="sunset",    # vibrant, pastel, dark, monochrome, sunset, ocean, forest
    complexity=70,       # 1-100
    width=1920,
    height=1080
)
```

## Project Structure

```
svg-to-png-renderer/
├── src/
│   ├── app.py              # TUI application
│   ├── core.py             # Main API
│   ├── generator.py        # Random art generator
│   ├── validate.py         # Test suite
│   ├── parser/
│   │   ├── svg_parser.py   # XML parsing
│   │   ├── path_parser.py  # Path d="" parsing
│   │   ├── dom_tree.py     # SVG element tree
│   │   └── units.py        # Unit conversion (px, pt, mm, etc)
│   ├── renderer/
│   │   ├── engine.py       # Main render loop
│   │   ├── shapes.py       # Rect, circle, ellipse
│   │   ├── lines.py        # Lines, polylines, polygon fill
│   │   ├── paths.py        # Path to points conversion
│   │   ├── curves.py       # Bézier and arc math
│   │   ├── colors.py       # Color parsing
│   │   └── transformer.py  # Transform matrices
│   ├── export/
│   │   └── png_writer.py   # PNG output
│   └── tui_utils/          # Terminal UI helpers
├── samples/                # Example SVG files
├── exports/                # Output folder
└── requirements.txt
```

## Samples

The `samples/` folder has test SVGs for different features:

| File | Tests |
|------|-------|
| `basic_shapes.svg` | rect, circle, ellipse, line |
| `polygons.svg` | triangle, pentagon, star, hexagon |
| `paths_curves.svg` | Bézier curves, arcs |
| `transforms.svg` | rotate, scale, skew |
| `strokes.svg` | dash patterns, line caps |
| `groups_nested.svg` | nested transforms |
| `opacity_colors.svg` | transparency, color formats |
| `complex_scene.svg` | everything combined |

## Running tests

```bash
cd src
python validate.py
```

This renders test SVGs and checks that everything works.

## Limitations

Things that aren't implemented:
- Text rendering
- Gradients (linear/radial)
- Filters (blur, shadow)
- Clipping paths (partially done)
- Masks
- Patterns

It handles most basic SVGs but complex ones with fancy effects won't render correctly.

## Development Phases

This was built incrementally:

1. **Phase 1** - Basic shapes (rect, circle, ellipse)
2. **Phase 2** - Lines, polylines, stroke styles
3. **Phase 3** - Transforms (translate, rotate, scale, matrix)
4. **Phase 4** - Colors, opacity, fill/stroke attributes
5. **Phase 5** - Path parsing, Bézier curves, arcs
6. **Phase 6** - TUI, art generator, batch processing

Each phase has its own commit section in the git graph tree.

## License

MIT - it is free to use by anyone who wants to do so.

"""
Phase 2 test - Rendering simple shapes
"""

from parser import parse_svg
from renderer import RenderEngine
from export import export_png

# Simple shapes
svg = """
<svg width="400" height="300">
    <rect x="50" y="50" width="100" height="80" fill="red" stroke="black" stroke-width="3"/>
    <circle cx="250" cy="90" r="40" fill="blue" stroke="white" stroke-width="2"/>
    <rect x="50" y="180" width="300" height="60" fill="green"/>
    <circle cx="350" cy="250" r="30" fill="yellow" stroke="orange" stroke-width="4"/>
</svg>
"""

scene = parse_svg(svg)
print(f"Rendering {scene.width}x{scene.height} SVG...")

engine = RenderEngine(scene.width, scene.height)
buffer = engine.render(scene)

export_png(buffer, "output_phase2.png")
print("Done! Check output_phase2.png")
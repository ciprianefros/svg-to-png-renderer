from parser import parse_svg
from renderer import RenderEngine
from export import export_png

svg = """
<svg width="600" height="500">
    <!-- Rectangles with different stroke widths -->
    <rect x="20" y="20" width="80" height="60" fill="blue" stroke="black" stroke-width="1"/>
    <rect x="120" y="20" width="80" height="60" fill="red" stroke="black" stroke-width="3"/>
    <rect x="220" y="20" width="80" height="60" fill="green" stroke="black" stroke-width="5"/>
    
    <!-- Rectangles with opacity -->
    <rect x="20" y="100" width="80" height="60" fill="purple" opacity="0.5"/>
    <rect x="120" y="100" width="80" height="60" fill="orange" fill-opacity="0.3"/>
    <rect x="220" y="100" width="80" height="60" fill="cyan" stroke="red" stroke-width="3" stroke-opacity="0.5"/>
    
    <!-- Circles with different sizes and strokes -->
    <circle cx="60" cy="230" r="30" fill="yellow" stroke="black" stroke-width="2"/>
    <circle cx="160" cy="230" r="30" fill="lime" stroke="purple" stroke-width="5"/>
    <circle cx="260" cy="230" r="30" fill="pink" stroke="blue" stroke-width="10"/>
    
    <!-- Ellipses (proper rendering!) -->
    <ellipse cx="60" cy="340" rx="40" ry="25" fill="orange" stroke="black" stroke-width="2"/>
    <ellipse cx="160" cy="340" rx="25" ry="40" fill="magenta" stroke="black" stroke-width="2"/>
    <ellipse cx="260" cy="340" rx="45" ry="20" fill="cyan" stroke="black" stroke-width="3"/>
    
    <!-- Rounded rectangles (if implemented) -->
    <rect x="350" y="20" width="100" height="70" rx="15" ry="15" fill="brown" stroke="black" stroke-width="2"/>
    <rect x="350" y="110" width="100" height="70" rx="30" ry="10" fill="teal" stroke="white" stroke-width="3"/>
    
    <!-- Complex: overlapping with opacity -->
    <circle cx="430" cy="280" r="40" fill="red" opacity="0.6"/>
    <circle cx="460" cy="280" r="40" fill="blue" opacity="0.6"/>
    <circle cx="445" cy="310" r="40" fill="green" opacity="0.6"/>
</svg>
"""

scene = parse_svg(svg)
print(f"Rendering Phase 3 test: {scene.width}x{scene.height}")
print(f"Testing: rectangles, circles, ellipses with fill, stroke, opacity")

engine = RenderEngine(scene.width, scene.height)
engine.render(scene)
export_png(engine, "phase3.png")
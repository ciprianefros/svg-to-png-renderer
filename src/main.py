from parser import parse_svg
from renderer import RenderEngine
from export import export_png

svg = """
<svg width="500" height="400">
    <!-- Row 1: Translate tests -->
    <rect x="20" y="20" width="40" height="30" fill="blue"/>
    <rect x="20" y="20" width="40" height="30" fill="red" 
          transform="translate(60, 0)"/>
    <circle cx="140" cy="35" r="15" fill="green"/>
    <circle cx="140" cy="35" r="15" fill="yellow" 
            transform="translate(40, 0)"/>
    
    <!-- Row 2: Scale tests -->
    <rect x="20" y="80" width="30" height="20" fill="purple"/>
    <rect x="20" y="80" width="30" height="20" fill="orange" 
          transform="scale(1.5)"/>
    <circle cx="140" cy="95" r="10" fill="cyan"/>
    <circle cx="200" cy="95" r="10" fill="pink" 
            transform="scale(2)"/>
    
    <!-- Row 3: Rotation (currently broken!) -->
    <text x="20" y="160" fill="black">Rotation broken - draws bounding box only:</text>
    <rect x="20" y="180" width="50" height="30" fill="lime" stroke="black" stroke-width="1"/>
    <rect x="120" y="180" width="50" height="30" fill="red" stroke="black" stroke-width="1"
          transform="rotate(30)"/>
    
    <!-- Row 4: Combined transforms -->
    <rect x="20" y="280" width="40" height="40" fill="blue"/>
    <rect x="20" y="280" width="40" height="40" fill="green" 
          transform="translate(80, 20) scale(1.2)"/>
</svg>
"""

scene = parse_svg(svg)
engine = RenderEngine(scene.width, scene.height)
engine.render(scene)
export_png(engine, "transform_test.png")

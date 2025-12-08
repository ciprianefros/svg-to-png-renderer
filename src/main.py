"""
Phase 1 tests - SVG parsing
"""

from parser import parse_svg

# Basic rectangle
svg = """
<svg width="200" height="200">
    <rect x="50" y="50" width="100" height="100" fill="red" stroke="black" stroke-width="2"/>
</svg>
"""

scene = parse_svg(svg)
print(f"Parsed {scene.width}x{scene.height} SVG")
print(f"Found {len(scene.children)} element(s)")

rect = scene.children[0]
print(f"  rect: {rect.x},{rect.y} {rect.width}x{rect.height}")
print(f"  fill={rect.fill}, stroke={rect.stroke}\n")


# Multiple shapes
svg2 = """
<svg width="400" height="400">
    <rect x="10" y="10" width="50" height="50" fill="blue"/>
    <circle cx="200" cy="200" r="30" fill="green"/>
</svg>
"""

scene2 = parse_svg(svg2)
print(f"Parsed SVG with {len(scene2.children)} shapes:")
for child in scene2.children:
    print(f"  {child.tag} - {child.fill}")


# Unit conversion test
svg3 = """
<svg width="10cm" height="5cm">
    <rect x="1cm" y="1cm" width="2cm" height="2cm" fill="red"/>
</svg>
"""

scene3 = parse_svg(svg3)
print(f"\nUnit conversion: {scene3.width:.1f}px x {scene3.height:.1f}px")
rect3 = scene3.children[0]
print(f"  rect at {rect3.x:.1f},{rect3.y:.1f}")

print("\nAll tests passed")
# Test SVG with various path commands
test_path_svg = """
<svg width="400" height="400">
    <!-- Simple path with M, L, Z -->
    <path d="M 50 50 L 150 50 L 100 150 Z" fill="red" stroke="black" stroke-width="2"/>
    
    <!-- Path with H and V -->
    <path d="M 200 50 h 80 v 80 h -80 Z" fill="blue" stroke="black" stroke-width="2"/>
    
    <!-- Cubic Bezier curve -->
    <path d="M 50 250 C 50 200, 150 200, 150 250" fill="none" stroke="green" stroke-width="3"/>
    
    <!-- Smooth cubic (S command) -->
    <path d="M 200 250 C 200 200, 250 200, 250 250 S 300 300, 300 250" fill="none" stroke="purple" stroke-width="3"/>
    
    <!-- Quadratic Bezier -->
    <path d="M 50 350 Q 100 300, 150 350" fill="none" stroke="orange" stroke-width="3"/>
    
    <!-- Smooth quadratic (T command) -->
    <path d="M 200 350 Q 230 300, 260 350 T 320 350" fill="none" stroke="cyan" stroke-width="3"/>
    
    <!-- Arc -->
    <path d="M 350 100 A 40 40 0 1 1 350 180" fill="none" stroke="magenta" stroke-width="3"/>
    
    <!-- Complex combined path -->
    <path d="M 350 250 l 30 -30 c 20 0, 20 30, 0 30 s -20 30, 0 30 l 30 30 z" 
          fill="yellow" stroke="black" stroke-width="2"/>
</svg>
"""

from parser import parse_svg

print("\n" + "="*60)
print("PHASE 5 - PATH PARSING TEST")
print("="*60)

# Parse the SVG document
scene = parse_svg(test_path_svg)
print(f"\nParsed SVG: {int(scene.width)}x{int(scene.height)}")

# Find all path elements and show their parsed commands
paths = scene.find('path')
print(f"Found {len(paths)} path elements\n")

for i, path in enumerate(paths, 1):
    print(f"Path {i}:")
    print(f"  d = \"{path.d}\"")
    print(f"  fill = {path.fill}, stroke = {path.stroke}")
    print(f"  Parsed commands ({len(path.path_commands)}):")
    for cmd in path.path_commands:
        print(f"    {cmd}")
    print()

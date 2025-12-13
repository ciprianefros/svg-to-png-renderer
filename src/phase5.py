from parser import parse_svg
from renderer.paths import path_to_points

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
    
    <!-- Arc -->
    <path d="M 350 100 A 40 40 0 1 1 350 180" fill="none" stroke="magenta" stroke-width="3"/>
    
    <!-- Heart shape using curves -->
    <path d="M 320 320 C 320 300, 350 300, 350 320 C 350 340, 320 360, 320 380 
             C 320 360, 290 340, 290 320 C 290 300, 320 300, 320 320 Z" 
          fill="pink" stroke="red" stroke-width="2"/>
</svg>
"""

print("\n" + "="*60)
print("PHASE 5 STEP 2 - CURVE APPROXIMATION TEST")
print("="*60)

# Parse the SVG
scene = parse_svg(test_path_svg)
paths = scene.find('path')
print(f"\nParsed {len(paths)} paths\n")

for i, path in enumerate(paths, 1):
    print(f"Path {i}: {path.d[:50]}{'...' if len(path.d) > 50 else ''}")
    print(f"  Commands: {len(path.path_commands)}")
    
    # Convert to points
    subpaths = path_to_points(path.path_commands)
    
    print(f"  Subpaths: {len(subpaths)}")
    for j, sp in enumerate(subpaths):
        print(f"    Subpath {j+1}: {len(sp)} points")
        # Show first and last few points
        if len(sp) <= 6:
            pts_str = ", ".join(f"({x:.1f},{y:.1f})" for x, y in sp)
        else:
            first = ", ".join(f"({x:.1f},{y:.1f})" for x, y in sp[:2])
            last = ", ".join(f"({x:.1f},{y:.1f})" for x, y in sp[-2:])
            pts_str = f"{first}, ... , {last}"
        print(f"      Points: [{pts_str}]")
    print()

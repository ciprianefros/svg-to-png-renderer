"""
Phase 5 Complete Test - Path Parsing, Curve Approximation, and Rendering
"""

from parser import parse_svg
from renderer import RenderEngine
from export import export_png

# Comprehensive test SVG with all path features
test_svg = """
<svg width="600" height="600">
    <!-- Background -->
    <rect x="0" y="0" width="600" height="600" fill="#f0f0f0"/>
    
    <!-- Row 1: Basic paths -->
    <!-- Triangle (M, L, Z) -->
    <path d="M 50 50 L 150 50 L 100 130 Z" 
          fill="#e74c3c" stroke="#c0392b" stroke-width="3"/>
    
    <!-- Square using H and V -->
    <path d="M 200 50 h 100 v 80 h -100 Z" 
          fill="#3498db" stroke="#2980b9" stroke-width="3"/>
    
    <!-- Pentagon using L commands -->
    <path d="M 400 50 L 450 85 L 430 140 L 370 140 L 350 85 Z" 
          fill="#2ecc71" stroke="#27ae60" stroke-width="3"/>
    
    <!-- Row 2: Cubic Bezier curves -->
    <!-- Simple curve -->
    <path d="M 50 200 C 50 150, 150 150, 150 200" 
          fill="none" stroke="#9b59b6" stroke-width="4"/>
    
    <!-- S-curve using smooth cubic -->
    <path d="M 200 200 C 200 150, 250 150, 250 200 S 300 250, 300 200" 
          fill="none" stroke="#e67e22" stroke-width="4"/>
    
    <!-- Wave pattern -->
    <path d="M 350 200 C 375 150, 425 150, 450 200 C 475 250, 525 250, 550 200" 
          fill="none" stroke="#1abc9c" stroke-width="4"/>
    
    <!-- Row 3: Quadratic Bezier curves -->
    <!-- Simple quadratic -->
    <path d="M 50 320 Q 100 260, 150 320" 
          fill="none" stroke="#e74c3c" stroke-width="4"/>
    
    <!-- Smooth quadratic chain -->
    <path d="M 200 320 Q 230 270, 260 320 T 320 320 T 380 320" 
          fill="none" stroke="#3498db" stroke-width="4"/>
    
    <!-- Row 4: Arcs -->
    <!-- Semi-circle arc -->
    <path d="M 430 280 A 50 50 0 1 1 430 380" 
          fill="none" stroke="#2ecc71" stroke-width="4"/>
    
    <!-- Small arc -->
    <path d="M 500 280 A 30 30 0 0 1 560 320" 
          fill="none" stroke="#9b59b6" stroke-width="4"/>
    
    <!-- Row 5: Filled curve shapes -->
    <!-- Heart shape -->
    <path d="M 100 450 
             C 100 420, 50 420, 50 460 
             C 50 500, 100 530, 100 550 
             C 100 530, 150 500, 150 460 
             C 150 420, 100 420, 100 450 Z" 
          fill="#e74c3c" stroke="#c0392b" stroke-width="2"/>
    
    <!-- Leaf shape -->
    <path d="M 250 550 
             Q 200 500, 250 430 
             Q 300 500, 250 550 Z" 
          fill="#27ae60" stroke="#1e8449" stroke-width="2"/>
    
    <!-- Teardrop -->
    <path d="M 400 430 
             C 400 430, 350 490, 400 550 
             C 450 490, 400 430, 400 430 Z" 
          fill="#3498db" stroke="#2980b9" stroke-width="2"/>
    
    <!-- Cloud shape using arcs -->
    <path d="M 480 520 
             A 25 25 0 1 1 520 500 
             A 30 30 0 1 1 570 510 
             A 20 20 0 1 1 580 540 
             L 480 540 Z" 
          fill="#ecf0f1" stroke="#bdc3c7" stroke-width="2"/>
    
    <!-- Row 6: Complex paths with all features -->
    <!-- Star using lines -->
    <path d="M 100 580 L 110 610 L 145 610 L 118 630 L 128 665 
             L 100 645 L 72 665 L 82 630 L 55 610 L 90 610 Z" 
          fill="#f1c40f" stroke="#f39c12" stroke-width="2"/>
    
    <!-- Abstract shape -->
    <path d="M 200 580 
             Q 220 560, 250 580 
             C 280 600, 280 640, 250 660 
             L 200 660 
             C 170 640, 170 600, 200 580 Z" 
          fill="#9b59b6" stroke="#8e44ad" stroke-width="2"/>
    
    <!-- Labels -->
    <text x="80" y="175" fill="#333" font-size="12">Triangle</text>
    <text x="220" y="175" fill="#333" font-size="12">Square (H/V)</text>
    <text x="370" y="175" fill="#333" font-size="12">Pentagon</text>
    <text x="70" y="235" fill="#333" font-size="10">Cubic</text>
    <text x="220" y="235" fill="#333" font-size="10">Smooth Cubic</text>
    <text x="420" y="235" fill="#333" font-size="10">Wave</text>
    <text x="70" y="355" fill="#333" font-size="10">Quadratic</text>
    <text x="250" y="355" fill="#333" font-size="10">Smooth Quad Chain</text>
    <text x="460" y="400" fill="#333" font-size="10">Arcs</text>
</svg>
"""

print("="*60)
print("PHASE 5 COMPLETE - PATH RENDERING TEST")
print("="*60)

# Parse
scene = parse_svg(test_svg)
print(f"\nParsed SVG: {int(scene.width)}x{int(scene.height)}")

# Count elements
paths = scene.find('path')
rects = scene.find('rect')
texts = scene.find('text')
print(f"Elements: {len(paths)} paths, {len(rects)} rects, {len(texts)} text labels")

# Show path info
print(f"\nPath details:")
for i, path in enumerate(paths, 1):
    cmds = len(path.path_commands) if path.path_commands else 0
    d_preview = path.d[:40] + "..." if len(path.d) > 40 else path.d
    print(f"  {i:2}. [{cmds:2} cmds] {d_preview}")

# Render
print(f"\nRendering...")
engine = RenderEngine(scene.width, scene.height)
engine.render(scene)

# Export
export_png(engine, "phase5_paths.png")
print(f"\nExported: phase5_paths.png")

print("Supported: M, L, H, V, C, S, Q, T, A, Z commands")
print("Features: Fill, Stroke, Curves, Arcs, Closed regions")

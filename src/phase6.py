"""
Phase 6 Test - Advanced Features & Validation

Tests:
- Complete transform support (translate, rotate, scale, skew)
- Group element handling
- Enhanced PNG export
- Validation toolkit
"""

from parser import parse_svg
from renderer import RenderEngine
from export import export_png, get_image_info
from validate import run_validation

# Test SVG with all Phase 6 features
test_svg = """
<svg width="600" height="500">
    <rect x="0" y="0" width="600" height="500" fill="#1a1a2e"/>
    
    <!-- Group with transform -->
    <g transform="translate(100, 100)">
        <text x="0" y="-20" fill="white" font-size="14">Group Transform</text>
        
        <!-- Nested transforms -->
        <rect x="0" y="0" width="60" height="60" fill="#e94560"/>
        
        <g transform="translate(80, 0) rotate(15)">
            <rect x="0" y="0" width="60" height="60" fill="#0f3460"/>
        </g>
        
        <g transform="translate(160, 0) scale(0.8)">
            <rect x="0" y="0" width="60" height="60" fill="#16213e"/>
        </g>
    </g>
    
    <!-- SkewX test -->
    <g transform="translate(400, 100)">
        <text x="0" y="-20" fill="white" font-size="14">SkewX Transform</text>
        <rect x="0" y="0" width="60" height="60" fill="#e94560" transform="skewX(20)"/>
    </g>
    
    <!-- SkewY test -->
    <g transform="translate(400, 220)">
        <text x="0" y="-20" fill="white" font-size="14">SkewY Transform</text>
        <rect x="0" y="0" width="60" height="60" fill="#0f3460" transform="skewY(15)"/>
    </g>
    
    <!-- Rotated rectangle -->
    <g transform="translate(100, 280)">
        <text x="0" y="-20" fill="white" font-size="14">Rotated Rect (→ Polygon)</text>
        <rect x="0" y="0" width="80" height="50" fill="#e94560" 
              transform="rotate(30, 40, 25)"/>
    </g>
    
    <!-- Combined transforms -->
    <g transform="translate(300, 300)">
        <text x="0" y="-20" fill="white" font-size="14">Combined Transforms</text>
        <rect x="0" y="0" width="50" height="50" fill="#0f3460"
              transform="translate(20, 20) rotate(45) scale(1.2)"/>
    </g>
    
    <!-- Circles with transforms -->
    <g transform="translate(100, 420)">
        <text x="0" y="-20" fill="white" font-size="14">Scaled Shapes</text>
        <circle cx="30" cy="30" r="25" fill="#e94560"/>
        <circle cx="100" cy="30" r="25" fill="#0f3460" transform="scale(1.5, 0.8)"/>
        <ellipse cx="200" cy="30" rx="30" ry="20" fill="#16213e" transform="rotate(30)"/>
    </g>
    
    <!-- Decorative border -->
    <rect x="10" y="10" width="580" height="480" fill="none" 
          stroke="#e94560" stroke-width="3" rx="10" ry="10"/>
</svg>
"""

print("="*60)
print("PHASE 6 - ADVANCED FEATURES TEST")
print("="*60)

# Parse and render
scene = parse_svg(test_svg)
print(f"\nCanvas: {int(scene.width)}x{int(scene.height)}")

engine = RenderEngine(scene.width, scene.height)
engine.render(scene)

# Get info
info = get_image_info(engine)
print(f"Rendered: {info['width']}x{info['height']} ({info['size_kb']:.1f}KB)")

# Export with metadata
export_png(engine, "phase6_transforms.png", 
           metadata={"Phase": "6", "Features": "Transforms, Groups, Skew"})

print("\n" + "-"*60)
print("Running Validation Suite...")
print("-"*60)

# Run validation
run_validation()

print("\n" + "="*60)
print("Phase 6 Complete!")
print("="*60)
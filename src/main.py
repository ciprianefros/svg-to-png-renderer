from parser import parse_svg
from renderer import RenderEngine
from export import export_png

# Geometric Sunset Landscape - showcasing all Phase 1-4 features
artwork = """
<svg width="800" height="600">
    <!-- Sky gradient using layered rectangles -->
    <rect x="0" y="0" width="800" height="150" fill="#1a0533"/>
    <rect x="0" y="150" width="800" height="100" fill="#3d1a5c"/>
    <rect x="0" y="250" width="800" height="80" fill="#7a2a5c"/>
    <rect x="0" y="330" width="800" height="70" fill="#cc4a3a"/>
    <rect x="0" y="400" width="800" height="50" fill="#ff7733"/>
    
    <!-- Sun (layered circles for glow effect) -->
    <circle cx="400" cy="380" r="120" fill="#ffcc00" opacity="0.2"/>
    <circle cx="400" cy="380" r="90" fill="#ffaa00" opacity="0.4"/>
    <circle cx="400" cy="380" r="65" fill="#ff8800" opacity="0.6"/>
    <circle cx="400" cy="380" r="45" fill="#ff6600"/>
    
    <!-- Ground/water -->
    <rect x="0" y="450" width="800" height="150" fill="#1a2a3a"/>
    
    <!-- Sun reflection on water (ellipses) -->
    <ellipse cx="400" cy="500" rx="60" ry="8" fill="#ff6600" opacity="0.6"/>
    <ellipse cx="400" cy="520" rx="45" ry="5" fill="#ff8800" opacity="0.4"/>
    <ellipse cx="400" cy="540" rx="30" ry="3" fill="#ffaa00" opacity="0.3"/>
    
    <!-- Mountains (polygons) -->
    <polygon points="0,450 150,280 300,450" fill="#2d1f3d" stroke="#1a1025" stroke-width="2"/>
    <polygon points="200,450 400,200 600,450" fill="#3d2a4d" stroke="#2d1a3d" stroke-width="2"/>
    <polygon points="500,450 700,300 800,450" fill="#2d1f3d" stroke="#1a1025" stroke-width="2"/>
    
    <!-- Stars (small circles) -->
    <circle cx="100" cy="50" r="2" fill="white"/>
    <circle cx="250" cy="80" r="1" fill="white" opacity="0.8"/>
    <circle cx="180" cy="30" r="1.5" fill="white"/>
    <circle cx="550" cy="40" r="2" fill="white"/>
    <circle cx="700" cy="70" r="1" fill="white" opacity="0.7"/>
    <circle cx="650" cy="25" r="1.5" fill="white"/>
    <circle cx="450" cy="60" r="1" fill="white" opacity="0.6"/>
    <circle cx="320" cy="45" r="2" fill="white" opacity="0.9"/>
    
    <!-- Shooting star (dashed line) -->
    <line x1="50" y1="100" x2="150" y2="130" stroke="white" stroke-width="2" 
          stroke-dasharray="15,8,5,8" stroke-linecap="round"/>
    
    <!-- City silhouette (rectangles with rounded corners) -->
    <rect x="50" y="380" width="40" height="70" fill="#1a1025"/>
    <rect x="95" y="350" width="35" height="100" fill="#1a1025"/>
    <rect x="135" y="370" width="30" height="80" fill="#1a1025"/>
    
    <rect x="620" y="360" width="45" height="90" fill="#1a1025"/>
    <rect x="670" y="380" width="35" height="70" fill="#1a1025"/>
    <rect x="710" y="340" width="50" height="110" fill="#1a1025"/>
    <rect x="765" y="370" width="35" height="80" fill="#1a1025"/>
    
    <!-- Building windows (small rectangles) -->
    <rect x="55" y="390" width="8" height="8" fill="#ffff66" opacity="0.8"/>
    <rect x="72" y="400" width="8" height="8" fill="#ffff66" opacity="0.6"/>
    <rect x="100" y="360" width="8" height="8" fill="#ffff66" opacity="0.9"/>
    <rect x="115" y="380" width="8" height="8" fill="#ffff66" opacity="0.5"/>
    
    <rect x="630" y="375" width="8" height="8" fill="#ffff66" opacity="0.7"/>
    <rect x="645" y="400" width="8" height="8" fill="#ffff66" opacity="0.5"/>
    <rect x="720" y="355" width="10" height="10" fill="#ffff66" opacity="0.8"/>
    <rect x="740" y="380" width="8" height="8" fill="#ffff66" opacity="0.6"/>
    
    <!-- Waves on water (polylines with different joins) -->
    <polyline points="0,470 40,465 80,475 120,465 160,472 200,463 240,475 280,465 320,470" 
              stroke="#3a4a5a" stroke-width="2" fill="none" stroke-linejoin="round" stroke-linecap="round"/>
    <polyline points="320,470 360,462 400,472 440,463 480,470 520,460 560,473 600,463 640,470 680,462 720,472 760,465 800,470" 
              stroke="#3a4a5a" stroke-width="2" fill="none" stroke-linejoin="round" stroke-linecap="round"/>
    
    <polyline points="0,490 50,485 100,492 150,483 200,490 250,482 300,493 350,484 400,490" 
              stroke="#2a3a4a" stroke-width="1.5" fill="none" stroke-linejoin="round"/>
    <polyline points="400,490 450,482 500,492 550,483 600,490 650,481 700,493 750,484 800,490" 
              stroke="#2a3a4a" stroke-width="1.5" fill="none" stroke-linejoin="round"/>
    
    <!-- Boat silhouette -->
    <polygon points="350,475 370,460 450,460 470,475" fill="#1a1025"/>
    <line x1="400" y1="460" x2="400" y2="430" stroke="#1a1025" stroke-width="3"/>
    <polygon points="400,430 400,445 430,445" fill="#2a1a35"/>
    
    <!-- Birds (simple V shapes with polylines) -->
    <polyline points="200,180 210,175 220,180" stroke="#1a1025" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
    <polyline points="230,195 238,191 246,195" stroke="#1a1025" stroke-width="1.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
    <polyline points="260,175 270,170 280,175" stroke="#1a1025" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
    
    <!-- Decorative frame -->
    <rect x="10" y="10" width="780" height="580" fill="none" stroke="#3d2a4d" stroke-width="4" rx="15" ry="15"/>
    <rect x="20" y="20" width="760" height="560" fill="none" stroke="#5d4a6d" stroke-width="2" rx="10" ry="10"/>
    
    <!-- Corner decorations (circles) -->
    <circle cx="30" cy="30" r="8" fill="none" stroke="#7a5a8a" stroke-width="2"/>
    <circle cx="770" cy="30" r="8" fill="none" stroke="#7a5a8a" stroke-width="2"/>
    <circle cx="30" cy="570" r="8" fill="none" stroke="#7a5a8a" stroke-width="2"/>
    <circle cx="770" cy="570" r="8" fill="none" stroke="#7a5a8a" stroke-width="2"/>
    
    <!-- Signature line -->
    <line x1="620" y1="555" x2="750" y2="555" stroke="#5d4a6d" stroke-width="1" stroke-dasharray="3,3"/>
</svg>
"""

# Abstract geometric art piece
abstract = """
<svg width="600" height="600">
    <!-- Background -->
    <rect x="0" y="0" width="600" height="600" fill="#0f0f1a"/>
    
    <!-- Concentric circles -->
    <circle cx="300" cy="300" r="250" fill="none" stroke="#ff6b6b" stroke-width="3"/>
    <circle cx="300" cy="300" r="200" fill="none" stroke="#feca57" stroke-width="3"/>
    <circle cx="300" cy="300" r="150" fill="none" stroke="#48dbfb" stroke-width="3"/>
    <circle cx="300" cy="300" r="100" fill="none" stroke="#ff9ff3" stroke-width="3"/>
    <circle cx="300" cy="300" r="50" fill="#1dd1a1" stroke="none"/>
    
    <!-- Diagonal lines through center -->
    <line x1="50" y1="50" x2="550" y2="550" stroke="#ff6b6b" stroke-width="2" opacity="0.6"/>
    <line x1="550" y1="50" x2="50" y2="550" stroke="#48dbfb" stroke-width="2" opacity="0.6"/>
    <line x1="300" y1="20" x2="300" y2="580" stroke="#feca57" stroke-width="2" opacity="0.6"/>
    <line x1="20" y1="300" x2="580" y2="300" stroke="#ff9ff3" stroke-width="2" opacity="0.6"/>
    
    <!-- Corner triangles -->
    <polygon points="0,0 100,0 0,100" fill="#ff6b6b" opacity="0.7"/>
    <polygon points="600,0 500,0 600,100" fill="#48dbfb" opacity="0.7"/>
    <polygon points="0,600 100,600 0,500" fill="#feca57" opacity="0.7"/>
    <polygon points="600,600 500,600 600,500" fill="#ff9ff3" opacity="0.7"/>
    
    <!-- Zigzag patterns -->
    <polyline points="50,150 80,120 110,150 140,120 170,150 200,120 230,150" 
              stroke="#1dd1a1" stroke-width="3" fill="none" stroke-linejoin="miter"/>
    <polyline points="370,150 400,120 430,150 460,120 490,150 520,120 550,150" 
              stroke="#1dd1a1" stroke-width="3" fill="none" stroke-linejoin="miter"/>
    
    <polyline points="50,450 80,480 110,450 140,480 170,450 200,480 230,450" 
              stroke="#1dd1a1" stroke-width="3" fill="none" stroke-linejoin="round"/>
    <polyline points="370,450 400,480 430,450 460,480 490,450 520,480 550,450" 
              stroke="#1dd1a1" stroke-width="3" fill="none" stroke-linejoin="round"/>
    
    <!-- Dashed orbit lines -->
    <ellipse cx="300" cy="300" rx="280" ry="100" fill="none" stroke="#ff6b6b" stroke-width="2" stroke-dasharray="10,5"/>
    <ellipse cx="300" cy="300" rx="100" ry="280" fill="none" stroke="#48dbfb" stroke-width="2" stroke-dasharray="10,5"/>
    
    <!-- Floating squares -->
    <rect x="80" y="250" width="40" height="40" fill="#feca57" opacity="0.8" rx="5" ry="5"/>
    <rect x="480" y="250" width="40" height="40" fill="#feca57" opacity="0.8" rx="5" ry="5"/>
    <rect x="250" y="80" width="40" height="40" fill="#ff9ff3" opacity="0.8" rx="5" ry="5"/>
    <rect x="310" y="480" width="40" height="40" fill="#ff9ff3" opacity="0.8" rx="5" ry="5"/>
    
    <!-- Small accent circles -->
    <circle cx="150" cy="150" r="15" fill="#ff6b6b"/>
    <circle cx="450" cy="150" r="15" fill="#48dbfb"/>
    <circle cx="150" cy="450" r="15" fill="#feca57"/>
    <circle cx="450" cy="450" r="15" fill="#ff9ff3"/>
    
    <!-- Hexagon in center -->
    <polygon points="300,230 360,265 360,335 300,370 240,335 240,265" 
             fill="none" stroke="white" stroke-width="2" stroke-linejoin="bevel"/>
</svg>
"""

print("SVG-to-PNG Renderer - Phase 4 Complete")

# Artwork 1: Sunset landscape
scene1 = parse_svg(artwork)
print(f"\n[1] Rendering 'Sunset Landscape': {int(scene1.width)}x{int(scene1.height)}")
engine1 = RenderEngine(scene1.width, scene1.height)
engine1.render(scene1)
export_png(engine1, "artwork_sunset.png")

# Artwork 2: Abstract geometric
scene2 = parse_svg(abstract)
print(f"\n[2] Rendering 'Abstract Geometric': {int(scene2.width)}x{int(scene2.height)}")
engine2 = RenderEngine(scene2.width, scene2.height)
engine2.render(scene2)
export_png(engine2, "artwork_abstract.png")
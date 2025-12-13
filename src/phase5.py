"""
Phase 5 Artwork - Moonlit Koi Pond
A beautiful demonstration of SVG path rendering with curves, arcs, and fills.
"""

from parser import parse_svg
from renderer import RenderEngine
from export import export_png

artwork = """
<svg width="800" height="800">
    <!-- Night sky gradient -->
    <rect x="0" y="0" width="800" height="200" fill="#0a0a1a"/>
    <rect x="0" y="200" width="800" height="100" fill="#0f1525"/>
    <rect x="0" y="300" width="800" height="100" fill="#141e30"/>
    
    <!-- Stars -->
    <circle cx="50" cy="40" r="1" fill="white"/>
    <circle cx="150" cy="80" r="1.5" fill="white" opacity="0.8"/>
    <circle cx="250" cy="30" r="1" fill="white"/>
    <circle cx="380" cy="60" r="2" fill="white" opacity="0.9"/>
    <circle cx="500" cy="25" r="1" fill="white"/>
    <circle cx="600" cy="70" r="1.5" fill="white" opacity="0.7"/>
    <circle cx="720" cy="45" r="1" fill="white"/>
    <circle cx="680" cy="90" r="1" fill="white" opacity="0.6"/>
    <circle cx="100" cy="120" r="1" fill="white" opacity="0.5"/>
    <circle cx="450" cy="100" r="1" fill="white"/>
    
    <!-- Full Moon with glow -->
    <circle cx="650" cy="120" r="80" fill="#1a1a2e" opacity="0.3"/>
    <circle cx="650" cy="120" r="60" fill="#2a2a4e" opacity="0.4"/>
    <circle cx="650" cy="120" r="45" fill="#fffacd" opacity="0.8"/>
    <circle cx="650" cy="120" r="42" fill="#fff8dc"/>
    <!-- Moon craters -->
    <circle cx="635" cy="105" r="8" fill="#f0e68c" opacity="0.3"/>
    <circle cx="665" cy="130" r="5" fill="#f0e68c" opacity="0.2"/>
    <circle cx="645" cy="140" r="6" fill="#f0e68c" opacity="0.25"/>
    
    <!-- Distant mountains -->
    <path d="M 0 350 Q 100 250, 200 320 Q 280 280, 350 330 Q 450 250, 550 310 
             Q 650 260, 750 320 L 800 350 L 800 400 L 0 400 Z" 
          fill="#1a1a2e"/>
    <path d="M 0 380 Q 150 300, 300 360 Q 400 310, 500 350 Q 600 300, 700 340 
             Q 750 320, 800 350 L 800 400 L 0 400 Z" 
          fill="#252540"/>
    
    <!-- Water/pond area -->
    <rect x="0" y="400" width="800" height="400" fill="#0a1628"/>
    
    <!-- Moon reflection on water -->
    <ellipse cx="650" cy="450" rx="50" ry="15" fill="#fffacd" opacity="0.15"/>
    <ellipse cx="650" cy="480" rx="35" ry="10" fill="#fffacd" opacity="0.1"/>
    <ellipse cx="650" cy="510" rx="25" ry="6" fill="#fffacd" opacity="0.08"/>
    <ellipse cx="650" cy="540" rx="20" ry="4" fill="#fffacd" opacity="0.05"/>
    
    <!-- Water ripples -->
    <path d="M 0 420 Q 100 415, 200 420 Q 300 425, 400 420 Q 500 415, 600 420 
             Q 700 425, 800 420" fill="none" stroke="#1a3050" stroke-width="1" opacity="0.5"/>
    <path d="M 0 460 Q 150 455, 300 460 Q 450 465, 600 460 Q 700 455, 800 460" 
          fill="none" stroke="#1a3050" stroke-width="1" opacity="0.4"/>
    <path d="M 0 520 Q 200 515, 400 520 Q 600 525, 800 520" 
          fill="none" stroke="#1a3050" stroke-width="1" opacity="0.3"/>
    <path d="M 0 600 Q 100 595, 200 600 Q 400 605, 600 600 Q 700 595, 800 600" 
          fill="none" stroke="#1a3050" stroke-width="1" opacity="0.3"/>
    
    <!-- Koi Fish 1 - Large orange/white -->
    <path d="M 180 500 
             C 200 480, 260 470, 300 490 
             C 340 510, 350 530, 320 550 
             C 290 570, 230 560, 200 540 
             C 170 520, 160 520, 180 500 Z" 
          fill="#ff6b35" stroke="#cc5528" stroke-width="2"/>
    <!-- Koi 1 white patches -->
    <path d="M 220 510 C 240 500, 270 505, 280 520 C 270 530, 240 525, 220 510 Z" 
          fill="#fff5ee" opacity="0.9"/>
    <path d="M 260 530 C 275 525, 290 530, 295 545 C 280 550, 265 545, 260 530 Z" 
          fill="#fff5ee" opacity="0.8"/>
    <!-- Koi 1 eye -->
    <circle cx="195" cy="505" r="5" fill="#1a1a1a"/>
    <circle cx="193" cy="503" r="2" fill="white"/>
    <!-- Koi 1 tail -->
    <path d="M 310 520 C 340 500, 370 510, 360 530 C 370 540, 340 560, 310 540" 
          fill="#ff6b35" stroke="#cc5528" stroke-width="1"/>
    <!-- Koi 1 fins -->
    <path d="M 240 490 C 250 470, 270 475, 265 495" 
          fill="none" stroke="#ff8c5a" stroke-width="3" opacity="0.7"/>
    <path d="M 270 555 C 280 570, 295 565, 290 550" 
          fill="none" stroke="#ff8c5a" stroke-width="3" opacity="0.7"/>
    
    <!-- Koi Fish 2 - White/red -->
    <path d="M 500 620 
             C 480 600, 440 590, 410 610 
             C 380 630, 375 660, 400 680 
             C 425 700, 470 695, 490 670 
             C 510 645, 520 640, 500 620 Z" 
          fill="#faf0e6" stroke="#d4c4b4" stroke-width="2"/>
    <!-- Koi 2 red patches -->
    <path d="M 460 630 C 445 620, 420 625, 415 645 C 430 655, 455 650, 460 630 Z" 
          fill="#dc3545" opacity="0.85"/>
    <path d="M 430 665 C 415 660, 400 670, 410 685 C 425 690, 440 680, 430 665 Z" 
          fill="#dc3545" opacity="0.8"/>
    <!-- Koi 2 eye -->
    <circle cx="490" cy="635" r="4" fill="#1a1a1a"/>
    <circle cx="492" cy="633" r="1.5" fill="white"/>
    <!-- Koi 2 tail -->
    <path d="M 395 650 C 365 630, 340 645, 355 665 C 340 680, 365 695, 395 675" 
          fill="#faf0e6" stroke="#d4c4b4" stroke-width="1"/>
    
    <!-- Koi Fish 3 - Small golden -->
    <path d="M 600 550 
             C 590 540, 560 535, 540 545 
             C 520 555, 515 575, 535 585 
             C 555 595, 585 590, 595 575 
             C 605 560, 610 560, 600 550 Z" 
          fill="#ffd700" stroke="#daa520" stroke-width="1.5"/>
    <circle cx="595" cy="555" r="3" fill="#1a1a1a"/>
    <circle cx="597" cy="553" r="1" fill="white"/>
    <!-- Koi 3 tail -->
    <path d="M 530 565 C 510 555, 495 565, 505 575 C 495 585, 510 595, 530 580" 
          fill="#ffd700" stroke="#daa520" stroke-width="1"/>
    
    <!-- Lily pads -->
    <!-- Pad 1 -->
    <ellipse cx="120" cy="580" rx="45" ry="25" fill="#2d5a27"/>
    <path d="M 120 555 L 120 580" stroke="#1a3d18" stroke-width="2"/>
    <ellipse cx="120" cy="580" rx="42" ry="22" fill="#3d7a37" opacity="0.7"/>
    <!-- Pad 1 - V notch -->
    <path d="M 120 555 L 130 580 L 120 570 L 110 580 Z" fill="#0a1628"/>
    
    <!-- Pad 2 -->
    <ellipse cx="80" cy="650" rx="35" ry="20" fill="#2d5a27"/>
    <ellipse cx="80" cy="650" rx="32" ry="17" fill="#3d7a37" opacity="0.7"/>
    <path d="M 80 630 L 88 650 L 80 643 L 72 650 Z" fill="#0a1628"/>
    
    <!-- Pad 3 -->
    <ellipse cx="700" cy="700" rx="50" ry="28" fill="#2d5a27"/>
    <ellipse cx="700" cy="700" rx="46" ry="24" fill="#3d7a37" opacity="0.7"/>
    <path d="M 700 672 L 712 700 L 700 690 L 688 700 Z" fill="#0a1628"/>
    
    <!-- Lotus flower on pad 1 -->
    <!-- Outer petals -->
    <path d="M 120 540 C 100 530, 85 545, 95 560 C 105 570, 115 565, 120 555" 
          fill="#ffb6c1" stroke="#ff69b4" stroke-width="1"/>
    <path d="M 120 540 C 140 530, 155 545, 145 560 C 135 570, 125 565, 120 555" 
          fill="#ffb6c1" stroke="#ff69b4" stroke-width="1"/>
    <path d="M 105 550 C 85 555, 80 570, 95 575 C 105 580, 112 570, 110 560" 
          fill="#ffc0cb" stroke="#ff69b4" stroke-width="1"/>
    <path d="M 135 550 C 155 555, 160 570, 145 575 C 135 580, 128 570, 130 560" 
          fill="#ffc0cb" stroke="#ff69b4" stroke-width="1"/>
    <!-- Inner petals -->
    <path d="M 120 545 C 110 540, 105 550, 112 558 C 116 562, 118 558, 120 552" 
          fill="#ffe4e9" stroke="#ffb6c1" stroke-width="0.5"/>
    <path d="M 120 545 C 130 540, 135 550, 128 558 C 124 562, 122 558, 120 552" 
          fill="#ffe4e9" stroke="#ffb6c1" stroke-width="0.5"/>
    <!-- Lotus center -->
    <circle cx="120" cy="555" r="6" fill="#ffd700"/>
    <circle cx="118" cy="553" r="1" fill="#daa520"/>
    <circle cx="122" cy="554" r="1" fill="#daa520"/>
    <circle cx="120" cy="557" r="1" fill="#daa520"/>
    
    <!-- Cherry blossom branch from top left -->
    <path d="M 0 150 Q 50 180, 100 160 Q 150 140, 180 170 Q 210 200, 250 180" 
          fill="none" stroke="#4a3728" stroke-width="6"/>
    <path d="M 100 160 Q 120 130, 140 145" 
          fill="none" stroke="#4a3728" stroke-width="3"/>
    <path d="M 180 170 Q 200 150, 210 165" 
          fill="none" stroke="#4a3728" stroke-width="2"/>
    
    <!-- Cherry blossoms -->
    <!-- Blossom 1 -->
    <circle cx="140" cy="140" r="12" fill="#ffb7c5"/>
    <circle cx="140" cy="140" r="8" fill="#ffc1cc"/>
    <circle cx="140" cy="140" r="4" fill="#ffd700"/>
    
    <!-- Blossom 2 -->
    <circle cx="100" cy="155" r="10" fill="#ffb7c5"/>
    <circle cx="100" cy="155" r="6" fill="#ffc1cc"/>
    <circle cx="100" cy="155" r="3" fill="#ffd700"/>
    
    <!-- Blossom 3 -->
    <circle cx="180" cy="165" r="11" fill="#ffb7c5"/>
    <circle cx="180" cy="165" r="7" fill="#ffc1cc"/>
    <circle cx="180" cy="165" r="3.5" fill="#ffd700"/>
    
    <!-- Blossom 4 -->
    <circle cx="210" cy="160" r="9" fill="#ffb7c5"/>
    <circle cx="210" cy="160" r="5" fill="#ffc1cc"/>
    <circle cx="210" cy="160" r="2.5" fill="#ffd700"/>
    
    <!-- Blossom 5 -->
    <circle cx="250" cy="175" r="10" fill="#ffb7c5"/>
    <circle cx="250" cy="175" r="6" fill="#ffc1cc"/>
    <circle cx="250" cy="175" r="3" fill="#ffd700"/>
    
    <!-- Falling petals -->
    <ellipse cx="280" cy="250" rx="6" ry="4" fill="#ffb7c5" opacity="0.7"/>
    <ellipse cx="150" cy="300" rx="5" ry="3" fill="#ffc1cc" opacity="0.6"/>
    <ellipse cx="220" cy="350" rx="4" ry="3" fill="#ffb7c5" opacity="0.5"/>
    <ellipse cx="100" cy="380" rx="5" ry="3" fill="#ffc1cc" opacity="0.4"/>
    <ellipse cx="300" cy="320" rx="4" ry="2.5" fill="#ffb7c5" opacity="0.5"/>
    
    <!-- Fireflies/sparkles on water -->
    <circle cx="200" cy="480" r="2" fill="#ffffaa" opacity="0.6"/>
    <circle cx="350" cy="520" r="1.5" fill="#ffffaa" opacity="0.5"/>
    <circle cx="450" cy="560" r="2" fill="#ffffaa" opacity="0.4"/>
    <circle cx="550" cy="500" r="1.5" fill="#ffffaa" opacity="0.5"/>
    <circle cx="300" cy="620" r="2" fill="#ffffaa" opacity="0.3"/>
    <circle cx="620" cy="660" r="1.5" fill="#ffffaa" opacity="0.4"/>
    
    <!-- Decorative frame -->
    <rect x="15" y="15" width="770" height="770" fill="none" 
          stroke="#2a1a0a" stroke-width="8" rx="10" ry="10"/>
    <rect x="25" y="25" width="750" height="750" fill="none" 
          stroke="#4a3a2a" stroke-width="2" rx="5" ry="5"/>
    
    <!-- Signature corner decoration -->
    <path d="M 720 750 Q 740 740, 760 750 Q 750 760, 740 755 Q 730 765, 720 750" 
          fill="#4a3a2a" opacity="0.5"/>
</svg>
"""

print("="*60)
print(" MOONLIT KOI POND - SVG Artwork")
print("="*60)

# Parse
scene = parse_svg(artwork)
print(f"\nCanvas: {int(scene.width)}x{int(scene.height)}px")

# Count elements
paths = scene.find('path')
circles = scene.find('circle')
ellipses = scene.find('ellipse')
rects = scene.find('rect')
print(f"Elements: {len(paths)} paths, {len(circles)} circles, {len(ellipses)} ellipses, {len(rects)} rects")
print(f"Total: {len(paths) + len(circles) + len(ellipses) + len(rects)} shapes")

# Render
print(f"\nRendering artwork...")
engine = RenderEngine(scene.width, scene.height)
engine.render(scene)

# Export
export_png(engine, "moonlit_koi_pond.png")
print(f"\n Exported: moonlit_koi_pond.png")

print("Features showcased:")
print("  • Bézier curves (koi fish bodies, branches)")
print("  • Layered shapes (moon glow, water depth)")
print("  • Organic forms (lotus flower, lily pads)")
print("  • Atmospheric effects (ripples, reflections)")

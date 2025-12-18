"""
Random SVG Art Generator - Creates procedural artwork.
"""

import random
import math
from typing import List, Tuple
from dataclasses import dataclass


@dataclass
class ArtConfig:
    """Configuration for art generation."""
    width: int = 800
    height: int = 600
    style: str = "geometric"  # geometric, organic, cosmic, minimal
    color_palette: str = "vibrant"  # vibrant, pastel, dark, monochrome
    complexity: int = 50  # 1-100


PALETTES = {
    "vibrant": ["#e74c3c", "#3498db", "#2ecc71", "#f39c12", "#9b59b6", "#1abc9c"],
    "pastel": ["#ffb3ba", "#baffc9", "#bae1ff", "#ffffba", "#ffdfba", "#e0bbE4"],
    "dark": ["#1a1a2e", "#16213e", "#0f3460", "#e94560", "#533483", "#0d0d0d"],
    "monochrome": ["#000000", "#333333", "#666666", "#999999", "#cccccc", "#ffffff"],
    "sunset": ["#ff6b6b", "#feca57", "#ff9ff3", "#54a0ff", "#5f27cd", "#341f97"],
    "ocean": ["#0a3d62", "#3c6382", "#60a3bc", "#82ccdd", "#b8e994", "#78e08f"],
    "forest": ["#1e3d14", "#2d5a27", "#3d7a37", "#5a9c4d", "#7dbd6a", "#a8d99c"],
}


class ArtGenerator:
    """Generates random SVG artwork."""
    
    def __init__(self, config: ArtConfig = None):
        self.config = config or ArtConfig()
        self.elements: List[str] = []
    
    def generate(self, style: str = None) -> str:
        """Generate complete SVG artwork."""
        style = style or self.config.style
        self.elements = []
        
        generators = {
            "geometric": self._geometric_art,
            "organic": self._organic_art,
            "cosmic": self._cosmic_art,
            "minimal": self._minimal_art,
            "waves": self._wave_art,
            "crystals": self._crystal_art,
        }
        
        generator = generators.get(style, self._geometric_art)
        generator()
        
        return self._build_svg()
    
    def _build_svg(self) -> str:
        """Build final SVG string."""
        w, h = self.config.width, self.config.height
        content = "\n    ".join(self.elements)
        return f'''<svg width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg">
    {content}
</svg>'''
    
    def _colors(self) -> List[str]:
        """Get current color palette."""
        return PALETTES.get(self.config.color_palette, PALETTES["vibrant"])
    
    def _pick_color(self, opacity: float = 1.0) -> str:
        """Pick a random color with optional opacity."""
        color = random.choice(self._colors())
        if opacity < 1.0:
            return f'{color}" opacity="{opacity}'
        return color
    
    # === Art Styles ===
    
    def _geometric_art(self):
        """Geometric shapes with clean lines."""
        w, h = self.config.width, self.config.height
        colors = self._colors()
        
        # Background
        self.elements.append(f'<rect x="0" y="0" width="{w}" height="{h}" fill="{colors[-1]}"/>')
        
        count = self.config.complexity // 2
        
        # Random geometric shapes
        for _ in range(count):
            shape = random.choice(["rect", "circle", "polygon", "line"])
            color = random.choice(colors[:-1])
            opacity = random.uniform(0.3, 0.9)
            
            if shape == "rect":
                x, y = random.randint(0, w), random.randint(0, h)
                rw, rh = random.randint(20, 150), random.randint(20, 150)
                rotation = random.randint(0, 360)
                self.elements.append(
                    f'<rect x="{x}" y="{y}" width="{rw}" height="{rh}" '
                    f'fill="{color}" opacity="{opacity}" '
                    f'transform="rotate({rotation}, {x+rw//2}, {y+rh//2})"/>'
                )
            elif shape == "circle":
                cx, cy = random.randint(0, w), random.randint(0, h)
                r = random.randint(10, 80)
                self.elements.append(
                    f'<circle cx="{cx}" cy="{cy}" r="{r}" '
                    f'fill="{color}" opacity="{opacity}"/>'
                )
            elif shape == "polygon":
                points = self._random_polygon(random.randint(3, 6))
                self.elements.append(
                    f'<polygon points="{points}" fill="{color}" opacity="{opacity}"/>'
                )
            else:  # line
                x1, y1 = random.randint(0, w), random.randint(0, h)
                x2, y2 = random.randint(0, w), random.randint(0, h)
                sw = random.randint(2, 8)
                self.elements.append(
                    f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
                    f'stroke="{color}" stroke-width="{sw}" opacity="{opacity}"/>'
                )
    
    def _organic_art(self):
        """Flowing, organic curves."""
        w, h = self.config.width, self.config.height
        colors = self._colors()
        
        self.elements.append(f'<rect x="0" y="0" width="{w}" height="{h}" fill="{colors[-1]}"/>')
        
        count = self.config.complexity // 3
        
        for _ in range(count):
            color = random.choice(colors[:-1])
            opacity = random.uniform(0.4, 0.8)
            
            # Random bezier blob
            cx, cy = random.randint(100, w-100), random.randint(100, h-100)
            size = random.randint(50, 150)
            
            path = self._blob_path(cx, cy, size)
            self.elements.append(
                f'<path d="{path}" fill="{color}" opacity="{opacity}"/>'
            )
        
        # Add flowing lines
        for _ in range(count // 2):
            color = random.choice(colors[:-1])
            path = self._flowing_curve()
            self.elements.append(
                f'<path d="{path}" fill="none" stroke="{color}" '
                f'stroke-width="{random.randint(2,6)}" opacity="0.6"/>'
            )
    
    def _cosmic_art(self):
        """Space-themed with stars, planets, nebulae."""
        w, h = self.config.width, self.config.height
        
        # Dark space background
        self.elements.append(f'<rect x="0" y="0" width="{w}" height="{h}" fill="#0a0a1a"/>')
        
        # Stars
        for _ in range(200):
            x, y = random.randint(0, w), random.randint(0, h)
            r = random.uniform(0.5, 2)
            opacity = random.uniform(0.3, 1.0)
            self.elements.append(
                f'<circle cx="{x}" cy="{y}" r="{r}" fill="white" opacity="{opacity}"/>'
            )
        
        # Nebula clouds
        nebula_colors = ["#ff6b6b", "#5f27cd", "#54a0ff", "#00d2d3"]
        for _ in range(self.config.complexity // 10):
            color = random.choice(nebula_colors)
            cx, cy = random.randint(0, w), random.randint(0, h)
            rx, ry = random.randint(100, 300), random.randint(50, 150)
            self.elements.append(
                f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" '
                f'fill="{color}" opacity="0.1"/>'
            )
        
        # Planets
        planet_colors = ["#feca57", "#ff6b6b", "#54a0ff", "#5f27cd", "#1dd1a1"]
        for _ in range(random.randint(1, 4)):
            cx, cy = random.randint(100, w-100), random.randint(100, h-100)
            r = random.randint(30, 80)
            color = random.choice(planet_colors)
            
            # Planet with glow
            self.elements.append(f'<circle cx="{cx}" cy="{cy}" r="{r+20}" fill="{color}" opacity="0.2"/>')
            self.elements.append(f'<circle cx="{cx}" cy="{cy}" r="{r+10}" fill="{color}" opacity="0.3"/>')
            self.elements.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}"/>')
            
            # Ring (sometimes)
            if random.random() > 0.5:
                self.elements.append(
                    f'<ellipse cx="{cx}" cy="{cy}" rx="{r+40}" ry="{r//3}" '
                    f'fill="none" stroke="{color}" stroke-width="3" opacity="0.5"/>'
                )
    
    def _minimal_art(self):
        """Clean, minimalist design."""
        w, h = self.config.width, self.config.height
        
        # White background
        self.elements.append(f'<rect x="0" y="0" width="{w}" height="{h}" fill="#fafafa"/>')
        
        colors = ["#2c3e50", "#e74c3c", "#3498db"]
        
        # Few carefully placed elements
        count = min(self.config.complexity // 10, 8)
        
        for i in range(count):
            shape = random.choice(["circle", "line", "rect"])
            color = colors[i % len(colors)]
            
            if shape == "circle":
                cx = w * (i + 1) // (count + 1)
                cy = h // 2 + random.randint(-100, 100)
                r = random.randint(20, 60)
                self.elements.append(
                    f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" '
                    f'stroke="{color}" stroke-width="2"/>'
                )
            elif shape == "line":
                x1, y1 = random.randint(50, w-50), random.randint(50, h-50)
                x2, y2 = x1 + random.randint(-200, 200), y1 + random.randint(-200, 200)
                self.elements.append(
                    f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
                    f'stroke="{color}" stroke-width="2"/>'
                )
            else:
                x, y = random.randint(50, w-150), random.randint(50, h-150)
                self.elements.append(
                    f'<rect x="{x}" y="{y}" width="100" height="100" '
                    f'fill="none" stroke="{color}" stroke-width="2"/>'
                )
    
    def _wave_art(self):
        """Layered wave patterns."""
        w, h = self.config.width, self.config.height
        colors = self._colors()
        
        self.elements.append(f'<rect x="0" y="0" width="{w}" height="{h}" fill="{colors[-1]}"/>')
        
        layers = self.config.complexity // 10 + 3
        
        for i in range(layers):
            color = colors[i % (len(colors) - 1)]
            y_base = h - (i * h // layers)
            
            points = [f"0,{h}"]
            for x in range(0, w + 20, 20):
                y = y_base + math.sin(x * 0.02 + i) * 30 + random.randint(-10, 10)
                points.append(f"{x},{int(y)}")
            points.append(f"{w},{h}")
            
            self.elements.append(
                f'<polygon points="{" ".join(points)}" fill="{color}" opacity="0.7"/>'
            )
    
    def _crystal_art(self):
        """Geometric crystal formations."""
        w, h = self.config.width, self.config.height
        colors = self._colors()
        
        self.elements.append(f'<rect x="0" y="0" width="{w}" height="{h}" fill="#1a1a2e"/>')
        
        count = self.config.complexity // 5
        
        for _ in range(count):
            cx, cy = random.randint(50, w-50), random.randint(50, h-50)
            size = random.randint(30, 100)
            sides = random.choice([4, 5, 6, 8])
            color = random.choice(colors[:-1])
            
            # Crystal with multiple layers
            for layer in range(3):
                scale = 1 - layer * 0.2
                opacity = 0.8 - layer * 0.2
                points = self._regular_polygon(cx, cy, size * scale, sides)
                self.elements.append(
                    f'<polygon points="{points}" fill="{color}" opacity="{opacity}"/>'
                )
    
    # === Helper Methods ===
    
    def _random_polygon(self, sides: int) -> str:
        """Generate random polygon points."""
        w, h = self.config.width, self.config.height
        cx, cy = random.randint(100, w-100), random.randint(100, h-100)
        size = random.randint(30, 100)
        return self._regular_polygon(cx, cy, size, sides)
    
    def _regular_polygon(self, cx: int, cy: int, r: int, sides: int) -> str:
        """Generate regular polygon centered at (cx, cy)."""
        points = []
        for i in range(sides):
            angle = (2 * math.pi * i / sides) - math.pi / 2
            x = cx + r * math.cos(angle)
            y = cy + r * math.sin(angle)
            points.append(f"{int(x)},{int(y)}")
        return " ".join(points)
    
    def _blob_path(self, cx: int, cy: int, size: int) -> str:
        """Generate organic blob shape."""
        points = []
        segments = 6
        
        for i in range(segments):
            angle = 2 * math.pi * i / segments
            r = size + random.randint(-size//3, size//3)
            x = cx + r * math.cos(angle)
            y = cy + r * math.sin(angle)
            points.append((x, y))
        
        # Build cubic bezier path
        path = f"M {points[0][0]:.0f} {points[0][1]:.0f}"
        
        for i in range(len(points)):
            p0 = points[i]
            p1 = points[(i + 1) % len(points)]
            
            cp1x = p0[0] + (p1[0] - p0[0]) * 0.5 + random.randint(-20, 20)
            cp1y = p0[1] + (p1[1] - p0[1]) * 0.5 + random.randint(-20, 20)
            
            path += f" Q {cp1x:.0f} {cp1y:.0f}, {p1[0]:.0f} {p1[1]:.0f}"
        
        return path + " Z"
    
    def _flowing_curve(self) -> str:
        """Generate flowing bezier curve."""
        w, h = self.config.width, self.config.height
        
        x, y = random.randint(0, w//4), random.randint(0, h)
        path = f"M {x} {y}"
        
        for _ in range(random.randint(3, 6)):
            cx1 = x + random.randint(50, 200)
            cy1 = y + random.randint(-100, 100)
            cx2 = cx1 + random.randint(50, 200)
            cy2 = cy1 + random.randint(-100, 100)
            x = cx2 + random.randint(50, 150)
            y = cy2 + random.randint(-50, 50)
            path += f" C {cx1} {cy1}, {cx2} {cy2}, {x} {y}"
        
        return path


def generate_art(style: str = "geometric", 
                 palette: str = "vibrant",
                 complexity: int = 50,
                 width: int = 800,
                 height: int = 600) -> str:
    """Quick function to generate art."""
    config = ArtConfig(
        width=width,
        height=height,
        style=style,
        color_palette=palette,
        complexity=complexity
    )
    return ArtGenerator(config).generate()
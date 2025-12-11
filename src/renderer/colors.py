import re

# Named colors lookup - comprehensive SVG color palette
COLORS = {
    # Basic colors
    'black': (0, 0, 0, 255), 'white': (255, 255, 255, 255),
    'red': (255, 0, 0, 255), 'green': (0, 128, 0, 255),
    'blue': (0, 0, 255, 255), 'yellow': (255, 255, 0, 255),
    
    # Extended colors
    'cyan': (0, 255, 255, 255), 'magenta': (255, 0, 255, 255),
    'orange': (255, 165, 0, 255), 'purple': (128, 0, 128, 255),
    'lime': (0, 255, 0, 255), 'pink': (255, 192, 203, 255),
    'brown': (165, 42, 42, 255), 'maroon': (128, 0, 0, 255),
    
    # Grays
    'gray': (128, 128, 128, 255), 'grey': (128, 128, 128, 255),
    'silver': (192, 192, 192, 255), 'darkgray': (169, 169, 169, 255),
    'lightgray': (211, 211, 211, 255), 'dimgray': (105, 105, 105, 255),
    
    # Blues and greens
    'navy': (0, 0, 128, 255), 'teal': (0, 128, 128, 255),
    'aqua': (0, 255, 255, 255), 'turquoise': (64, 224, 208, 255),
    'skyblue': (135, 206, 235, 255), 'steelblue': (70, 130, 180, 255),
    'lightblue': (173, 216, 230, 255), 'darkblue': (0, 0, 139, 255),
    'mediumblue': (0, 0, 205, 255), 'darkgreen': (0, 100, 0, 255),
    'lightgreen': (144, 238, 144, 255), 'seagreen': (46, 139, 87, 255),
    'olive': (128, 128, 0, 255), 'forestgreen': (34, 139, 34, 255),
    
    # Reds and oranges
    'crimson': (220, 20, 60, 255), 'salmon': (250, 128, 114, 255),
    'coral': (255, 127, 80, 255), 'tomato': (255, 99, 71, 255),
    'orangered': (255, 69, 0, 255), 'darkorange': (255, 140, 0, 255),
    'gold': (255, 215, 0, 255), 'khaki': (240, 230, 140, 255),
    
    # Purples and pinks
    'violet': (238, 130, 238, 255), 'plum': (221, 160, 221, 255),
    'orchid': (218, 112, 214, 255), 'fuchsia': (255, 0, 255, 255),
    'indigo': (75, 0, 130, 255), 'lavender': (230, 230, 250, 255),
    'hotpink': (255, 105, 180, 255), 'deeppink': (255, 20, 147, 255),
    
    # Neutrals and earth tones
    'beige': (245, 245, 220, 255), 'tan': (210, 180, 140, 255),
    'wheat': (245, 222, 179, 255), 'sienna': (160, 82, 45, 255),
    'chocolate': (210, 105, 30, 255), 'peru': (205, 133, 63, 255),
    'sandybrown': (244, 164, 96, 255),
}

def parse_color(s):
    """Parse color string to (r,g,b,a)."""
    if not s or s == 'none':
        return None
    s = s.strip().lower()
    
    if s.startswith('#'):
        h = s[1:]
        if len(h) == 3:
            return tuple(int(c*2, 16) for c in h) + (255,)
        if len(h) == 6:
            return (int(h[0:2],16), int(h[2:4],16), int(h[4:6],16), 255)
    
    if s.startswith('rgb'):
        nums = [int(float(n)) for n in re.findall(r'[\d.]+', s)]
        return tuple(nums[:3]) + (nums[3] if len(nums) > 3 else 255,)
    
    if s in COLORS:
        return COLORS[s]
    # if color is not found, we make the color black by default
    print(f"Warning: Unknown color '{s}', defaulting to black")
    return (0, 0, 0, 255)
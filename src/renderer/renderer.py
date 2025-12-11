"""
Complete rendering engine - buffer, colors, drawing, and rendering.
"""

import numpy as np
import re
from .transformer import apply_transform, parse_transform
from .colors import COLORS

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


class RenderEngine:
    """All-in-one rendering engine."""
    
    def __init__(self, width, height, bg='white'):
        self.w = int(width)
        self.h = int(height)
        self.buf = np.full((self.h, self.w, 4), parse_color(bg), dtype=np.uint8)
    
    def render(self, svg_root):
        """Render SVG element tree."""
        self._render(svg_root)
        return self
    
    def _render(self, elem, parent_transform=None):
        """Render element and children with transforms."""
        # Combine parent transform with element transform
        transform = parent_transform if parent_transform is not None else np.eye(3)
        
        if hasattr(elem, 'transform') and elem.transform:
            if isinstance(elem.transform, str):
                # Parse string to matrix
                elem_transform = parse_transform(elem.transform)
            else:
                elem_transform = elem.transform
            transform = transform @ elem_transform
            
        # Get colors with opacity
        fill = self._get_color(elem.fill, elem.opacity * getattr(elem, 'fill_opacity', 1))
        stroke = self._get_color(elem.stroke, elem.opacity * getattr(elem, 'stroke_opacity', 1))
        
        # Render by type with transform
        tag = elem.tag
        if tag == 'rect':
            rx = getattr(elem, 'rx', 0)
            ry = getattr(elem, 'ry', 0)
            self._rect(elem.x, elem.y, elem.width, elem.height, fill, stroke, elem.stroke_width, transform, rx, ry)
        elif tag == 'circle':
            cx, cy = apply_transform(elem.cx, elem.cy, transform)
            self._circle(cx, cy, elem.r, fill, stroke, elem.stroke_width)
        elif tag == 'ellipse':
            cx, cy = apply_transform(elem.cx, elem.cy, transform)
            self._ellipse(cx, cy, elem.rx, elem.ry, fill, stroke, elem.stroke_width)
        elif tag == 'line':
            if stroke:
                x1, y1 = apply_transform(elem.x1, elem.y1, transform)
                x2, y2 = apply_transform(elem.x2, elem.y2, transform)
                self._line(x1, y1, x2, y2, stroke)
        
        # Recurse with accumulated transform
        for child in elem.children:
            self._render(child, transform)
        
    def _get_color(self, color_str, opacity=1.0):
        """Parse color and apply opacity."""
        if not color_str or color_str == 'none':
            return None
        c = parse_color(color_str)
        if c and opacity < 1:
            c = c[:3] + (int(c[3] * opacity),)
        return c
    
    def _rect(self, x, y, w, h, fill, stroke, sw, transform=None, rx=0, ry=0):
        """Draw rectangle."""

        if transform is not None and not np.array_equal(transform, np.eye(3)):
            # Transform is applied
            corners = [
                apply_transform(x, y, transform),
                apply_transform(x+w, y, transform),
                apply_transform(x+w, y+h, transform),
                apply_transform(x, y+h, transform),
            ]
            # For now, use bounding box (proper polygon rendering in Phase 4)
            xs = [p[0] for p in corners]
            ys = [p[1] for p in corners]
            x, y = min(xs), min(ys)
            w, h = max(xs) - x, max(ys) - y
            rx, ry = 0, 0

        x, y, w, h = int(x), int(y), int(w), int(h)
        rx, ry = int(rx), int(ry)

        if rx == 0 and ry == 0:
            if fill:
                x1, y1 = max(0, x), max(0, y)
                x2, y2 = min(self.w, x+w), min(self.h, y+h)
                if x2 > x1 and y2 > y1:
                    self.buf[y1:y2, x1:x2] = fill
            
            if stroke:
                s = int(sw)
                self.buf[max(0,y):min(self.h,y+s), max(0,x):min(self.w,x+w)] = stroke
                self.buf[max(0,y+h-s):min(self.h,y+h), max(0,x):min(self.w,x+w)] = stroke
                self.buf[max(0,y):min(self.h,y+h), max(0,x):min(self.w,x+s)] = stroke
                self.buf[max(0,y):min(self.h,y+h), max(0,x+w-s):min(self.w,x+w)] = stroke
            return

        # Rounded corners
        rx = min(rx, w // 2)
        ry = min(ry, h // 2)

        if fill:
            # Center rectangle
            self.buf[max(0,y+ry):min(self.h,y+h-ry), max(0,x):min(self.w,x+w)] = fill
            # Top and bottom strips
            self.buf[max(0,y):min(self.h,y+ry), max(0,x+rx):min(self.w,x+w-rx)] = fill
            self.buf[max(0,y+h-ry):min(self.h,y+h), max(0,x+rx):min(self.w,x+w-rx)] = fill
            
            # Four rounded corners
            self._quarter_circle(x+rx, y+ry, rx, ry, fill, 'tl')
            self._quarter_circle(x+w-rx, y+ry, rx, ry, fill, 'tr')
            self._quarter_circle(x+rx, y+h-ry, rx, ry, fill, 'bl')
            self._quarter_circle(x+w-rx, y+h-ry, rx, ry, fill, 'br')   

        if stroke:
            s = int(sw)
            # Top edge
            self.buf[max(0,y):min(self.h,y+s), max(0,x+rx):min(self.w,x+w-rx)] = stroke
            # Bottom edge
            self.buf[max(0,y+h-s):min(self.h,y+h), max(0,x+rx):min(self.w,x+w-rx)] = stroke
            # Left edge
            self.buf[max(0,y+ry):min(self.h,y+h-ry), max(0,x):min(self.w,x+s)] = stroke
            # Right edge
            self.buf[max(0,y+ry):min(self.h,y+h-ry), max(0,x+w-s):min(self.w,x+w)] = stroke
            
            # Draw stroked corners
            self._quarter_circle_stroke(x+rx, y+ry, rx, ry, stroke, s, 'tl')
            self._quarter_circle_stroke(x+w-rx, y+ry, rx, ry, stroke, s, 'tr')
            self._quarter_circle_stroke(x+rx, y+h-ry, rx, ry, stroke, s, 'bl')
            self._quarter_circle_stroke(x+w-rx, y+h-ry, rx, ry, stroke, s, 'br')
    
    def _circle(self, cx, cy, r, fill, stroke, sw):
        """Draw circle with perfect stroke using distance check."""
        cx, cy, r = int(cx), int(cy), int(r)
        sw = int(sw) if stroke else 0
        
        # Calculate bounds
        outer_r = r + sw / 2
        inner_r = max(0, r - sw / 2)
        
        # Bounding box
        y_min = max(0, int(cy - outer_r - 1))
        y_max = min(self.h, int(cy + outer_r + 2))
        x_min = max(0, int(cx - outer_r - 1))
        x_max = min(self.w, int(cx + outer_r + 2))
        
        # Check each pixel in bounding box
        for y in range(y_min, y_max):
            for x in range(x_min, x_max):
                # Distance from center
                dist = ((x - cx)**2 + (y - cy)**2) ** 0.5
                
                # Stroke region
                if stroke and inner_r <= dist <= outer_r:
                    self.buf[y, x] = stroke
                # Fill region
                elif fill and dist <= inner_r:
                    self.buf[y, x] = fill
                # If no stroke, just check fill radius
                elif fill and not stroke and dist <= r:
                    self.buf[y, x] = fill

    def _quarter_circle(self, cx, cy, rx, ry, color, corner):
        """Draw a quarter circle for rounded corners."""
        for dy in range(-ry, ry + 1):
            for dx in range(-rx, rx + 1):
                # Check which quadrant
                if corner == 'tl' and (dx > 0 or dy > 0):
                    continue
                elif corner == 'tr' and (dx < 0 or dy > 0):
                    continue
                elif corner == 'bl' and (dx > 0 or dy < 0):
                    continue
                elif corner == 'br' and (dx < 0 or dy < 0):
                    continue
                
                # Ellipse equation
                dist = (dx * dx) / (rx * rx) + (dy * dy) / (ry * ry) if rx > 0 and ry > 0 else 0
                if dist <= 1.0:
                    px, py = int(cx + dx), int(cy + dy)
                    if 0 <= px < self.w and 0 <= py < self.h:
                        self.buf[py, px] = color

    def _quarter_circle_stroke(self, cx, cy, rx, ry, color, stroke_width, corner):
        """Draw a stroked quarter circle for rounded corner borders."""
        # Draw stroke as the area between outer and inner ellipse
        outer_rx = rx
        outer_ry = ry
        inner_rx = max(0, rx - stroke_width)
        inner_ry = max(0, ry - stroke_width)
        
        for dy in range(-outer_ry, outer_ry + 1):
            for dx in range(-outer_rx, outer_rx + 1):
                # Check which quadrant this stroke belongs to
                if corner == 'tl' and (dx > 0 or dy > 0):
                    continue
                elif corner == 'tr' and (dx < 0 or dy > 0):
                    continue
                elif corner == 'bl' and (dx > 0 or dy < 0):
                    continue
                elif corner == 'br' and (dx < 0 or dy < 0):
                    continue
                
                # Check if pixel is in stroke region
                if outer_rx > 0 and outer_ry > 0:
                    outer_dist = (dx * dx) / (outer_rx * outer_rx) + (dy * dy) / (outer_ry * outer_ry)
                else:
                    continue
                    
                if inner_rx > 0 and inner_ry > 0:
                    inner_dist = (dx * dx) / (inner_rx * inner_rx) + (dy * dy) / (inner_ry * inner_ry)
                else:
                    inner_dist = float('inf')
                
                # Draw if in stroke region
                if inner_dist >= 1.0 and outer_dist <= 1.0:
                    px, py = int(cx + dx), int(cy + dy)
                    if 0 <= px < self.w and 0 <= py < self.h:
                        self.buf[py, px] = color

    def _ellipse(self, cx, cy, rx, ry, fill, stroke, sw):
        """Draw ellipse with proper x and y radii."""
        cx, cy = int(cx), int(cy)
        rx, ry = int(rx), int(ry)
        sw = int(sw) if stroke else 0
        
        # Calculate bounds for stroke
        outer_rx = rx + sw / 2
        outer_ry = ry + sw / 2
        inner_rx = max(0, rx - sw / 2)
        inner_ry = max(0, ry - sw / 2)
        
        # Bounding box
        y_min = max(0, int(cy - outer_ry - 1))
        y_max = min(self.h, int(cy + outer_ry + 2))
        x_min = max(0, int(cx - outer_rx - 1))
        x_max = min(self.w, int(cx + outer_rx + 2))
        
        # Check each pixel using ellipse equation: (x/rx)² + (y/ry)² = 1
        for y in range(y_min, y_max):
            for x in range(x_min, x_max):
                dx = x - cx
                dy = y - cy
                
                # Ellipse distance metric
                if outer_rx > 0 and outer_ry > 0:
                    outer_dist = (dx * dx) / (outer_rx * outer_rx) + (dy * dy) / (outer_ry * outer_ry)
                else:
                    continue
                
                if inner_rx > 0 and inner_ry > 0:
                    inner_dist = (dx * dx) / (inner_rx * inner_rx) + (dy * dy) / (inner_ry * inner_ry)
                else:
                    inner_dist = float('inf')
                
                # Stroke region
                if stroke and inner_dist >= 1.0 and outer_dist <= 1.0:
                    self.buf[y, x] = stroke
                # Fill region
                elif fill and inner_dist <= 1.0:
                    self.buf[y, x] = fill
                # No stroke case
                elif fill and not stroke and outer_dist <= 1.0:
                    self.buf[y, x] = fill

    def _line(self, x0, y0, x1, y1, color):
        """Draw line (Bresenham)."""
        x0, y0, x1, y1 = int(x0), int(y0), int(x1), int(y1)
        dx, dy = abs(x1-x0), abs(y1-y0)
        sx, sy = (1 if x0<x1 else -1), (1 if y0<y1 else -1)
        err = dx - dy
        
        while True:
            if 0 <= x0 < self.w and 0 <= y0 < self.h:
                self.buf[y0, x0] = color
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x0 += sx
            if e2 < dx:
                err += dx
                y0 += sy
    
    def to_array(self):
        """Get pixel array."""
        return self.buf
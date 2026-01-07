"""
Shape rendering: rectangles, circles, ellipses.
"""

class ShapeRenderer:
    """Handles rendering of basic geometric shapes."""
    
    def __init__(self, buffer):
        self.buf = buffer
        self.h, self.w = buffer.shape[:2]
    
    def draw_rect(self, x, y, w, h, fill, stroke, sw, rx=0, ry=0):
        """
        Draw a rectangle with optional rounded corners.
        
        Args:
            x: Left edge X coordinate
            y: Top edge Y coordinate  
            w: Rectangle width
            h: Rectangle height
            fill: Fill color as (r, g, b, a) tuple or None
            stroke: Stroke color as (r, g, b, a) tuple or None
            sw: Stroke width in pixels
            rx: Horizontal corner radius (default 0)
            ry: Vertical corner radius (default 0)
        """
        x, y, w, h = int(x), int(y), int(w), int(h)
        rx, ry = int(rx), int(ry)
        
        if rx == 0 and ry == 0:
            # Simple rectangle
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
            self.buf[max(0,y+ry):min(self.h,y+h-ry), max(0,x):min(self.w,x+w)] = fill
            self.buf[max(0,y):min(self.h,y+ry), max(0,x+rx):min(self.w,x+w-rx)] = fill
            self.buf[max(0,y+h-ry):min(self.h,y+h), max(0,x+rx):min(self.w,x+w-rx)] = fill
            
            self._quarter_circle(x+rx, y+ry, rx, ry, fill, 'tl')
            self._quarter_circle(x+w-rx, y+ry, rx, ry, fill, 'tr')
            self._quarter_circle(x+rx, y+h-ry, rx, ry, fill, 'bl')
            self._quarter_circle(x+w-rx, y+h-ry, rx, ry, fill, 'br')
        
        if stroke:
            s = int(sw)
            self.buf[max(0,y):min(self.h,y+s), max(0,x+rx):min(self.w,x+w-rx)] = stroke
            self.buf[max(0,y+h-s):min(self.h,y+h), max(0,x+rx):min(self.w,x+w-rx)] = stroke
            self.buf[max(0,y+ry):min(self.h,y+h-ry), max(0,x):min(self.w,x+s)] = stroke
            self.buf[max(0,y+ry):min(self.h,y+h-ry), max(0,x+w-s):min(self.w,x+w)] = stroke
            
            self._quarter_circle_stroke(x+rx, y+ry, rx, ry, stroke, s, 'tl')
            self._quarter_circle_stroke(x+w-rx, y+ry, rx, ry, stroke, s, 'tr')
            self._quarter_circle_stroke(x+rx, y+h-ry, rx, ry, stroke, s, 'bl')
            self._quarter_circle_stroke(x+w-rx, y+h-ry, rx, ry, stroke, s, 'br')
    
    def draw_circle(self, cx, cy, r, fill, stroke, sw):
        """Circle is just an ellipse with rx=ry."""
        self.draw_ellipse(cx, cy, r, r, fill, stroke, sw)
    
    def draw_ellipse(self, cx, cy, rx, ry, fill, stroke, sw):
        """Draw an ellipse or a circle with stroke and fill."""
        cx, cy, rx, ry = int(cx), int(cy), int(rx), int(ry)
        sw = int(sw) if stroke else 0

        outer_rx, outer_ry = rx + sw / 2, ry + sw / 2
        inner_rx, inner_ry = max(0, rx - sw / 2), max(0, ry - sw / 2)

        for y in range(max(0, int(cy - outer_ry - 1)), min(self.h, int(cy + outer_ry + 2))):
            for x in range(max(0, int(cx - outer_rx - 1)), min(self.w, int(cx + outer_rx + 2))):
                dx, dy = x - cx, y - cy
                
                outer_dist = self._ellipse_dist(dx, dy, outer_rx, outer_ry)
                inner_dist = self._ellipse_dist(dx, dy, inner_rx, inner_ry)

                if stroke and inner_dist >= 1.0 and outer_dist <= 1.0:
                    self.buf[y, x] = stroke
                elif fill and inner_dist <= 1.0:
                    self.buf[y, x] = fill
                elif fill and not stroke and outer_dist <= 1.0:
                    self.buf[y, x] = fill
    
    def _ellipse_dist(self, dx, dy, rx, ry):
        """Normalized ellipse distance (1.0 = on boundary)."""
        if rx <= 0 or ry <= 0:
            return float('inf')
        return (dx * dx) / (rx * rx) + (dy * dy) / (ry * ry)

    def _in_quadrant(self, dx, dy, corner):
        """Check if point is in specified quadrant."""
        checks = {
            'tl': dx <= 0 and dy <= 0,
            'tr': dx >= 0 and dy <= 0,
            'bl': dx <= 0 and dy >= 0,
            'br': dx >= 0 and dy >= 0,
        }
        return checks.get(corner, False)

    def _quarter_circle(self, cx, cy, rx, ry, color, corner):
        """Draw filled quarter ellipse for rounded corners."""
        for dy in range(-ry, ry + 1):
            for dx in range(-rx, rx + 1):
                if not self._in_quadrant(dx, dy, corner):
                    continue
                if self._ellipse_dist(dx, dy, rx, ry) <= 1.0:
                    px, py = int(cx + dx), int(cy + dy)
                    if 0 <= px < self.w and 0 <= py < self.h:
                        self.buf[py, px] = color

    def _quarter_circle_stroke(self, cx, cy, rx, ry, color, width, corner):
        """Draw stroked quarter ellipse."""
        inner_rx, inner_ry = max(0, rx - width), max(0, ry - width)
        
        for dy in range(-ry, ry + 1):
            for dx in range(-rx, rx + 1):
                if not self._in_quadrant(dx, dy, corner):
                    continue
                
                outer_dist = self._ellipse_dist(dx, dy, rx, ry)
                inner_dist = self._ellipse_dist(dx, dy, inner_rx, inner_ry)
                
                if inner_dist >= 1.0 and outer_dist <= 1.0:
                    px, py = int(cx + dx), int(cy + dy)
                    if 0 <= px < self.w and 0 <= py < self.h:
                        self.buf[py, px] = color
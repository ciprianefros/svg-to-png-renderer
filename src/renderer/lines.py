"""
Line and polyline rendering with stroke caps and joins.
"""

import math


class LineRenderer:
    """Handles line and polyline rendering with advanced stroke styles."""
    
    def __init__(self, buffer):
        self.buf = buffer
        self.h, self.w = buffer.shape[:2]
    
    def draw_line(self, x0, y0, x1, y1, color, width=1, cap='butt'):
        """Draw a line with specified thickness and cap style."""
        if width <= 1:
            self._thin_line(x0, y0, x1, y1, color)
        else:
            self._thick_line(x0, y0, x1, y1, color, width, cap)
    
    def draw_polyline(self, points, color, width=1, join='miter', cap='butt'):
        """Draw a polyline with proper joins."""
        if len(points) < 2:
            return
        
        # For single segment, just draw the line
        if len(points) == 2:
            self.draw_line(points[0][0], points[0][1], 
                          points[1][0], points[1][1], color, width, cap)
            return
        
        # Draw all line segments with butt caps
        for i in range(len(points) - 1):
            x0, y0 = points[i]
            x1, y1 = points[i + 1]
            self._thick_line_no_caps(x0, y0, x1, y1, color, width)
        
        # Draw joins at all interior vertices
        for i in range(1, len(points) - 1):
            self._draw_proper_join(
                points[i - 1], points[i], points[i + 1], 
                color, width, join
            )
        
        # Draw end caps
        if cap == 'round':
            self._draw_circle(points[0][0], points[0][1], width / 2, color)
            self._draw_circle(points[-1][0], points[-1][1], width / 2, color)
        elif cap == 'square':
            self._draw_square_cap(points[0], points[1], color, width, start=True)
            self._draw_square_cap(points[-2], points[-1], color, width, start=False)
    
    def _thin_line(self, x0, y0, x1, y1, color):
        """Bresenham's algorithm for single-pixel lines."""
        x0, y0, x1, y1 = int(x0), int(y0), int(x1), int(y1)
        dx, dy = abs(x1 - x0), abs(y1 - y0)
        sx, sy = (1 if x0 < x1 else -1), (1 if y0 < y1 else -1)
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
    
    def _thick_line(self, x0, y0, x1, y1, color, width, cap):
        """Draw thick line with caps."""
        self._thick_line_no_caps(x0, y0, x1, y1, color, width)
        
        hw = width / 2.0
        if cap == 'round':
            self._draw_circle(x0, y0, hw, color)
            self._draw_circle(x1, y1, hw, color)
        elif cap == 'square':
            self._draw_square_cap((x0, y0), (x1, y1), color, width, start=True)
            self._draw_square_cap((x0, y0), (x1, y1), color, width, start=False)
    
    def _thick_line_no_caps(self, x0, y0, x1, y1, color, width):
        """Draw thick line body without caps."""
        x0, y0, x1, y1 = float(x0), float(y0), float(x1), float(y1)
        
        dx = x1 - x0
        dy = y1 - y0
        length = math.sqrt(dx*dx + dy*dy)
        
        if length == 0:
            self._draw_circle(int(x0), int(y0), int(width/2), color)
            return
        
        # Unit perpendicular vector
        px = -dy / length
        py = dx / length
        hw = width / 2.0
        
        # Rectangle corners (clockwise order)
        corners = [
            (x0 + px * hw, y0 + py * hw),
            (x1 + px * hw, y1 + py * hw),
            (x1 - px * hw, y1 - py * hw),
            (x0 - px * hw, y0 - py * hw),
        ]
        
        self._fill_polygon(corners, color)
    
    def _draw_proper_join(self, p0, p1, p2, color, width, join_style):
        """
        Draw a proper line join at vertex p1.
        p0 -> p1 is the incoming line
        p1 -> p2 is the outgoing line
        """
        x0, y0 = float(p0[0]), float(p0[1])
        x1, y1 = float(p1[0]), float(p1[1])
        x2, y2 = float(p2[0]), float(p2[1])
        
        hw = width / 2.0
        
        # Direction vectors
        d1x, d1y = x1 - x0, y1 - y0
        d2x, d2y = x2 - x1, y2 - y1
        
        len1 = math.sqrt(d1x*d1x + d1y*d1y)
        len2 = math.sqrt(d2x*d2x + d2y*d2y)
        
        if len1 == 0 or len2 == 0:
            return
        
        # Normalize direction vectors
        d1x, d1y = d1x/len1, d1y/len1
        d2x, d2y = d2x/len2, d2y/len2
        
        # Perpendicular vectors (pointing "left" of line direction)
        p1x, p1y = -d1y, d1x
        p2x, p2y = -d2y, d2x
        
        # Calculate the 4 corner points at the join
        # Outer corners of incoming line at p1
        outer1 = (x1 + p1x * hw, y1 + p1y * hw)
        inner1 = (x1 - p1x * hw, y1 - p1y * hw)
        
        # Outer corners of outgoing line at p1
        outer2 = (x1 + p2x * hw, y1 + p2y * hw)
        inner2 = (x1 - p2x * hw, y1 - p2y * hw)
        
        # Calculate cross product to determine turn direction
        cross = d1x * d2y - d1y * d2x
        
        if join_style == 'round':
            # Round join: fill circle at joint
            self._draw_circle(x1, y1, hw + 0.5, color)
        
        elif join_style == 'bevel':
            # Bevel join: fill triangle between outer edges
            if cross > 0:  # Left turn - fill on right side
                triangle = [inner1, (x1, y1), inner2]
            else:  # Right turn - fill on left side
                triangle = [outer1, (x1, y1), outer2]
            self._fill_polygon(triangle, color)
            # Also fill a small circle to ensure coverage
            self._draw_circle(x1, y1, hw * 0.8, color)
        
        elif join_style == 'miter':
            # Miter join: extend lines until they meet
            # Calculate miter point
            miter = self._calc_miter_point(p0, p1, p2, hw)
            if miter:
                if cross > 0:
                    quad = [inner1, miter, inner2, (x1, y1)]
                else:
                    quad = [outer1, miter, outer2, (x1, y1)]
                self._fill_polygon(quad, color)
            # Fallback circle
            self._draw_circle(x1, y1, hw * 0.8, color)
        
        else:
            # Default: circle
            self._draw_circle(x1, y1, hw, color)
    
    def _calc_miter_point(self, p0, p1, p2, hw):
        """Calculate the miter point for a miter join."""
        x0, y0 = float(p0[0]), float(p0[1])
        x1, y1 = float(p1[0]), float(p1[1])
        x2, y2 = float(p2[0]), float(p2[1])
        
        # Direction vectors
        d1x, d1y = x1 - x0, y1 - y0
        d2x, d2y = x2 - x1, y2 - y1
        
        len1 = math.sqrt(d1x*d1x + d1y*d1y)
        len2 = math.sqrt(d2x*d2x + d2y*d2y)
        
        if len1 == 0 or len2 == 0:
            return None
        
        # Normalize
        d1x, d1y = d1x/len1, d1y/len1
        d2x, d2y = d2x/len2, d2y/len2
        
        # Calculate half-angle vector (bisector direction)
        hx = d1x + d2x
        hy = d1y + d2y
        hlen = math.sqrt(hx*hx + hy*hy)
        
        if hlen < 0.001:  # Lines are nearly parallel
            return None
        
        hx, hy = hx/hlen, hy/hlen
        
        # Perpendicular to first line
        p1x, p1y = -d1y, d1x
        
        # Dot product to find miter length factor
        dot = p1x * hx + p1y * hy
        if abs(dot) < 0.001:
            return None
        
        miter_length = hw / dot
        
        # Limit miter length to avoid huge spikes
        if abs(miter_length) > hw * 4:
            return None
        
        return (x1 + hx * miter_length, y1 + hy * miter_length)
    
    def _draw_square_cap(self, p0, p1, color, width, start):
        """Draw a square cap at line endpoint."""
        x0, y0 = float(p0[0]), float(p0[1])
        x1, y1 = float(p1[0]), float(p1[1])
        
        dx, dy = x1 - x0, y1 - y0
        length = math.sqrt(dx*dx + dy*dy)
        
        if length == 0:
            return
        
        # Unit vectors
        ux, uy = dx/length, dy/length
        px, py = -uy, ux
        
        hw = width / 2.0
        
        if start:
            # Cap at start point
            corners = [
                (x0 + px * hw, y0 + py * hw),
                (x0 - px * hw, y0 - py * hw),
                (x0 - px * hw - ux * hw, y0 - py * hw - uy * hw),
                (x0 + px * hw - ux * hw, y0 + py * hw - uy * hw),
            ]
        else:
            # Cap at end point
            corners = [
                (x1 + px * hw, y1 + py * hw),
                (x1 - px * hw, y1 - py * hw),
                (x1 - px * hw + ux * hw, y1 - py * hw + uy * hw),
                (x1 + px * hw + ux * hw, y1 + py * hw + uy * hw),
            ]
        
        self._fill_polygon(corners, color)
    
    def _fill_polygon(self, vertices, color):
        """Fill any polygon using scanline algorithm."""
        if len(vertices) < 3:
            return
        
        # Get bounding box
        xs = [v[0] for v in vertices]
        ys = [v[1] for v in vertices]
        min_y = max(0, int(min(ys)))
        max_y = min(self.h - 1, int(max(ys)) + 1)
        
        n = len(vertices)
        
        # Scanline fill
        for y in range(min_y, max_y + 1):
            intersections = []
            
            for i in range(n):
                x1, y1 = vertices[i]
                x2, y2 = vertices[(i + 1) % n]
                
                # Skip horizontal edges
                if y1 == y2 or abs(y1 - y2) < 1e-10:
                    continue
                
                # Check if scanline intersects this edge
                if min(y1, y2) <= y < max(y1, y2):
                    # Calculate x intersection
                    x = x1 + (y - y1) * (x2 - x1) / (y2 - y1)
                    intersections.append(x)
            
            # Sort intersections and fill between pairs
            intersections.sort()
            
            for i in range(0, len(intersections) - 1, 2):
                x_start = max(0, int(intersections[i]))
                x_end = min(self.w, int(intersections[i + 1]) + 1)
                if x_end > x_start:
                    self.buf[y, x_start:x_end] = color
    
    def _draw_circle(self, cx, cy, r, color):
        """Draw a filled circle."""
        cx, cy = int(cx), int(cy)
        r = int(r) + 1
        r_sq = r * r
        
        for y in range(max(0, cy - r), min(self.h, cy + r + 1)):
            for x in range(max(0, cx - r), min(self.w, cx + r + 1)):
                if (x - cx) * (x - cx) + (y - cy) * (y - cy) <= r_sq:
                    self.buf[y, x] = color
    

    def draw_dashed_line(self, x0, y0, x1, y1, color, width, dasharray, dashoffset=0, cap='butt'):
        """
        Draw a dashed line with specified dash pattern.
        """

        if not dasharray or len(dasharray) == 0:
            self.draw_line(x0, y0, x1, y1, color, width, cap)
            return
        
        # Ensure even number of values
        if len(dasharray) % 2 == 1:
            dasharray = dasharray * 2
        
        x0, y0, x1, y1 = float(x0), float(y0), float(x1), float(y1)
        
        # Line direction and length
        dx = x1 - x0
        dy = y1 - y0
        length = math.sqrt(dx*dx + dy*dy)
        
        if length == 0:
            return
        
        # Unit direction vector
        ux, uy = dx / length, dy / length
        
        # Apply dash offset
        offset = dashoffset % sum(dasharray)
        
        # Walk along line drawing dashes
        pos = -offset
        dash_idx = 0
        pattern_len = len(dasharray)
        
        while pos < length:
            dash_len = dasharray[dash_idx % pattern_len]
            is_dash = (dash_idx % 2) == 0 
            
            if is_dash:
                # Calculate start and end of this dash segment
                start_pos = max(0, pos)
                end_pos = min(length, pos + dash_len)
                
                if end_pos > start_pos:
                    # Calculate actual coordinates
                    sx = x0 + ux * start_pos
                    sy = y0 + uy * start_pos
                    ex = x0 + ux * end_pos
                    ey = y0 + uy * end_pos
                    
                    # Draw this dash segment
                    self.draw_line(sx, sy, ex, ey, color, width, cap)
            
            pos += dash_len
            dash_idx += 1


    def draw_dashed_polyline(self, points, color, width, dasharray, dashoffset=0, join='miter', cap='butt'):
        """
        Draw a dashed polyline with continuous dash pattern across segments.
        """
        if not dasharray or len(dasharray) == 0:
            self.draw_polyline(points, color, width, join, cap)
            return
        
        if len(points) < 2:
            return
        
        # Ensure even number of dash values
        if len(dasharray) % 2 == 1:
            dasharray = dasharray * 2
        
        pattern_total = sum(dasharray)
        current_offset = dashoffset % pattern_total
        
        # Draw each segment with continuous dash pattern
        for i in range(len(points) - 1):
            x0, y0 = points[i]
            x1, y1 = points[i + 1]
            
            # Draw this segment
            segment_cap = cap if (i == 0 or i == len(points) - 2) else 'butt'
            self.draw_dashed_line(x0, y0, x1, y1, color, width, dasharray, current_offset, segment_cap)
            
            # Calculate segment length to advance the offset
            dx, dy = x1 - x0, y1 - y0
            seg_len = math.sqrt(dx*dx + dy*dy)
            current_offset = (current_offset + seg_len) % pattern_total
        
        # Draw joins (still solid)
        for i in range(1, len(points) - 1):
            self._draw_proper_join(points[i-1], points[i], points[i+1], color, width, join)
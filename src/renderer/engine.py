"""
Main rendering engine - orchestrates shape and line rendering.
"""

import numpy as np
from .shapes import ShapeRenderer
from .lines import LineRenderer
from .transformer import apply_transform, parse_transform, transform_rect, is_identity
from .colors import parse_color
from .paths import path_to_points, is_closed_path


class RenderEngine:
    """Main SVG rendering engine."""
    
    def __init__(self, width, height, bg='white'):
        self.w = int(width)
        self.h = int(height)
        self.buf = np.full((self.h, self.w, 4), parse_color(bg), dtype=np.uint8)
        
        # Initialize renderers
        self.shapes = ShapeRenderer(self.buf)
        self.lines = LineRenderer(self.buf)

        # Clipping support
        self.clip_paths = {}  # Store defined clip paths
        self.current_clip = None  # Active clipping region
    
    def render(self, svg_root):
        """Render SVG element tree."""
        self._collect_defs(svg_root)

        self._render_element(svg_root)
        return self
    
    def _collect_defs(self, elem):
        """Collect definitions like clipPath for later use."""
        if elem.tag == 'defs':
            for child in elem.children:
                if child.tag == 'clipPath':
                    clip_id = getattr(child, 'id', None)
                    if clip_id:
                        self.clip_paths[clip_id] = child
        
        for child in getattr(elem, 'children', []):
            self._collect_defs(child)
    
    def _render_element(self, elem, parent_transform=None):
        """Render element and children."""
        # Skip defs - they're not rendered directly
        if elem.tag in ('defs', 'clipPath', 'symbol'):
            return

        transform = parent_transform if parent_transform is not None else np.eye(3)
        
        if hasattr(elem, 'transform') and elem.transform:
            if isinstance(elem.transform, str):
                elem_transform = parse_transform(elem.transform)
            else:
                elem_transform = elem.transform
            transform = transform @ elem_transform
        
        # Get colors with opacity
        fill = self._get_color(elem.fill, elem.opacity * getattr(elem, 'fill_opacity', 1))
        stroke = self._get_color(elem.stroke, elem.opacity * getattr(elem, 'stroke_opacity', 1))
        
        clip_path_ref = getattr(elem, 'clip_path', None) or getattr(elem, 'clip-path', None)

        # Dispatch to appropriate renderer
        tag = elem.tag
        if tag == 'g':
            # Group element - just pass transform to children
            pass  
            
        elif tag == 'rect':
            self._render_rect(elem, transform, fill, stroke)
            
        elif tag == 'circle':
            cx, cy = apply_transform(elem.cx, elem.cy, transform)
            # Scale radius by average of x and y scale factors
            scale_x = np.sqrt(transform[0, 0]**2 + transform[1, 0]**2)
            scale_y = np.sqrt(transform[0, 1]**2 + transform[1, 1]**2)
            r = elem.r * (scale_x + scale_y) / 2
            self.shapes.draw_circle(cx, cy, r, fill, stroke, elem.stroke_width)
            
        elif tag == 'ellipse':
            cx, cy = apply_transform(elem.cx, elem.cy, transform)
            # Scale radii
            scale_x = np.sqrt(transform[0, 0]**2 + transform[1, 0]**2)
            scale_y = np.sqrt(transform[0, 1]**2 + transform[1, 1]**2)
            rx = elem.rx * scale_x
            ry = elem.ry * scale_y
            self.shapes.draw_ellipse(cx, cy, rx, ry, fill, stroke, elem.stroke_width)
            
        elif tag == 'line':
            if stroke:
                x1, y1 = apply_transform(elem.x1, elem.y1, transform)
                x2, y2 = apply_transform(elem.x2, elem.y2, transform)
                s = self._get_stroke_attrs(elem)
                
                if s['dasharray']:
                    self.lines.draw_dashed_line(x1, y1, x2, y2, stroke, elem.stroke_width,
                                               s['dasharray'], s['dashoffset'], s['cap'])
                else:
                    self.lines.draw_line(x1, y1, x2, y2, stroke, elem.stroke_width, s['cap'])

        elif tag == 'polyline':
            if stroke or fill:
                points = [apply_transform(x, y, transform) for x, y in elem.points]
                s = self._get_stroke_attrs(elem)
                
                if fill:
                    self.lines._fill_polygon(points, fill)
                
                if stroke:
                    if s['dasharray']:
                        self.lines.draw_dashed_polyline(points, stroke, elem.stroke_width,
                                                    s['dasharray'], s['dashoffset'], s['join'], s['cap'])
                    else:
                        self.lines.draw_polyline(points, stroke, elem.stroke_width, s['join'], s['cap'])
                    
        elif tag == 'polygon':
            if stroke or fill:
                points = [apply_transform(x, y, transform) for x, y in elem.points]
                points.append(points[0])  # Close the polygon
                join = getattr(elem, 'stroke_linejoin', 'miter')
                if fill:
                    self.lines._fill_polygon(points, fill)
                if stroke:
                    self.lines.draw_polyline(points, stroke, elem.stroke_width, join, 'butt')
        
        elif tag == 'path':
            # Phase 5: Path rendering with curves and arcs
            self._render_path(elem, transform, fill, stroke)
        
        # Render all children elements (for groups and svg root)
        for child in elem.children:
            self._render_element(child, transform)
    
    def _render_rect(self, elem, transform, fill, stroke):
        """Render rectangle with proper transform handling."""
        x, y = elem.x, elem.y
        w, h = elem.width, elem.height
        rx = getattr(elem, 'rx', 0) or 0
        ry = getattr(elem, 'ry', 0) or 0
        
        # Check if we have a non-trivial transform
        if is_identity(transform):
            # Simple case - no transform
            self.shapes.draw_rect(x, y, w, h, fill, stroke, elem.stroke_width, rx, ry)
        else:
            # Transform the rectangle
            result = transform_rect(x, y, w, h, transform)
            
            if isinstance(result, tuple):
                # Axis-aligned transform (translate/scale only)
                new_x, new_y, new_w, new_h = result
                # Scale rounded corners
                scale_x = np.sqrt(transform[0, 0]**2 + transform[1, 0]**2)
                scale_y = np.sqrt(transform[0, 1]**2 + transform[1, 1]**2)
                new_rx = rx * scale_x
                new_ry = ry * scale_y
                self.shapes.draw_rect(new_x, new_y, new_w, new_h, 
                                     fill, stroke, elem.stroke_width, new_rx, new_ry)
            else:
                # Rotated/skewed - render as polygon
                corners = result
                corners.append(corners[0])  # Close
                if fill:
                    self.lines._fill_polygon(corners, fill)
                if stroke:
                    join = getattr(elem, 'stroke_linejoin', 'miter')
                    self.lines.draw_polyline(corners, stroke, elem.stroke_width, join, 'butt')

    def _render_path(self, elem, transform, fill, stroke):
        """
        Render SVG path element.
        
        Converts path commands to points, applies transforms,
        then fills and/or strokes each subpath.
        """
        # Get parsed path commands
        commands = getattr(elem, 'path_commands', None)
        if not commands:
            return
        
        # Convert to point lists (one list per subpath)
        subpaths = path_to_points(commands)
        if not subpaths:
            return
        
        # Get stroke attributes
        s = self._get_stroke_attrs(elem)
        stroke_width = getattr(elem, 'stroke_width', 1) or 1
        
        # Render each subpath
        for points in subpaths:
            if len(points) < 2:
                continue
            
            # Apply transform to all points
            transformed = [apply_transform(x, y, transform) for x, y in points]
            
            # Fill if path is closed and has fill color
            if fill and is_closed_path(transformed):
                self.lines._fill_polygon(transformed, fill)
            
            # Stroke if has stroke color
            if stroke:
                if s['dasharray']:
                    self.lines.draw_dashed_polyline(
                        transformed, stroke, stroke_width,
                        s['dasharray'], s['dashoffset'], s['join'], s['cap']
                    )
                else:
                    self.lines.draw_polyline(
                        transformed, stroke, stroke_width, s['join'], s['cap']
                    )
    
    def _get_color(self, color_str, opacity=1.0):
        """Parse color and apply opacity."""
        if not color_str or color_str == 'none':
            return None
        c = parse_color(color_str)
        if c and opacity < 1:
            c = c[:3] + (int(c[3] * opacity),)
        return c
    
    def _parse_dasharray(self, dasharray_str):
        """Parse stroke-dasharray string to list of numbers."""
        if not dasharray_str or dasharray_str == 'none':
            return None
        
        # Parse comma or space separated numbers
        import re
        nums = re.findall(r'[\d.]+', dasharray_str)
        if nums:
            return [float(n) for n in nums]
        return None
    
    def to_array(self):
        """Get pixel array."""
        return self.buf

    def _get_stroke_attrs(self, elem):
        """Extract all stroke-related attributes."""
        return {
            'cap': getattr(elem, 'stroke_linecap', 'butt'),
            'join': getattr(elem, 'stroke_linejoin', 'miter'),
            'dasharray': self._parse_dasharray(getattr(elem, 'stroke_dasharray', None)),
            'dashoffset': getattr(elem, 'stroke_dashoffset', 0),
        }
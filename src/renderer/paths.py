"""
Path Renderer - Converts parsed path commands to renderable geometry.

Takes PathCommand list from parser and produces:
- List of subpaths (for stroke)
- List of closed polygons (for fill)
"""

from typing import List, Tuple, Optional
from .curves import quadratic_bezier, cubic_bezier, elliptical_arc, adaptive_segments

Point = Tuple[float, float]


class PathToPoints:
    """
    Converts SVG path commands to lists of points for rendering.
    
    Handles:
    - M (moveto): Start new subpath
    - L (lineto): Add line segment
    - C (cubic bezier): Approximate with line segments
    - Q (quadratic bezier): Approximate with line segments
    - A (arc): Approximate with line segments
    - Z (close): Close current subpath
    """
    
    def __init__(self, commands: list):
        """
        Initialize with parsed path commands.
        
        Args:
            commands: List of PathCommand from path_parser
        """
        self.commands = commands
        self.subpaths: List[List[Point]] = []  # List of point lists
        self.current_path: List[Point] = []
        self.start_point: Optional[Point] = None
        self.current_point: Point = (0, 0)
    
    def convert(self) -> List[List[Point]]:
        """
        Convert all commands to subpaths.
        
        Returns:
            List of subpaths, each subpath is a list of (x, y) points
        """
        self.subpaths = []
        self.current_path = []
        self.start_point = None
        self.current_point = (0, 0)
        
        for cmd in self.commands:
            self._process_command(cmd)
        
        if self.current_path:
            self.subpaths.append(self.current_path)
        
        return self.subpaths
    
    def _process_command(self, cmd):
        """Process a single path command."""
        c = cmd.cmd
        args = cmd.args
        
        if c == 'M':
            # MoveTo: start new subpath
            if self.current_path:
                self.subpaths.append(self.current_path)
            self.current_path = [(args[0], args[1])]
            self.current_point = (args[0], args[1])
            self.start_point = self.current_point
            
        elif c == 'L':
            # LineTo: add point
            self.current_path.append((args[0], args[1]))
            self.current_point = (args[0], args[1])
            
        elif c == 'C':
            # Cubic Bézier: C x1 y1 x2 y2 x y
            p0 = self.current_point
            p1 = (args[0], args[1])
            p2 = (args[2], args[3])
            p3 = (args[4], args[5])
            
            # Adaptive segment count based on curve size
            segments = adaptive_segments(p0, p1, p2, p3)
            
            # Get curve points (skip first, it's current point)
            curve_points = cubic_bezier(p0, p1, p2, p3, segments)
            self.current_path.extend(curve_points[1:])
            self.current_point = p3
            
        elif c == 'Q':
            # Quadratic Bézier: Q x1 y1 x y
            p0 = self.current_point
            p1 = (args[0], args[1])
            p2 = (args[2], args[3])
            
            # Adaptive segment count
            segments = adaptive_segments(p0, p1, p2)
            
            # Get curve points (skip first)
            curve_points = quadratic_bezier(p0, p1, p2, segments)
            self.current_path.extend(curve_points[1:])
            self.current_point = p2
            
        elif c == 'A':
            # Elliptical Arc: A rx ry rotation large-arc sweep x y
            rx, ry, rotation, large_arc, sweep, x, y = args
            
            # Get arc points (skip first)
            arc_points = elliptical_arc(
                self.current_point[0], self.current_point[1],
                rx, ry, rotation, int(large_arc), int(sweep),
                x, y
            )
            self.current_path.extend(arc_points[1:])
            self.current_point = (x, y)
            
        elif c == 'Z':
            # ClosePath: connect back to start
            if self.start_point and self.current_point != self.start_point:
                self.current_path.append(self.start_point)
            self.current_point = self.start_point if self.start_point else (0, 0)


def path_to_points(commands: list) -> List[List[Point]]:
    """Convenience function to convert path commands to points."""
    return PathToPoints(commands).convert()


def is_closed_path(points: List[Point], tolerance: float = 0.5) -> bool:
    """Check if a path is closed (first point ≈ last point)."""
    if len(points) < 2:
        return False
    dx = abs(points[0][0] - points[-1][0])
    dy = abs(points[0][1] - points[-1][1])
    return dx < tolerance and dy < tolerance
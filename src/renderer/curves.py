"""
Curve Approximation - Converts Bézier curves and arcs to line segments.

Mathematical formulas:
- Quadratic Bézier: B(t) = (1-t)²P₀ + 2(1-t)tP₁ + t²P₂
- Cubic Bézier: B(t) = (1-t)³P₀ + 3(1-t)²tP₁ + 3(1-t)t²P₂ + t³P₃
- Elliptical Arc: Endpoint to center parameterization, then sample ellipse
"""

import math
from typing import List, Tuple

Point = Tuple[float, float]


def quadratic_bezier(p0: Point, p1: Point, p2: Point, segments: int = 16) -> List[Point]:
    """
    Approximate quadratic Bézier curve with line segments.
    
    B(t) = (1-t)²P₀ + 2(1-t)tP₁ + t²P₂
    
    Args:
        p0: Start point (x0, y0)
        p1: Control point (x1, y1)
        p2: End point (x2, y2)
        segments: Number of line segments (more = smoother)
        
    Returns:
        List of points along the curve (includes start, excludes nothing)
    """
    points = []
    for i in range(segments + 1):
        t = i / segments
        t2 = t * t
        mt = 1 - t
        mt2 = mt * mt
        
        # B(t) = (1-t)²P₀ + 2(1-t)tP₁ + t²P₂
        x = mt2 * p0[0] + 2 * mt * t * p1[0] + t2 * p2[0]
        y = mt2 * p0[1] + 2 * mt * t * p1[1] + t2 * p2[1]
        points.append((x, y))
    
    return points


def cubic_bezier(p0: Point, p1: Point, p2: Point, p3: Point, segments: int = 16) -> List[Point]:
    """
    Approximate cubic Bézier curve with line segments.
    
    B(t) = (1-t)³P₀ + 3(1-t)²tP₁ + 3(1-t)t²P₂ + t³P₃
    
    Args:
        p0: Start point
        p1: First control point
        p2: Second control point
        p3: End point
        segments: Number of line segments
        
    Returns:
        List of points along the curve
    """
    points = []
    for i in range(segments + 1):
        t = i / segments
        t2 = t * t
        t3 = t2 * t
        mt = 1 - t
        mt2 = mt * mt
        mt3 = mt2 * mt
        
        # B(t) = (1-t)³P₀ + 3(1-t)²tP₁ + 3(1-t)t²P₂ + t³P₃
        x = mt3 * p0[0] + 3 * mt2 * t * p1[0] + 3 * mt * t2 * p2[0] + t3 * p3[0]
        y = mt3 * p0[1] + 3 * mt2 * t * p1[1] + 3 * mt * t2 * p2[1] + t3 * p3[1]
        points.append((x, y))
    
    return points


def elliptical_arc(x0: float, y0: float, rx: float, ry: float, 
                   rotation: float, large_arc: int, sweep: int,
                   x1: float, y1: float, segments: int = 32) -> List[Point]:
    """
    Approximate SVG elliptical arc with line segments.
    
    SVG arc uses endpoint parameterization. We convert to center parameterization:
    1. Find the center of the ellipse
    2. Calculate start and end angles
    3. Sample points along the arc
    
    Args:
        x0, y0: Start point
        rx, ry: Ellipse radii
        rotation: X-axis rotation in degrees
        large_arc: 1 for large arc, 0 for small arc
        sweep: 1 for clockwise, 0 for counter-clockwise
        x1, y1: End point
        segments: Number of line segments
        
    Returns:
        List of points along the arc (from start to end)
    """
    # Handle degenerate cases
    if rx == 0 or ry == 0:
        return [(x0, y0), (x1, y1)]
    
    # Handle coincident points
    if x0 == x1 and y0 == y1:
        return [(x0, y0)]
    
    # Ensure radii are positive
    rx = abs(rx)
    ry = abs(ry)
    
    # Convert rotation to radians
    phi = math.radians(rotation)
    cos_phi = math.cos(phi)
    sin_phi = math.sin(phi)
    
    # Compute (x1', y1') - transformed to ellipse coordinate system
    dx = (x0 - x1) / 2
    dy = (y0 - y1) / 2
    x1p = cos_phi * dx + sin_phi * dy
    y1p = -sin_phi * dx + cos_phi * dy
    
    # Compute (cx', cy') - center in ellipse coordinates
    lambda_sq = (x1p * x1p) / (rx * rx) + (y1p * y1p) / (ry * ry)
    if lambda_sq > 1:
        lambda_val = math.sqrt(lambda_sq)
        rx *= lambda_val
        ry *= lambda_val
    
    # Compute center
    sq = max(0, (rx*rx * ry*ry - rx*rx * y1p*y1p - ry*ry * x1p*x1p) / 
                (rx*rx * y1p*y1p + ry*ry * x1p*x1p))
    sq = math.sqrt(sq)
    
    if large_arc == sweep:
        sq = -sq
    
    cxp = sq * rx * y1p / ry
    cyp = -sq * ry * x1p / rx
    
    # Compute (cx, cy) from (cx', cy')
    cx = cos_phi * cxp - sin_phi * cyp + (x0 + x1) / 2
    cy = sin_phi * cxp + cos_phi * cyp + (y0 + y1) / 2
    
    # Compute start angle and sweep angle
    def angle(ux, uy, vx, vy):
        """Angle between two vectors."""
        n = math.sqrt(ux*ux + uy*uy) * math.sqrt(vx*vx + vy*vy)
        if n == 0:
            return 0
        c = (ux*vx + uy*vy) / n
        c = max(-1, min(1, c))  # Clamp to [-1, 1]
        a = math.acos(c)
        if ux*vy - uy*vx < 0:
            a = -a
        return a
    
    # Start angle
    theta1 = angle(1, 0, (x1p - cxp) / rx, (y1p - cyp) / ry)
    
    # Sweep angle
    dtheta = angle((x1p - cxp) / rx, (y1p - cyp) / ry,
                   (-x1p - cxp) / rx, (-y1p - cyp) / ry)
    
    # Adjust sweep based on flags
    if sweep == 0 and dtheta > 0:
        dtheta -= 2 * math.pi
    elif sweep == 1 and dtheta < 0:
        dtheta += 2 * math.pi
    
    # Generate points along the arc
    points = []
    for i in range(segments + 1):
        t = i / segments
        theta = theta1 + t * dtheta
        
        # Point on unit circle
        cos_t = math.cos(theta)
        sin_t = math.sin(theta)
        
        # Scale by radii
        px = rx * cos_t
        py = ry * sin_t
        
        # Rotate and translate
        x = cos_phi * px - sin_phi * py + cx
        y = sin_phi * px + cos_phi * py + cy
        
        points.append((x, y))
    
    return points


def adaptive_segments(p0: Point, p1: Point, p2: Point, p3: Point = None) -> int:
    """
    Calculate number of segments based on curve complexity.
    
    Uses the control polygon length as a heuristic.
    More complex curves get more segments for smoother rendering.
    """
    if p3 is None:
        # Quadratic: measure control polygon P0-P1-P2
        d1 = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
        d2 = math.hypot(p2[0] - p1[0], p2[1] - p1[1])
        length = d1 + d2
    else:
        # Cubic: measure control polygon P0-P1-P2-P3
        d1 = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
        d2 = math.hypot(p2[0] - p1[0], p2[1] - p1[1])
        d3 = math.hypot(p3[0] - p2[0], p3[1] - p2[1])
        length = d1 + d2 + d3
    
    # Roughly 1 segment per 4 pixels
    segments = max(8, min(64, int(length / 4)))
    return segments
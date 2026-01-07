"""Transform matrix operations for SVG coordinate transformations."""

import numpy as np
import re

def parse_transform(transform_str):
    """
    Parse SVG transform string to 3x3 matrix.
    
    SVG transforms are applied right-to-left (last in string = first applied).
    We accumulate by multiplying matrices left-to-right as we parse.
    
    Args:
        transform_str: SVG transform attribute string
        
    Returns:
        3x3 numpy transformation matrix
    """
    if not transform_str:
        return np.eye(3)
    
    matrix = np.eye(3)
    
    # Find all transform functions: name(args)
    pattern = r'(\w+)\s*\(([^)]+)\)'
    matches = re.findall(pattern, transform_str)
    
    for func, args in matches:
        # Parse numbers (handle space and comma separators)
        nums = [float(x.strip()) for x in re.split(r'[\s,]+', args.strip()) if x.strip()]
        
        m = _get_transform_matrix(func, nums)
        if m is not None:
            matrix = matrix @ m
    
    return matrix

def _get_transform_matrix(func, nums):
    """
    Get transformation matrix for a single transform function.
    
    Args:
        func: Transform function name (translate, rotate, etc.)
        nums: List of numeric parameters
        
    Returns:
        3x3 numpy matrix or None if unknown function
    """
    if func == 'translate':
        tx = nums[0] if len(nums) > 0 else 0
        ty = nums[1] if len(nums) > 1 else 0
        return np.array([
            [1, 0, tx],
            [0, 1, ty],
            [0, 0, 1]
        ], dtype=float)
    
    elif func == 'rotate':
        angle = np.radians(nums[0])
        cos_a, sin_a = np.cos(angle), np.sin(angle)
        
        if len(nums) >= 3:
            # Rotate around point (cx, cy)
            cx, cy = nums[1], nums[2]
            return np.array([
                [cos_a, -sin_a, cx - cx*cos_a + cy*sin_a],
                [sin_a, cos_a, cy - cx*sin_a - cy*cos_a],
                [0, 0, 1]
            ], dtype=float)
        else:
            # Rotate around origin
            return np.array([
                [cos_a, -sin_a, 0],
                [sin_a, cos_a, 0],
                [0, 0, 1]
            ], dtype=float)
    
    elif func == 'scale':
        sx = nums[0] if len(nums) > 0 else 1
        sy = nums[1] if len(nums) > 1 else sx
        return np.array([
            [sx, 0, 0],
            [0, sy, 0],
            [0, 0, 1]
        ], dtype=float)
    
    elif func == 'skewX':
        angle = np.radians(nums[0]) if nums else 0
        return np.array([
            [1, np.tan(angle), 0],
            [0, 1, 0],
            [0, 0, 1]
        ], dtype=float)
    
    elif func == 'skewY':
        angle = np.radians(nums[0]) if nums else 0
        return np.array([
            [1, 0, 0],
            [np.tan(angle), 1, 0],
            [0, 0, 1]
        ], dtype=float)
    
    elif func == 'matrix':
        # matrix(a, b, c, d, e, f) -> | a c e |
        #                             | b d f |
        #                             | 0 0 1 |
        if len(nums) >= 6:
            return np.array([
                [nums[0], nums[2], nums[4]],
                [nums[1], nums[3], nums[5]],
                [0, 0, 1]
            ], dtype=float)
    
    return None


def apply_transform(x, y, matrix):
    """
    Apply transformation matrix to a point.
    
    Args:
        x, y: Point coordinates
        matrix: 3x3 transformation matrix
        
    Returns:
        Tuple (x', y') of transformed coordinates
    """
    point = np.array([x, y, 1])
    transformed = matrix @ point
    return float(transformed[0]), float(transformed[1])


def transform_rect(x, y, w, h, matrix):
    """
    Transform rectangle corners and return bounding box or polygon.
    
    For axis-aligned transforms, returns (x, y, w, h).
    For rotated/skewed, returns list of corner points.
    
    Args:
        x, y: Top-left corner
        w, h: Width and height
        matrix: Transform matrix
        
    Returns:
        Either (x, y, w, h) tuple or list of 4 corner points
    """
    # Transform all four corners
    corners = [
        apply_transform(x, y, matrix),
        apply_transform(x + w, y, matrix),
        apply_transform(x + w, y + h, matrix),
        apply_transform(x, y + h, matrix),
    ]
    
    # Check if transform is axis-aligned (only translate/scale)
    # by checking if matrix has no rotation/skew components
    is_axis_aligned = (
        abs(matrix[0, 1]) < 1e-10 and 
        abs(matrix[1, 0]) < 1e-10
    )
    
    if is_axis_aligned:
        xs = [c[0] for c in corners]
        ys = [c[1] for c in corners]
        new_x, new_y = min(xs), min(ys)
        new_w, new_h = max(xs) - new_x, max(ys) - new_y
        return (new_x, new_y, new_w, new_h)
    else:
        # Return corners for polygon rendering
        return corners


def is_identity(matrix, tolerance=1e-10):
    """Check if matrix is identity (no transform)."""
    return np.allclose(matrix, np.eye(3), atol=tolerance)
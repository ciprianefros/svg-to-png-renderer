import numpy as np
import re

def parse_transform(transform_str):
    """
    Parse SVG transform string to 3x3 matrix.
    Returns identity matrix if no transform.
    """
    if not transform_str:
        return np.eye(3)
    
    # Start with identity matrix
    matrix = np.eye(3)
    
    # Find all transform functions
    pattern = r'(\w+)\s*\(([^)]+)\)'
    matches = re.findall(pattern, transform_str)
    
    for func, args in matches:
        nums = [float(x.strip()) for x in args.split(',') if x.strip()]
        
        if func == 'translate':
            tx = nums[0] if len(nums) > 0 else 0
            ty = nums[1] if len(nums) > 1 else 0
            m = np.array([
                [1, 0, tx],
                [0, 1, ty],
                [0, 0, 1]
            ])
        
        elif func == 'rotate':
            angle = np.radians(nums[0])
            cx = nums[1] if len(nums) > 1 else 0
            cy = nums[2] if len(nums) > 2 else 0
            cos_a, sin_a = np.cos(angle), np.sin(angle)
            
            # Rotate around (cx, cy)
            m = np.array([
                [cos_a, -sin_a, cx - cx*cos_a + cy*sin_a],
                [sin_a, cos_a, cy - cx*sin_a - cy*cos_a],
                [0, 0, 1]
            ])
        
        elif func == 'scale':
            sx = nums[0] if len(nums) > 0 else 1
            sy = nums[1] if len(nums) > 1 else sx
            m = np.array([
                [sx, 0, 0],
                [0, sy, 0],
                [0, 0, 1]
            ])
        
        elif func == 'matrix':
            # matrix(a, b, c, d, e, f)
            m = np.array([
                [nums[0], nums[2], nums[4]],
                [nums[1], nums[3], nums[5]],
                [0, 0, 1]
            ])
        
        else:
            continue
        
        # Multiply matrices (transforms apply right-to-left)
        matrix = matrix @ m
    
    return matrix


def apply_transform(x, y, matrix):
    """Apply transformation matrix to point."""
    point = np.array([x, y, 1])
    transformed = matrix @ point
    return transformed[0], transformed[1]
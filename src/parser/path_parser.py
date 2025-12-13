"""
SVG Path Parser - Converts path 'd' attribute to structured commands.

SVG Path Command Reference:
  M/m (x y)+           - MoveTo: Start new subpath
  L/l (x y)+           - LineTo: Draw line
  H/h x+               - Horizontal line
  V/v y+               - Vertical line
  C/c (x1 y1 x2 y2 x y)+  - Cubic Bézier curve
  S/s (x2 y2 x y)+     - Smooth cubic (reflects previous control point)
  Q/q (x1 y1 x y)+     - Quadratic Bézier curve
  T/t (x y)+           - Smooth quadratic (reflects previous control point)
  A/a (rx ry rot large sweep x y)+  - Elliptical arc
  Z/z                  - Close path

Uppercase = absolute coords, lowercase = relative to current position
"""

import re
from dataclasses import dataclass
from typing import List, Tuple, Optional

# Command parameter counts (how many numbers each command consumes per iteration)
PARAM_COUNT = {
    'M': 2, 'm': 2,
    'L': 2, 'l': 2,
    'H': 1, 'h': 1,
    'V': 1, 'v': 1,
    'C': 6, 'c': 6,
    'S': 4, 's': 4,
    'Q': 4, 'q': 4,
    'T': 2, 't': 2,
    'A': 7, 'a': 7,
    'Z': 0, 'z': 0,
}


@dataclass
class PathCommand:
    """Represents a single path command with absolute coordinates."""
    cmd: str          # Command type: 'M', 'L', 'C', 'Q', 'A', 'Z'
    args: tuple       # Command arguments (all in absolute coordinates)
    
    def __repr__(self):
        if self.cmd == 'Z':
            return 'Z'
        return f"{self.cmd}{self.args}"


class PathParser:
    """
    Parses SVG path 'd' attribute into normalized commands.
    
    Output commands are always:
    - Uppercase (absolute coordinates)
    - 'M' for moveto
    - 'L' for lineto (H/V converted)
    - 'C' for cubic Bézier (S converted with reflected control point)
    - 'Q' for quadratic Bézier (T converted with reflected control point)
    - 'A' for arc
    - 'Z' for close
    """
    
    def __init__(self):
        self.commands: List[PathCommand] = []
        self.x = 0.0  # Current X position
        self.y = 0.0  # Current Y position
        self.start_x = 0.0  # Subpath start X (for Z command)
        self.start_y = 0.0  # Subpath start Y (for Z command)
        self.last_control = None  # Last control point for S/T commands
        self.last_cmd = None  # Last command type
    
    def parse(self, d: str) -> List[PathCommand]:
        """
        Parse path 'd' attribute string into list of PathCommand objects.
        
        Args:
            d: The path data string (e.g., "M10,10 L20,20 Z")
            
        Returns:
            List of PathCommand with absolute coordinates
        """
        self.commands = []
        self.x = self.y = 0.0
        self.start_x = self.start_y = 0.0
        self.last_control = None
        self.last_cmd = None
        
        if not d:
            return []
        
        # Tokenize: split into commands and numbers
        tokens = self._tokenize(d)
        
        i = 0
        while i < len(tokens):
            token = tokens[i]
            
            if token in PARAM_COUNT:
                cmd = token
                i += 1
                param_count = PARAM_COUNT[cmd]
                
                # Handle Z/z (no parameters)
                if param_count == 0:
                    self._process_command(cmd, [])
                    continue
                
                # Collect parameters and process (commands can repeat)
                while i < len(tokens) and self._is_number(tokens[i]):
                    params = []
                    for _ in range(param_count):
                        if i < len(tokens) and self._is_number(tokens[i]):
                            params.append(float(tokens[i]))
                            i += 1
                        else:
                            break
                    
                    if len(params) == param_count:
                        self._process_command(cmd, params)
                        # After first M/m, subsequent coords are L/l
                        if cmd == 'M':
                            cmd = 'L'
                        elif cmd == 'm':
                            cmd = 'l'
            else:
                # Skip unknown tokens
                i += 1
        
        return self.commands
    
    def _tokenize(self, d: str) -> List[str]:
        """
        Split path string into tokens (commands and numbers).
        
        Handles:
        - Commands: single letters M, L, C, etc.
        - Numbers: integers, floats, negative, scientific notation
        - Separators: spaces, commas, or implicit (e.g., "10-5" = "10 -5")
        """
        # Regex pattern for numbers (including negative and scientific notation)
        # Also matches command letters
        pattern = r'([MmLlHhVvCcSsQqTtAaZz])|([+-]?(?:\d+\.?\d*|\.\d+)(?:[eE][+-]?\d+)?)'
        
        tokens = []
        for match in re.finditer(pattern, d):
            cmd, num = match.groups()
            tokens.append(cmd if cmd else num)
        
        return tokens
    
    def _is_number(self, token: str) -> bool:
        """Check if token is a number."""
        try:
            float(token)
            return True
        except (ValueError, TypeError):
            return False
    
    def _process_command(self, cmd: str, params: List[float]):
        """Process a single command and add to output list."""
        is_relative = cmd.islower()
        cmd_upper = cmd.upper()
        
        if cmd_upper == 'M':
            # MoveTo
            x, y = params[0], params[1]
            if is_relative:
                x += self.x
                y += self.y
            self.x, self.y = x, y
            self.start_x, self.start_y = x, y
            self.commands.append(PathCommand('M', (x, y)))
            self.last_control = None
            
        elif cmd_upper == 'L':
            # LineTo
            x, y = params[0], params[1]
            if is_relative:
                x += self.x
                y += self.y
            self.x, self.y = x, y
            self.commands.append(PathCommand('L', (x, y)))
            self.last_control = None
            
        elif cmd_upper == 'H':
            # Horizontal LineTo
            x = params[0]
            if is_relative:
                x += self.x
            self.x = x
            self.commands.append(PathCommand('L', (self.x, self.y)))
            self.last_control = None
            
        elif cmd_upper == 'V':
            # Vertical LineTo
            y = params[0]
            if is_relative:
                y += self.y
            self.y = y
            self.commands.append(PathCommand('L', (self.x, self.y)))
            self.last_control = None
            
        elif cmd_upper == 'C':
            # Cubic Bézier: C x1 y1 x2 y2 x y
            x1, y1, x2, y2, x, y = params
            if is_relative:
                x1 += self.x; y1 += self.y
                x2 += self.x; y2 += self.y
                x += self.x; y += self.y
            self.commands.append(PathCommand('C', (x1, y1, x2, y2, x, y)))
            self.last_control = (x2, y2)  # Save second control point
            self.x, self.y = x, y
            
        elif cmd_upper == 'S':
            # Smooth Cubic: S x2 y2 x y (x1,y1 is reflection of previous control)
            x2, y2, x, y = params
            if is_relative:
                x2 += self.x; y2 += self.y
                x += self.x; y += self.y
            
            # Calculate reflected control point
            if self.last_cmd in ('C', 'S') and self.last_control:
                x1 = 2 * self.x - self.last_control[0]
                y1 = 2 * self.y - self.last_control[1]
            else:
                x1, y1 = self.x, self.y
            
            self.commands.append(PathCommand('C', (x1, y1, x2, y2, x, y)))
            self.last_control = (x2, y2)
            self.x, self.y = x, y
            
        elif cmd_upper == 'Q':
            # Quadratic Bézier: Q x1 y1 x y
            x1, y1, x, y = params
            if is_relative:
                x1 += self.x; y1 += self.y
                x += self.x; y += self.y
            self.commands.append(PathCommand('Q', (x1, y1, x, y)))
            self.last_control = (x1, y1)
            self.x, self.y = x, y
            
        elif cmd_upper == 'T':
            # Smooth Quadratic: T x y
            x, y = params
            if is_relative:
                x += self.x
                y += self.y
            
            # Calculate reflected control point
            if self.last_cmd in ('Q', 'T') and self.last_control:
                x1 = 2 * self.x - self.last_control[0]
                y1 = 2 * self.y - self.last_control[1]
            else:
                x1, y1 = self.x, self.y
            
            self.commands.append(PathCommand('Q', (x1, y1, x, y)))
            self.last_control = (x1, y1)
            self.x, self.y = x, y
            
        elif cmd_upper == 'A':
            # Arc: A rx ry x-rotation large-arc-flag sweep-flag x y
            rx, ry, rotation, large_arc, sweep, x, y = params
            if is_relative:
                x += self.x
                y += self.y
            # Flags are 0 or 1
            large_arc = int(large_arc)
            sweep = int(sweep)
            self.commands.append(PathCommand('A', (rx, ry, rotation, large_arc, sweep, x, y)))
            self.x, self.y = x, y
            self.last_control = None
            
        elif cmd_upper == 'Z':
            # Close path
            self.commands.append(PathCommand('Z', ()))
            self.x, self.y = self.start_x, self.start_y
            self.last_control = None
        
        self.last_cmd = cmd_upper


def parse_path(d: str) -> List[PathCommand]:
    """Convenience function to parse a path string."""
    return PathParser().parse(d)
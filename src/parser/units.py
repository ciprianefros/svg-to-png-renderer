"""
SVG Unit Conversion - Handles conversion between SVG units and pixels.

Supports: px, pt, pc, mm, cm, in, em, rem, ex, and percentages.
Default DPI is 96 (standard web DPI).
"""
import re
from typing import Optional, Tuple

DEFAULT_DPI = 96

UNIT_TO_PX = {
    'px': 1.0,
    'pt': 96.0 / 72.0,      # 1pt = 1/72 inch
    'pc': 96.0 / 6.0,       # 1pc = 12pt = 1/6 inch
    'mm': 96.0 / 25.4,      # 1in = 25.4mm
    'cm': 96.0 / 2.54,      # 1in = 2.54cm
    'in': 96.0,             # 1in = 96px at 96dpi
}


class UnitConverter:
    """Handles conversion of SVG units to pixels."""
    
    def __init__(self, dpi: float = DEFAULT_DPI, font_size: float = 16.0):
        """
        Initialize unit converter.
        
        Args:
            dpi: Dots per inch for conversion
            font_size: Default font size for em/rem units (in px)
        """
        self.dpi = dpi
        self.font_size = font_size
        self.dpi_factor = dpi / DEFAULT_DPI
        
    def parse_length(self, value: str, reference: Optional[float] = None) -> float:
        """
        Parse a length value and convert to pixels.
        
        Args:
            value: String like "10px", "2cm", "50%"
            reference: Reference value for percentage calculations
            
        Returns:
            Length in pixels as float
        """
        if not value or value == 'none':
            return 0.0
            
        # Convert to string and strip whitespace
        value = str(value).strip()
        
        # Try to match number with optional unit
        match = re.match(r'^([+-]?\d*\.?\d+(?:[eE][+-]?\d+)?)\s*([a-z%]*)$', value)
        
        if not match:
            return 0.0
            
        number, unit = match.groups()
        number = float(number)
        
        # No unit means pixels in SVG
        if not unit or unit == 'px':
            return number
            
        # Percentage
        if unit == '%':
            if reference is not None:
                return (number / 100.0) * reference
            return 0.0
            
        # Em/rem (relative to font size)
        if unit == 'em' or unit == 'rem':
            return number * self.font_size
            
        # Ex (roughly 0.5em)
        if unit == 'ex':
            return number * self.font_size * 0.5
            
        # Absolute units
        if unit in UNIT_TO_PX:
            return number * UNIT_TO_PX[unit] * self.dpi_factor
            
        # Unknown unit, treat as pixels
        return number
    
    def parse_viewbox(self, viewbox_str: str) -> Optional[Tuple[float, float, float, float]]:
        """
        Parse viewBox attribute.
        
        Args:
            viewbox_str: String like "0 0 100 100"
            
        Returns:
            Tuple of (min_x, min_y, width, height) or None
        """
        if not viewbox_str:
            return None
            
        parts = re.split(r'[\s,]+', viewbox_str.strip())
        if len(parts) != 4:
            return None
            
        try:
            return tuple(float(p) for p in parts)
        except ValueError:
            return None


def parse_number(value: str) -> float:
    """Quick parse a number from string, return 0 if invalid."""
    try:
        return float(str(value).strip())
    except (ValueError, AttributeError):
        return 0.0


def parse_number_list(value: str) -> list:
    """Parse a space/comma separated list of numbers."""
    if not value:
        return []
    
    # Replace commas with spaces, split, and convert
    value = value.replace(',', ' ')
    parts = value.split()
    
    result = []
    for part in parts:
        try:
            result.append(float(part))
        except ValueError:
            continue
            
    return result
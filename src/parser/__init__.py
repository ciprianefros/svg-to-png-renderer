"""
SVG Parser module - Phase 1: XML parsing and DOM normalization.
"""

from .svg_parser import SVGParser, parse_svg
from .dom_tree import SVGElement, create_element
from .units import UnitConverter, parse_number, parse_number_list
from .path_parser import PathParser, PathCommand, parse_path

__all__ = [
    'SVGParser',
    'parse_svg',
    'SVGElement',
    'create_element',
    'UnitConverter',
    'parse_number',
    'parse_number_list',
    'PathParser',
    'PathCommand',
    'parse_path',
]
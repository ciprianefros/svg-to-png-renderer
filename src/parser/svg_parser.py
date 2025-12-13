"""
Main SVG parser - converts XML to internal scene graph.
"""

import xml.etree.ElementTree as ET
from typing import Union, IO
from pathlib import Path

from .dom_tree import SVGElement
from .units import UnitConverter, parse_number, parse_number_list
from .path_parser import parse_path

# Defining what attributes each shape might have
SHAPE_ATTRS = {
    'svg': ['width', 'height'],
    'rect': ['x', 'y', 'width', 'height', 'rx', 'ry'],
    'circle': ['cx', 'cy', 'r'],
    'ellipse': ['cx', 'cy', 'rx', 'ry'],
    'line': ['x1', 'y1', 'x2', 'y2'],
}

# Visual attributes common to all elements
VISUAL_ATTRS = ['fill', 'stroke', 'stroke-width', 'opacity', 
                'fill-opacity', 'stroke-opacity', 'id']

SKIP_TAGS = {'defs', 'style', 'script', 'metadata'}


class SVGParser:
    """Parse SVG documents into element tree."""
    
    def __init__(self, dpi=96.0):
        self.conv = UnitConverter(dpi)
        
    def parse(self, source: Union[str, Path, IO]) -> SVGElement:
        """Parse SVG from string, file path, or file object."""
        # Parse XML
        if isinstance(source, str):
            root = ET.fromstring(source) if source.strip().startswith('<') else ET.parse(source).getroot()
        else:
            root = ET.parse(source).getroot()
        
        tag = root.tag.split('}')[-1]  # Strip namespace
        if tag != 'svg':
            raise ValueError(f"Root must be <svg>, got <{tag}>")
        
        return self._parse(root)
    
    def _parse(self, xml_elem) -> SVGElement:
        """Parse element recursively."""
        tag = xml_elem.tag.split('}')[-1]
        
        if tag in SKIP_TAGS:
            return None
        
        elem = SVGElement(tag)
        attrs = xml_elem.attrib
        
        # Parse shape-specific attributes
        if tag in SHAPE_ATTRS:
            for attr in SHAPE_ATTRS[tag]:
                value = attrs.get(attr, '0')
                setattr(elem, attr, self.conv.parse_length(value))
        
        # Special cases
        if tag == 'svg' and 'viewBox' in attrs:
            elem.viewbox = self.conv.parse_viewbox(attrs['viewBox'])
            if elem.viewbox and (elem.width == 0 or elem.height == 0):
                elem.width, elem.height = elem.viewbox[2], elem.viewbox[3]
        
        elif tag in ['polyline', 'polygon'] and 'points' in attrs:
            nums = parse_number_list(attrs['points'])
            elem.points = [(nums[i], nums[i+1]) for i in range(0, len(nums)-1, 2)]
        
        elif tag == 'path':
            elem.d = attrs.get('d', '')
            # Parse path commands into structured data
            elem.path_commands = parse_path(elem.d)
        
        elif tag == 'text':
            elem.text_content = xml_elem.text or ''
            elem.x = self.conv.parse_length(attrs.get('x', '0'))
            elem.y = self.conv.parse_length(attrs.get('y', '0'))   
        
        # Parse visual attributes
        elem.id = attrs.get('id')
        elem.fill = attrs.get('fill', 'black')
        elem.stroke = attrs.get('stroke')
        elem.stroke_width = self.conv.parse_length(attrs.get('stroke-width', '1'))
        elem.opacity = parse_number(attrs.get('opacity', '1'))
        elem.fill_opacity = parse_number(attrs.get('fill-opacity', '1'))
        elem.stroke_opacity = parse_number(attrs.get('stroke-opacity', '1'))
        
        # Parsing stroke styles
        elem.stroke_linecap = attrs.get('stroke-linecap', 'butt')
        elem.stroke_linejoin = attrs.get('stroke-linejoin', 'miter')
        elem.stroke_dasharray = attrs.get('stroke-dasharray')
        elem.stroke_dashoffset = self.conv.parse_length(attrs.get('stroke-dashoffset', '0'))
        elem.stroke_miterlimit = parse_number(attrs.get('stroke-miterlimit', '4'))
        
        if 'transform' in attrs:
            elem.transform = attrs['transform'] 
            
        # Parse children
        for child_xml in xml_elem:
            child = self._parse(child_xml)
            if child:
                elem.add_child(child)
        
        return elem


def parse_svg(source: Union[str, Path, IO], dpi=96.0) -> SVGElement:
    """Convenience function to parse SVG."""
    return SVGParser(dpi).parse(source)
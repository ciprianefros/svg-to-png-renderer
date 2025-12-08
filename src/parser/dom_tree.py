"""
Internal DOM tree representation for parsed SVG elements.
Simple, flexible node-based structure.
"""

from typing import Dict, List, Optional, Any


class SVGElement:
    """Universal SVG element node - handles all element types."""
    
    def __init__(self, tag: str, **attrs):
        self.tag = tag
        self.attrs = attrs  # All attributes in one dict
        self.children: List[SVGElement] = []
        self.parent: Optional[SVGElement] = None
        
    def __repr__(self):
        attrs_str = ', '.join(f'{k}={v}' for k, v in list(self.attrs.items())[:3])
        return f"<{self.tag} {attrs_str}{'...' if len(self.attrs) > 3 else ''}>"
    
    def __getattr__(self, name):
        """Allow attribute access like element.width instead of element.attrs['width']"""
        if name in ('tag', 'attrs', 'children', 'parent'):
            return object.__getattribute__(self, name)
        return self.attrs.get(name)
    
    def __setattr__(self, name, value):
        """Allow setting attributes naturally"""
        if name in ('tag', 'attrs', 'children', 'parent'):
            object.__setattr__(self, name, value)
        else:
            if not hasattr(self, 'attrs'):
                object.__setattr__(self, name, value)
            else:
                self.attrs[name] = value
    
    def get(self, name: str, default: Any = None) -> Any:
        """Safely get an attribute with default"""
        return self.attrs.get(name, default)
    
    def add_child(self, child: 'SVGElement'):
        """Add a child element"""
        child.parent = self
        self.children.append(child)
    
    def iter_descendants(self):
        """Iterate all descendants depth-first"""
        for child in self.children:
            yield child
            yield from child.iter_descendants()
    
    def find(self, tag: str) -> List['SVGElement']:
        """Find all descendants with given tag"""
        return [child for child in self.iter_descendants() if child.tag == tag]
    
    def find_by_id(self, element_id: str) -> Optional['SVGElement']:
        """Find element by id"""
        if self.get('id') == element_id:
            return self
        for child in self.iter_descendants():
            if child.get('id') == element_id:
                return child
        return None


def create_element(tag: str, **attrs) -> SVGElement:
    """Factory function to create SVG elements"""
    return SVGElement(tag, **attrs)
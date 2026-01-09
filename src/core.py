"""
Core API - Central interface for SVG rendering operations.
"""

from pathlib import Path
from typing import Optional, Union, Dict, Any
from dataclasses import dataclass
from datetime import datetime
import numpy as np
from parser import parse_svg
from renderer import RenderEngine
from export import export_png, get_image_info


@dataclass
class RenderResult:
    """Result of a render operation."""
    success: bool
    output_path: Optional[Path] = None
    width: int = 0
    height: int = 0
    duration_ms: float = 0
    error: Optional[str] = None


class SVGRenderer:
    """Main API for SVG to PNG conversion."""
    
    def __init__(self, output_dir: str = None, dpi: float = 96.0):
        if output_dir is None:
            # Use project-relative path
            project_root = Path(__file__).parent.parent
            output_dir = project_root / "exports"
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.dpi = dpi 
        self.last_result: Optional[RenderResult] = None
    
    def render_file(self, svg_path: Union[str, Path], 
                    output_name: Optional[str] = None,
                    scale: float = 1.0) -> RenderResult:
        """
        Render an SVG file to PNG.
        
        Args:
            svg_path: Path to SVG file
            output_name: Output filename (auto-generated if None)
            scale: Scale factor for output
        """
        import time
        start = time.time()
        
        try:
            svg_path = Path(svg_path)
            if not svg_path.exists():
                return RenderResult(False, error=f"File not found: {svg_path}")
            
            svg_content = svg_path.read_text()
            output_name = output_name or f"{svg_path.stem}.png"
            
            result = self.render_string(svg_content, output_name, scale)
            result.duration_ms = (time.time() - start) * 1000
            return result
            
        except Exception as e:
            return RenderResult(False, error=str(e), 
                              duration_ms=(time.time() - start) * 1000)
    
    def render_string(self, svg_content: str, 
                      output_name: str,
                      scale: float = 1.0) -> RenderResult:
        """Render SVG string to PNG."""
        import time
        start = time.time()
        
        try:
            scene = parse_svg(svg_content, self.dpi)
            
            width = int(scene.width * scale)
            height = int(scene.height * scale)
            
            engine = RenderEngine(width, height)
            if scale != 1.0:
                scale_matrix = np.array([
                    [scale, 0, 0],
                    [0, scale, 0],
                    [0, 0, 1]
                ])
                engine._render_element(scene, scale_matrix)
            else:
                engine.render(scene)
            
            output_path = self.output_dir / output_name
            export_png(engine, str(output_path))
            
            result = RenderResult(
                success=True,
                output_path=output_path,
                width=width,
                height=height,
                duration_ms=(time.time() - start) * 1000
            )
            self.last_result = result
            return result
            
        except Exception as e:
            return RenderResult(False, error=str(e),
                              duration_ms=(time.time() - start) * 1000)
    
    def batch_render(self, folder: Union[str, Path], 
                     pattern: str = "*.svg") -> list:
        """Render all SVG files in a folder."""
        folder = Path(folder)
        results = []
        
        for svg_file in folder.glob(pattern):
            result = self.render_file(svg_file)
            results.append((svg_file.name, result))
        
        return results
    
    def get_svg_info(self, svg_path: Union[str, Path]) -> Dict[str, Any]:
        """Get information about an SVG file without rendering."""
        try:
            svg_path = Path(svg_path)
            content = svg_path.read_text()
            scene = parse_svg(content)
            
            paths = len(scene.find('path'))
            circles = len(scene.find('circle'))
            rects = len(scene.find('rect'))
            
            return {
                'filename': svg_path.name,
                'width': int(scene.width),
                'height': int(scene.height),
                'elements': {
                    'paths': paths,
                    'circles': circles,
                    'rects': rects,
                    'total': paths + circles + rects
                }
            }
        except Exception as e:
            return {'error': str(e)}


# Singleton instance for easy access
_renderer = None

def get_renderer(output_dir: str = None) -> SVGRenderer:
    """Get or create the global renderer instance."""
    global _renderer
    if _renderer is None:
        _renderer = SVGRenderer(output_dir=output_dir)
    return _renderer

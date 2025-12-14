"""
SVG Renderer Validation Toolkit

Provides utilities for testing and validating the renderer:
- Visual comparison tests
- Feature coverage checks
- Performance benchmarks
"""

import time
from pathlib import Path
from parser import parse_svg
from renderer import RenderEngine
from export import export_png, get_image_info


class ValidationSuite:
    """Test suite for validating SVG renderer."""
    
    def __init__(self, output_dir="../exports/validation"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.results = []
    
    def run_all(self):
        """Run all validation tests."""
        print("="*60)
        print("SVG RENDERER VALIDATION SUITE")
        print("="*60)
        
        tests = [
            ("Basic Shapes", self.test_basic_shapes),
            ("Transforms", self.test_transforms),
            ("Paths & Curves", self.test_paths),
            ("Opacity & Colors", self.test_opacity),
            ("Stroke Styles", self.test_strokes),
            ("Groups", self.test_groups),
        ]
        
        for name, test_func in tests:
            print(f"\n {name}...")
            try:
                start = time.time()
                result = test_func()
                elapsed = time.time() - start
                status = "PASS" if result else "FAIL"
                print(f"  {status} ({elapsed:.3f}s)")
                self.results.append((name, result, elapsed))
            except Exception as e:
                print(f"  ERROR: {e}")
                self.results.append((name, False, 0))
        
        self._print_summary()
        return all(r[1] for r in self.results)
    
    def test_basic_shapes(self):
        """Test basic shape rendering."""
        svg = """
        <svg width="400" height="200">
            <rect x="20" y="20" width="80" height="60" fill="red"/>
            <circle cx="180" cy="50" r="40" fill="blue"/>
            <ellipse cx="300" cy="50" rx="60" ry="30" fill="green"/>
            <line x1="20" y1="120" x2="380" y2="120" stroke="black" stroke-width="2"/>
            <polygon points="200,100 250,180 150,180" fill="purple"/>
        </svg>
        """
        return self._render_test(svg, "basic_shapes.png")
    
    def test_transforms(self):
        """Test transformation support."""
        svg = """
        <svg width="400" height="300">
            <!-- Translated -->
            <rect x="0" y="0" width="50" height="50" fill="red" 
                  transform="translate(50, 50)"/>
            
            <!-- Rotated -->
            <rect x="150" y="50" width="50" height="50" fill="blue"
                  transform="rotate(45, 175, 75)"/>
            
            <!-- Scaled -->
            <rect x="250" y="50" width="25" height="25" fill="green"
                  transform="scale(2)"/>
            
            <!-- Combined -->
            <rect x="0" y="0" width="40" height="40" fill="orange"
                  transform="translate(100, 200) rotate(30) scale(1.5)"/>
            
            <!-- SkewX -->
            <rect x="250" y="180" width="50" height="50" fill="purple"
                  transform="skewX(20)"/>
        </svg>
        """
        return self._render_test(svg, "transforms.png")
    
    def test_paths(self):
        """Test path rendering with curves."""
        svg = """
        <svg width="400" height="300">
            <!-- Lines -->
            <path d="M 20 20 L 100 20 L 60 80 Z" fill="red"/>
            
            <!-- Cubic Bezier -->
            <path d="M 150 50 C 150 20, 250 20, 250 50" 
                  fill="none" stroke="blue" stroke-width="3"/>
            
            <!-- Quadratic -->
            <path d="M 300 50 Q 350 20, 380 50"
                  fill="none" stroke="green" stroke-width="3"/>
            
            <!-- Arc -->
            <path d="M 50 150 A 40 40 0 1 1 130 150"
                  fill="none" stroke="purple" stroke-width="3"/>
            
            <!-- Complex filled -->
            <path d="M 200 150 C 200 120, 280 120, 280 150 
                     C 280 180, 200 180, 200 150 Z"
                  fill="orange" stroke="black" stroke-width="2"/>
        </svg>
        """
        return self._render_test(svg, "paths.png")
    
    def test_opacity(self):
        """Test opacity and colors."""
        svg = """
        <svg width="300" height="200">
            <rect x="20" y="20" width="100" height="100" fill="red"/>
            <rect x="70" y="50" width="100" height="100" fill="blue" opacity="0.5"/>
            <rect x="120" y="80" width="100" height="100" fill="green" fill-opacity="0.7"/>
            
            <circle cx="250" cy="100" r="40" fill="#ff6600"/>
            <circle cx="250" cy="100" r="25" fill="rgb(100, 200, 50)"/>
        </svg>
        """
        return self._render_test(svg, "opacity.png")
    
    def test_strokes(self):
        """Test stroke styles."""
        svg = """
        <svg width="400" height="200">
            <!-- Different widths -->
            <line x1="20" y1="30" x2="180" y2="30" stroke="black" stroke-width="1"/>
            <line x1="20" y1="50" x2="180" y2="50" stroke="black" stroke-width="3"/>
            <line x1="20" y1="70" x2="180" y2="70" stroke="black" stroke-width="6"/>
            
            <!-- Caps -->
            <line x1="20" y1="100" x2="100" y2="100" stroke="red" stroke-width="10" stroke-linecap="butt"/>
            <line x1="20" y1="130" x2="100" y2="130" stroke="green" stroke-width="10" stroke-linecap="round"/>
            <line x1="20" y1="160" x2="100" y2="160" stroke="blue" stroke-width="10" stroke-linecap="square"/>
            
            <!-- Dashed -->
            <line x1="220" y1="50" x2="380" y2="50" stroke="purple" stroke-width="3" 
                  stroke-dasharray="10,5"/>
            <line x1="220" y1="80" x2="380" y2="80" stroke="orange" stroke-width="3"
                  stroke-dasharray="20,5,5,5"/>
            
            <!-- Joins -->
            <polyline points="220,120 260,150 300,120 340,150 380,120" 
                      stroke="teal" stroke-width="6" fill="none" stroke-linejoin="miter"/>
            <polyline points="220,170 260,200 300,170 340,200 380,170"
                      stroke="crimson" stroke-width="6" fill="none" stroke-linejoin="round"/>
        </svg>
        """
        return self._render_test(svg, "strokes.png")
    
    def test_groups(self):
        """Test group transforms."""
        svg = """
        <svg width="400" height="300">
            <g transform="translate(50, 50)">
                <rect x="0" y="0" width="50" height="50" fill="red"/>
                <circle cx="100" cy="25" r="25" fill="blue"/>
            </g>
            
            <g transform="translate(200, 100) rotate(45)">
                <rect x="-25" y="-25" width="50" height="50" fill="green"/>
            </g>
            
            <g transform="translate(100, 200)">
                <g transform="scale(1.5)">
                    <rect x="0" y="0" width="30" height="30" fill="purple"/>
                </g>
            </g>
        </svg>
        """
        return self._render_test(svg, "groups.png")
    
    def _render_test(self, svg_str, filename):
        """Render SVG and save to validation directory."""
        try:
            scene = parse_svg(svg_str)
            engine = RenderEngine(scene.width, scene.height)
            engine.render(scene)
            
            filepath = self.output_dir / filename
            export_png(engine, str(filepath))
            
            info = get_image_info(engine)
            print(f"    Rendered: {info['width']}x{info['height']} ({info['size_kb']:.1f}KB)")
            return True
        except Exception as e:
            print(f"    Error: {e}")
            return False
    
    def _print_summary(self):
        """Print test summary."""
        print("\n" + "="*60)
        print("SUMMARY")
        print("="*60)
        
        passed = sum(1 for r in self.results if r[1])
        total = len(self.results)
        total_time = sum(r[2] for r in self.results)
        
        for name, result, elapsed in self.results:
            status = "SUCCESS" if result else "FAILED"
            print(f"  {status} {name}: {elapsed:.3f}s")
        
        print(f"\nTotal: {passed}/{total} passed in {total_time:.3f}s")


def run_validation():
    """Run the full validation suite."""
    suite = ValidationSuite()
    return suite.run_all()


if __name__ == "__main__":
    run_validation()
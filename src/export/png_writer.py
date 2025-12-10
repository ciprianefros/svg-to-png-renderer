"""PNG export."""
from PIL import Image
from pathlib import Path

def export_png(engine, filename):
    """Export rendered buffer to PNG in exports/ directory."""
    # Get project root
    project_root = Path(__file__).parent.parent.parent
    
    # Create exports directory
    export_dir = project_root / "exports"
    export_dir.mkdir(parents=True, exist_ok=True)
    
    # Construct the filepath
    filepath = Path(filename)
    if not filepath.is_absolute() and filepath.parent == Path('.'):
        filepath = export_dir / filename
    
    # Save the image
    Image.fromarray(engine.to_array(), 'RGBA').save(filepath)
    print(f"Saved: {filepath}")
    
    return filepath
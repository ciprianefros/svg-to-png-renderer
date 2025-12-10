"""PNG export."""
from PIL import Image

def export_png(engine, filename):
    """Export rendered buffer to PNG."""
    Image.fromarray(engine.to_array(), 'RGBA').save(filename)
    print(f"Saved: {filename}")
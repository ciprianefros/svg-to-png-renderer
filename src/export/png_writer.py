"""PNG export."""
from PIL import Image
from PIL.PngImagePlugin import PngInfo
from pathlib import Path
from datetime import datetime


def export_png(engine, filename, **options):
    """
    Export rendered buffer to PNG file.
    
    Args:
        engine: RenderEngine with rendered buffer
        filename: Output filename (saved to exports/ if relative)
        **options:
            quality: 'fast' or 'best' (compression level)
            metadata: dict of custom metadata to embed
            background: Background color if transparency removed
            
    Returns:
        Path to saved file
    """
    # Get project root and ensure exports directory
    project_root = Path(__file__).parent.parent.parent
    export_dir = project_root / "exports"
    export_dir.mkdir(parents=True, exist_ok=True)
    
    # Determine output path
    filepath = Path(filename)
    if not filepath.is_absolute() and filepath.parent == Path('.'):
        filepath = export_dir / filename
    
    # Get the image array
    arr = engine.to_array()
    img = Image.fromarray(arr, 'RGBA')
    
    # Handle options
    quality = options.get('quality', 'best')
    compress_level = 1 if quality == 'fast' else 6
    
    # Handle background (remove transparency)
    bg_color = options.get('background')
    if bg_color:
        background = Image.new('RGBA', img.size, bg_color)
        background.paste(img, mask=img.split()[3])  # Use alpha channel as mask
        img = background.convert('RGB')
    
    # Build metadata
    metadata = PngInfo()
    metadata.add_text("Software", "SVG-to-PNG Renderer")
    metadata.add_text("Creation Time", datetime.now().isoformat())
    metadata.add_text("Dimensions", f"{img.width}x{img.height}")
    
    # Add custom metadata
    custom_meta = options.get('metadata', {})
    for key, value in custom_meta.items():
        metadata.add_text(key, str(value))
    
    # Save
    img.save(filepath, 'PNG', compress_level=compress_level, pnginfo=metadata)
    print(f"Saved: {filepath}")
    
    return filepath


def export_with_scale(engine, filename, scale=1.0, **options):
    """
    Export with scaling (for high-DPI or thumbnails).
    
    Args:
        engine: RenderEngine
        filename: Output filename
        scale: Scale factor (2.0 = double size)
        **options: Passed to export_png
    """
    arr = engine.to_array()
    img = Image.fromarray(arr, 'RGBA')
    
    if scale != 1.0:
        new_size = (int(img.width * scale), int(img.height * scale))
        resample = Image.LANCZOS if scale > 1 else Image.BILINEAR
        img = img.resize(new_size, resample)
    
    # Save through standard export
    project_root = Path(__file__).parent.parent.parent
    export_dir = project_root / "exports"
    export_dir.mkdir(parents=True, exist_ok=True)
    
    filepath = Path(filename)
    if not filepath.is_absolute() and filepath.parent == Path('.'):
        filepath = export_dir / filename
    
    img.save(filepath, 'PNG')
    print(f"Saved (scale {scale}x): {filepath}")
    return filepath


def get_image_info(engine):
    """Get information about the rendered image."""
    arr = engine.to_array()
    return {
        'width': arr.shape[1],
        'height': arr.shape[0],
        'channels': arr.shape[2],
        'dtype': str(arr.dtype),
        'size_bytes': arr.nbytes,
        'size_kb': arr.nbytes / 1024,
    }
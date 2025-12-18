"""Path utilities and directory scanning."""

from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).parent.parent.parent
SAMPLES_DIR = PROJECT_ROOT / "samples"
HOME_DIR = Path.home()

# Directories to skip during recursive scans
SKIP_DIRS = {'node_modules', '__pycache__', '.git', 'venv', 'env', '.cache', '.local', 'snap'}


def get_svg_files(directory: Path, recursive: bool = False) -> list[Path]:
    """Get all SVG files from a directory."""
    if recursive:
        return sorted(directory.rglob("*.svg"))
    return sorted(directory.glob("*.svg"))


def find_folders_with_svg(base_dir: Path, max_depth: int = 5) -> list[tuple[Path, int]]:
    """
    Recursively find all folders containing SVG files.
    Returns list of (folder_path, svg_count) tuples.
    """
    folders_with_svg = []
    
    try:
        svg_count = len(list(base_dir.glob("*.svg")))
        if svg_count > 0:
            folders_with_svg.append((base_dir, svg_count))
        
        if max_depth > 1:
            for item in base_dir.iterdir():
                if item.is_dir() and not item.name.startswith('.'):
                    if item.name in SKIP_DIRS:
                        continue
                    # Let recursive call add the folder itself
                    folders_with_svg.extend(find_folders_with_svg(item, max_depth - 1))
    except PermissionError:
        pass
    
    return folders_with_svg
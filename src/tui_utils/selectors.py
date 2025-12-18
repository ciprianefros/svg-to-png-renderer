"""Interactive file and folder selection utilities."""

from pathlib import Path
from InquirerPy import inquirer

from .display import console
from .paths import (
    SAMPLES_DIR, 
    HOME_DIR, 
    get_svg_files, 
    find_folders_with_svg
)


def select_svg_file() -> str | None:
    """Interactive SVG file selection with preset locations."""
    location_choices = [
        {"name": f"📁 Samples folder ({SAMPLES_DIR})", "value": "samples"},
        {"name": f"🏠 Home directory ({HOME_DIR})", "value": "home"},
        {"name": "📂 Browse custom path...", "value": "custom"},
        {"name": "← Back to main menu", "value": "back"},
    ]
    
    location = inquirer.select(
        message="Where to look for SVG files?",
        choices=location_choices,
    ).execute()
    
    if location == "back":
        return None
    
    if location == "samples":
        base_dir = SAMPLES_DIR
        recursive = False
    elif location == "home":
        base_dir = HOME_DIR
        recursive = inquirer.confirm(
            message="Search subdirectories recursively?",
            default=False
        ).execute()
    else:
        return inquirer.filepath(
            message="Select SVG file:",
            validate=lambda x: x.endswith('.svg') or "Must be an SVG file",
            only_files=True,
        ).execute()
    
    svg_files = get_svg_files(base_dir, recursive)
    
    if not svg_files:
        console.print(f"[yellow]No SVG files found in {base_dir}[/]")
        return inquirer.filepath(
            message="Enter SVG file path manually:",
            validate=lambda x: x.endswith('.svg') or "Must be an SVG file",
            only_files=True,
        ).execute()
    
    file_choices = []
    for svg_file in svg_files:
        try:
            display_name = svg_file.relative_to(base_dir)
        except ValueError:
            display_name = svg_file.name
        file_choices.append({
            "name": f"📄 {display_name}",
            "value": str(svg_file)
        })
    
    file_choices.append({"name": "← Back to location selection", "value": None})
    
    selected = inquirer.fuzzy(
        message=f"Select SVG file ({len(svg_files)} found):",
        choices=file_choices,
        max_height="70%",
    ).execute()
    
    if selected is None:
        return select_svg_file()
    
    return selected


def select_svg_folder() -> Path | None:
    """Interactive folder selection showing only folders with SVG files."""
    source_choices = [
        {"name": f"📁 Samples folder ({SAMPLES_DIR})", "value": "samples"},
        {"name": "🔍 Scan home directory for folders with SVGs", "value": "scan"},
        {"name": "📂 Browse custom path...", "value": "custom"},
        {"name": "← Back to main menu", "value": "back"},
    ]
    
    source = inquirer.select(
        message="Where to look for SVG folders?",
        choices=source_choices,
    ).execute()
    
    if source == "back":
        return None
    
    if source == "samples":
        return SAMPLES_DIR
    
    if source == "custom":
        path = inquirer.filepath(
            message="Select folder with SVG files:",
            only_directories=True,
        ).execute()
        return Path(path) if path else None
    
    console.print("\n[yellow]🔍 Scanning for folders with SVG files...[/]")
    
    folders = find_folders_with_svg(HOME_DIR, max_depth=6)
    
    if not folders:
        console.print("[red]No folders with SVG files found.[/]")
        return None
    
    folders.sort(key=lambda x: str(x[0]))
    
    folder_choices = []
    for folder_path, count in folders:
        try:
            display_path = folder_path.relative_to(HOME_DIR)
        except ValueError:
            display_path = folder_path
        
        icon = "📁" if count < 5 else "📂" if count < 20 else "🗂️"
        folder_choices.append({
            "name": f"{icon} ~/{display_path} ({count} SVG{'s' if count > 1 else ''})",
            "value": str(folder_path)
        })
    
    folder_choices.append({"name": "← Back", "value": None})
    
    console.print(f"[green]Found {len(folders)} folders with SVG files[/]\n")
    
    selected = inquirer.fuzzy(
        message="Select folder to batch convert:",
        choices=folder_choices,
        max_height="70%",
    ).execute()
    
    if selected is None:
        return select_svg_folder()
    
    return Path(selected)
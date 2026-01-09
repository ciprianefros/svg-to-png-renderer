#!/usr/bin/env python3
"""SVG-to-PNG Renderer - Interactive TUI Application"""

import sys
import time
from pathlib import Path
from InquirerPy import inquirer
from InquirerPy.separator import Separator
from rich.table import Table

from core import get_renderer
from generator import generate_art, PALETTES
from tui_utils import (
    console,
    clear_screen,
    show_header,
    show_result,
    select_svg_file,
    select_svg_folder,
)


# === Menu Actions ===

def action_render_file():
    """Render a single SVG file."""
    clear_screen()
    show_header()
    console.print("\n[bold]📁 Render SVG File[/]\n")
    
    svg_path = select_svg_file()
    if not svg_path:
        return
    
    default_name = Path(svg_path).stem + ".png"
    output_name = inquirer.text(
        message="Output filename:",
        default=default_name,
    ).execute()
    
    scale = inquirer.number(
        message="Scale factor:",
        default=1.0,
        float_allowed=True,
        min_allowed=0.1,
        max_allowed=10.0,
    ).execute()
    
    console.print("\n[yellow]Rendering...[/]")
    result = get_renderer().render_file(svg_path, output_name, float(scale))
    
    console.print()
    show_result(result, "Render Complete")
    inquirer.confirm(message="Press Enter to continue...", default=True).execute()


def action_generate_art():
    """Generate random artwork."""
    clear_screen()
    show_header()
    console.print("\n[bold]🎨 Generate Random Art[/]\n")
    
    styles = ["geometric", "organic", "cosmic", "minimal", "waves", "crystals"]
    style = inquirer.select(
        message="Art style:",
        choices=styles,
        default="geometric"
    ).execute()
    
    palette = inquirer.select(
        message="Color palette:",
        choices=list(PALETTES.keys()),
        default="vibrant"
    ).execute()
    
    complexity = inquirer.number(
        message="Complexity (1-100):",
        default=50,
        min_allowed=1,
        max_allowed=100,
    ).execute()
    
    presets = {
        "Square (800×800)": (800, 800),
        "Landscape (1200×800)": (1200, 800),
        "Portrait (800×1200)": (800, 1200),
        "HD (1920×1080)": (1920, 1080),
        "Custom": None,
    }
    
    size_choice = inquirer.select(
        message="Canvas size:",
        choices=list(presets.keys()),
    ).execute()
    
    if presets[size_choice]:
        width, height = presets[size_choice]
    else:
        width = int(inquirer.number(message="Width:", default=800).execute())
        height = int(inquirer.number(message="Height:", default=600).execute())
    
    timestamp = int(time.time())
    default_name = f"art_{style}_{timestamp}.png"
    output_name = inquirer.text(
        message="Output filename:",
        default=default_name,
    ).execute()
    
    console.print("\n[yellow]Generating artwork...[/]")
    
    svg_content = generate_art(
        style=style,
        palette=palette,
        complexity=int(complexity),
        width=width,
        height=height
    )
    
    result = get_renderer().render_string(svg_content, output_name)
    
    console.print()
    show_result(result, "Art Generated")
    
    again = inquirer.confirm(
        message="Generate another?",
        default=False
    ).execute()
    
    if again:
        action_generate_art()
    else:
        inquirer.confirm(message="Press Enter to continue...", default=True).execute()


def action_batch_convert():
    """Batch convert folder of SVGs."""
    clear_screen()
    show_header()
    console.print("\n[bold]📂 Batch Convert[/]\n")
    
    folder = select_svg_folder()
    if not folder:
        return
    
    svg_files = list(folder.glob("*.svg"))
    if not svg_files:
        console.print("[red]No SVG files found in folder.[/]")
        inquirer.confirm(message="Press Enter to continue...", default=True).execute()
        return
    
    console.print(f"\n[cyan]Found {len(svg_files)} SVG files in {folder.name}/[/]\n")
    
    for svg_file in svg_files[:5]:
        console.print(f"  [dim]•[/] {svg_file.name}")
    if len(svg_files) > 5:
        console.print(f"  [dim]... and {len(svg_files) - 5} more[/]")
    
    console.print()
    if not inquirer.confirm(message=f"Convert all {len(svg_files)} files?", default=True).execute():
        return
    
    results = get_renderer().batch_render(folder)
    
    table = Table(title="Batch Conversion Results", border_style="blue")
    table.add_column("File", style="cyan")
    table.add_column("Status", justify="center")
    table.add_column("Time", justify="right")
    
    success_count = sum(1 for _, r in results if r.success)
    for filename, result in results:
        table.add_row(filename, "✅" if result.success else "❌", f"{result.duration_ms:.0f}ms")
    
    console.print(table)
    console.print(f"\n[green]{success_count}/{len(results)} files converted successfully[/]")
    inquirer.confirm(message="Press Enter to continue...", default=True).execute()


def action_preview_svg():
    """Preview SVG file info without rendering."""
    clear_screen()
    show_header()
    console.print("\n[bold]🔍 Preview SVG Info[/]\n")
    
    svg_path = select_svg_file()
    if not svg_path:
        return
    
    renderer = get_renderer()
    info = renderer.get_svg_info(svg_path)
    
    if 'error' in info:
        console.print(f"[red]Error: {info['error']}[/]")
    else:
        table = Table(title="SVG Information", border_style="cyan")
        table.add_column("Property", style="cyan")
        table.add_column("Value", style="white")
        
        table.add_row("Filename", info['filename'])
        table.add_row("Dimensions", f"{info['width']} × {info['height']}")
        table.add_row("Paths", str(info['elements']['paths']))
        table.add_row("Circles", str(info['elements']['circles']))
        table.add_row("Rectangles", str(info['elements']['rects']))
        table.add_row("Total Elements", str(info['elements']['total']))
        
        console.print(table)
    
    render_now = inquirer.confirm(
        message="Render this file?",
        default=False
    ).execute()
    
    if render_now:
        output_name = Path(svg_path).stem + ".png"
        result = renderer.render_file(svg_path, output_name)
        show_result(result)
    
    inquirer.confirm(message="Press Enter to continue...", default=True).execute()


def action_gallery():
    """Quick generate multiple art pieces."""
    clear_screen()
    show_header()
    console.print("\n[bold]🖼️  Art Gallery Generator[/]\n")
    
    count = inquirer.number(
        message="How many pieces to generate?",
        default=5,
        min_allowed=1,
        max_allowed=20,
    ).execute()
    
    styles = ["geometric", "organic", "cosmic", "minimal", "waves", "crystals"]
    
    console.print(f"\n[yellow]Generating {count} artworks...[/]\n")
    
    renderer = get_renderer()
    
    for i in range(int(count)):
        style = styles[i % len(styles)]
        palette = list(PALETTES.keys())[i % len(PALETTES)]
        
        svg = generate_art(style=style, palette=palette, complexity=50)
        filename = f"gallery_{i+1}_{style}.png"
        
        result = renderer.render_string(svg, filename)
        status = "✅" if result.success else "❌"
        console.print(f"  {status} {filename} ({style})")
    
    console.print(f"\n[green]Gallery created in exports/ folder[/]")
    inquirer.confirm(message="Press Enter to continue...", default=True).execute()


def action_settings():
    """Configure renderer settings."""
    clear_screen()
    show_header()
    console.print("\n[bold]⚙️  Settings[/]\n")
    
    renderer = get_renderer()
    
    console.print(f"[dim]Current output directory:[/] {renderer.output_dir}")
    console.print(f"[dim]Current DPI:[/] {renderer.dpi}")
    
    new_dir = inquirer.text(
        message="Output directory:",
        default=str(renderer.output_dir),
    ).execute()
    
    if new_dir != str(renderer.output_dir):
        renderer.output_dir = Path(new_dir)
        renderer.output_dir.mkdir(parents=True, exist_ok=True)
        console.print(f"[green]Output directory updated to: {new_dir}[/]")
    
    # DPI setting
    new_dpi = inquirer.number(
        message="Pixel density (DPI):",
        default=renderer.dpi,
        float_allowed=True,
        min_allowed=72.0,
        max_allowed=600.0,
    ).execute()

    if float(new_dpi) != renderer.dpi:
        renderer.dpi = float(new_dpi)
        console.print(f"[green]DPI updated to: {renderer.dpi}[/]")

    inquirer.confirm(message="Press Enter to continue...", default=True).execute()


# === Main Menu ===

def main_menu():
    """Main application menu."""
    while True:
        clear_screen()
        show_header()
        
        choice = inquirer.select(
            message="What would you like to do?",
            choices=[
                {"name": "📁 Render SVG File", "value": "render"},
                {"name": "🎨 Generate Random Art", "value": "generate"},
                {"name": "🖼️  Quick Gallery (5 pieces)", "value": "gallery"},
                {"name": "📂 Batch Convert Folder", "value": "batch"},
                {"name": "🔍 Preview SVG Info", "value": "preview"},
                Separator(),
                {"name": "⚙️  Settings", "value": "settings"},
                {"name": "🚪 Exit", "value": "exit"},
            ],
            pointer="❯",
        ).execute()
        
        actions = {
            "render": action_render_file,
            "generate": action_generate_art,
            "gallery": action_gallery,
            "batch": action_batch_convert,
            "preview": action_preview_svg,
            "settings": action_settings,
        }
        
        if choice == "exit":
            console.print("\n[cyan]Thanks for using SVG Renderer! 👋[/]\n")
            break
        
        if choice in actions:
            actions[choice]()


def main():
    """Application entry point."""
    try:
        main_menu()
    except KeyboardInterrupt:
        console.print("\n[yellow]Interrupted. Goodbye![/]")
        sys.exit(0)


if __name__ == "__main__":
    main()
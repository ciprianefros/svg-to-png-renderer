"""Display utilities for the TUI."""

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


def clear_screen():
    """Clear the terminal screen."""
    console.clear()


def show_header():
    """Display the application header."""
    console.print(Panel.fit(
        "[bold cyan]SVG → PNG Renderer[/]\n"
        "[dim]Transform vector graphics into pixels[/]",
        border_style="cyan"
    ))


def show_result(result, title: str = "Result"):
    """Display a render result in a formatted table."""
    if result.success:
        table = Table(title=title, border_style="green")
        table.add_column("Property", style="cyan")
        table.add_column("Value", style="green")
        table.add_row("Output", str(result.output_path))
        table.add_row("Dimensions", f"{result.width} × {result.height}")
        table.add_row("Time", f"{result.duration_ms:.1f}ms")
        console.print(table)
    else:
        console.print(f"[red]✗ Error: {result.error}[/]")
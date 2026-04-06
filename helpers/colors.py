"""
Cosmic Colors & Gradient Utilities
Beautiful neon gradient styling for Rich console
"""

from rich.console import Console
from rich.text import Text
from rich.style import Style
from typing import List, Tuple


class CosmicColors:
    """Cosmic color palette for CLI"""
    
    # Primary colors
    NEON_PURPLE = "bright_magenta"
    NEON_CYAN = "bright_cyan"
    NEON_PINK = "hot_pink"
    NEON_WHITE = "bold white"
    NEON_BLUE = "bright_blue"
    
    # Gradients
    COSMIC_GRADIENT = [
        "#FF00FF",  # Magenta
        "#FF006E",  # Hot Pink
        "#00D9FF",  # Cyan
        "#0081CF",  # Blue
    ]
    
    PURPLE_CYAN_GRADIENT = [
        "#C400FF",  # Purple
        "#FF00FF",  # Magenta
        "#00D9FF",  # Cyan
        "#00F5FF",  # Bright Cyan
    ]


def create_gradient_text(text: str, gradient_colors: List[str] = None) -> Text:
    """
    Create gradient text using Rich
    
    Args:
        text: Text to gradient
        gradient_colors: List of hex colors for gradient
        
    Returns:
        Rich Text object with gradient styling
    """
    if gradient_colors is None:
        gradient_colors = CosmicColors.PURPLE_CYAN_GRADIENT
    
    gradient_text = Text()
    text_len = len(text)
    
    for i, char in enumerate(text):
        # Calculate which gradient color to use
        color_index = min(int(i / max(1, text_len) * len(gradient_colors)), len(gradient_colors) - 1)
        gradient_text.append(char, style=f"bold {gradient_colors[color_index] if i == 0 else gradient_colors[color_index]}")
    
    return gradient_text


def neon_print(console: Console, text: str, color: str = "bright_magenta", bold: bool = True) -> None:
    """
    Print neon colored text
    
    Args:
        console: Rich Console instance
        text: Text to print
        color: Rich color name
        bold: Whether to bold text
    """
    style = f"bold {color}" if bold else color
    console.print(text, style=style)


def gradient_line(console: Console, length: int = 80, char: str = "═") -> None:
    """
    Print a gradient line
    
    Args:
        console: Rich Console instance
        length: Line length
        char: Character to use for line
    """
    gradient_colors = CosmicColors.PURPLE_CYAN_GRADIENT
    line_text = Text()
    
    for i in range(length):
        color_idx = int(i / length * len(gradient_colors)) % len(gradient_colors)
        line_text.append(char, style=f"bold {gradient_colors[color_idx]}")
    
    console.print(line_text)


def create_neon_border(console: Console, text: str, color: str = "bright_magenta", width: int = 80) -> None:
    """
    Create a neon bordered text box
    
    Args:
        console: Rich Console instance
        text: Text to box
        color: Box color
        width: Box width
    """
    padding = 2
    lines = text.split("\n")
    max_line = max(len(line) for line in lines) if lines else 0
    box_width = min(width, max_line + padding * 2)
    
    style = f"bold {color}"
    
    # Top border
    console.print("╔" + "═" * (box_width - 2) + "╗", style=style)
    
    # Content
    for line in lines:
        padded = line.center(box_width - 4)
        console.print(f"║ {padded} ║", style=style)
    
    # Bottom border
    console.print("╚" + "═" * (box_width - 2) + "╝", style=style)

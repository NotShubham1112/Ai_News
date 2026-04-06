"""
Cosmic Animations & Effects
Typing effects, loading animations, and starfield sequences
"""

import time
import sys
from rich.console import Console
from rich.text import Text
from typing import List
import random


class TypingEffect:
    """Typing animation effect"""
    
    def __init__(self, console: Console, speed: float = 0.02):
        """
        Initialize typing effect
        
        Args:
            console: Rich Console instance
            speed: Character delay in seconds
        """
        self.console = console
        self.speed = speed
    
    def type_text(self, text: str, style: str = "bright_cyan", end: str = "\n") -> None:
        """
        Print text with typing effect
        
        Args:
            text: Text to type
            style: Rich style for text
            end: End character (newline or empty)
        """
        output = Text()
        for char in text:
            output.append(char, style=style)
            self.console.print(output, end="\r", highlight=False)
            time.sleep(self.speed)
        
        self.console.print(output + end, style=style, highlight=False)


class LoadingAnimation:
    """Loading animation with spinner"""
    
    SPINNERS = [
        ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"],
        ["◐", "◓", "◑", "◒"],
        ["◰", "◳", "◲", "◱"],
        ["▐", "▀", "▌", "▄"],
        [">", ">>", ">>>", ">>", ">"],
    ]
    
    COSMIC_BARS = [
        "▮▭▭▭▭",
        "▮▮▭▭▭",
        "▮▮▮▭▭",
        "▮▮▮▮▭",
        "▮▮▮▮▮",
    ]
    
    def __init__(self, console: Console, spinner_type: int = 0):
        """
        Initialize loading animation
        
        Args:
            console: Rich Console instance
            spinner_type: Type of spinner (0-4)
        """
        self.console = console
        self.spinner = self.SPINNERS[min(spinner_type, len(self.SPINNERS) - 1)]
        self.is_running = False
    
    def start(self, text: str = "Loading cosmic energy", style: str = "bright_magenta") -> None:
        """
        Start loading animation (blocking)
        
        Args:
            text: Loading text
            style: Text style
        """
        self.is_running = True
        frame = 0
        
        while self.is_running and frame < 30:  # Run for max 30 frames (adjustable)
            spinner_char = self.spinner[frame % len(self.spinner)]
            bar = self.COSMIC_BARS[min(frame % 5, len(self.COSMIC_BARS) - 1)]
            output = f"{spinner_char} {text}... {bar}"
            
            self.console.print(output, style=style, end="\r", highlight=False)
            time.sleep(0.1)
            frame += 1
        
        self.is_running = False
        self.console.print(" " * 100, end="\r")  # Clear line
    
    def stop(self) -> None:
        """Stop loading animation"""
        self.is_running = False


class StarfieldAnimation:
    """Starfield/twinkling dots animation"""
    
    def __init__(self, console: Console, width: int = 80, height: int = 5):
        """
        Initialize starfield
        
        Args:
            console: Rich Console instance
            width: Field width
            height: Field height
        """
        self.console = console
        self.width = width
        self.height = height
        self.stars: List[List[str]] = []
    
    def generate_starfield(self) -> None:
        """Generate random starfield"""
        self.stars = []
        for _ in range(self.height):
            row = []
            for _ in range(self.width):
                # 20% chance of star
                if random.random() < 0.2:
                    row.append("✦")  # Star character
                else:
                    row.append(" ")
            self.stars.append(row)
    
    def animate(self, frames: int = 5, delay: float = 0.1) -> None:
        """
        Animate starfield with twinkling
        
        Args:
            frames: Number of animation frames
            delay: Delay between frames
        """
        for frame in range(frames):
            self.generate_starfield()
            output = Text()
            
            for row in self.stars:
                for char in row:
                    if char == "✦":
                        # Alternate star brightness
                        brightness = "bold bright_cyan" if random.random() > 0.5 else "dim bright_blue"
                        output.append(char, style=brightness)
                    else:
                        output.append(char, style="dim black")
                output.append("\n")
            
            self.console.print(output, end="\r" if frame < frames - 1 else "")
            time.sleep(delay)


class CinematicSequence:
    """Startup cinematic sequence"""
    
    def __init__(self, console: Console):
        """
        Initialize cinematic
        
        Args:
            console: Rich Console instance
        """
        self.console = console
    
    def startup_sequence(self) -> None:
        """Play startup cinematic sequence"""
        messages = [
            ("🌌 COSMIC COWORK AI", "bright_magenta"),
            ("🚀 Initializing neural networks...", "bright_cyan"),
            ("✨ Loading cosmic energy matrix...", "bright_magenta"),
            ("🔥 Calibrating quantum processors...", "hot_pink"),
            ("⚡ Synchronizing with infinity...", "bright_cyan"),
            ("🌠 Ready for deployment", "bold bright_white"),
        ]
        
        self.console.print("")  # Spacing
        
        for msg, color in messages:
            typer = TypingEffect(self.console, speed=0.01)
            typer.type_text(msg, style=f"bold {color}")
            time.sleep(0.3)
        
        self.console.print("")  # Spacing


def cosmic_pulse(console: Console, text: str, color: str = "bright_magenta", pulses: int = 3) -> None:
    """
    Create a pulsing effect for text
    
    Args:
        console: Rich Console instance
        text: Text to pulse
        color: Text color
        pulses: Number of pulses
    """
    for _ in range(pulses):
        console.print(text, style=f"bold {color}")
        time.sleep(0.15)
        console.print(" " * len(text), end="\r")
        time.sleep(0.15)

"""
COSMIC COWORK AI - Automated Scraper & README Generator
Production-Ready Cosmic-Themed CLI with Beautiful UI
"""

import os
import sys
import json
import subprocess
import time
from pathlib import Path
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from pyfiglet import Figlet
from helpers.colors import CosmicColors, create_neon_border, neon_print, gradient_line
from helpers.animation import TypingEffect, LoadingAnimation, CinematicSequence, StarfieldAnimation


class CosmicConfig:
    """Configuration manager for topic persistence"""
    
    def __init__(self, config_path: str = "config.json"):
        self.config_path = Path(config_path)
        self.config = self._load_config()
    
    def _load_config(self) -> dict:
        """Load configuration from file"""
        if self.config_path.exists():
            try:
                with open(self.config_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError):
                return self._default_config()
        return self._default_config()
    
    @staticmethod
    def _default_config() -> dict:
        """Return default configuration"""
        return {
            "topic": "Artificial Intelligence",
            "last_run": None,
            "total_runs": 0
        }
    
    def save(self) -> None:
        """Save configuration to file"""
        try:
            with open(self.config_path, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=2, ensure_ascii=False)
        except IOError as e:
            print(f"Error saving config: {e}")
    
    def get_topic(self) -> str:
        """Get current topic"""
        return self.config.get("topic", "Artificial Intelligence")
    
    def set_topic(self, topic: str) -> None:
        """Set topic"""
        self.config["topic"] = topic
        self.save()
    
    def get_last_run(self) -> str:
        """Get last run info"""
        return self.config.get("last_run", "Never")
    
    def set_last_run(self) -> None:
        """Update last run timestamp"""
        from datetime import datetime
        self.config["last_run"] = datetime.now().isoformat()
        self.config["total_runs"] = self.config.get("total_runs", 0) + 1
        self.save()


class CosmicCLI:
    """Main Cosmic CLI Application"""
    
    def __init__(self):
        """Initialize CLI"""
        self.console = Console()
        self.config = CosmicConfig()
        self.running = True
        self.readme_summary = "No README generated yet"
    
    def display_banner(self) -> None:
        """Display cosmic ASCII banner"""
        # Use pyfiglet for main title
        fig = Figlet(font='banner')
        title_text = fig.renderText('COSMIC')
        
        # Create a beautiful panel with the banner
        banner_panel = Panel(
            title_text,
            border_style="bright_magenta",
            padding=(1, 2),
            expand=False
        )
        self.console.print(banner_panel)
        
        # Subheading with cosmic emoji
        subheading = Text()
        subheading.append("COWORK AI", style="bold bright_magenta")
        subheading.append(" – Automated Scraper & README Generator", style="bold bright_cyan")
        self.console.print(subheading, justify="center")
        
        # Cosmic tagline
        tagline = Text()
        tagline.append("🌌", style="bright_blue")
        tagline.append(" ✨", style="bright_cyan")
        tagline.append(" 🚀", style="bright_magenta")
        tagline.append(" 🔥", style="hot_pink")
        self.console.print(tagline, justify="center")
        
        gradient_line(self.console, length=80)
        self.console.print()
    
    def display_startup(self) -> None:
        """Display startup cinematic sequence"""
        cinematic = CinematicSequence(self.console)
        cinematic.startup_sequence()
        
        # Starfield animation
        starfield = StarfieldAnimation(self.console, width=60, height=5)
        starfield.animate(frames=4, delay=0.15)
        
        self.console.print()
    
    def display_main_menu(self) -> None:
        """Display main menu"""
        self.console.print()
        menu_text = Text()
        menu_text.append("╔═══════════════════════════════════════════════╗\n", style="bright_magenta")
        menu_text.append("║      🌌 MAIN MENU 🌌                         ║\n", style="bright_magenta")
        menu_text.append("╠═══════════════════════════════════════════════╣\n", style="bright_magenta")
        menu_text.append("║                                               ║\n", style="bright_magenta")
        menu_text.append("║  ", style="bright_magenta")
        menu_text.append("1", style="hot_pink")
        menu_text.append(" - 🚀 Launch Scraper Now                 ║\n", style="bright_magenta")
        menu_text.append("║  ", style="bright_magenta")
        menu_text.append("2", style="hot_pink")
        menu_text.append(" - 🎯 Change Topic                       ║\n", style="bright_magenta")
        menu_text.append("║  ", style="bright_magenta")
        menu_text.append("3", style="hot_pink")
        menu_text.append(" - ⚙️  View Current Config                ║\n", style="bright_magenta")
        menu_text.append("║  ", style="bright_magenta")
        menu_text.append("4", style="hot_pink")
        menu_text.append(" - 📋 View Last README Summary            ║\n", style="bright_magenta")
        menu_text.append("║  ", style="bright_magenta")
        menu_text.append("5", style="hot_pink")
        menu_text.append(" - 🧹 Clear Terminal                      ║\n", style="bright_magenta")
        menu_text.append("║  ", style="bright_magenta")
        menu_text.append("6", style="hot_pink")
        menu_text.append(" - 🚪 Exit Program                       ║\n", style="bright_magenta")
        menu_text.append("║                                               ║\n", style="bright_magenta")
        menu_text.append("╚═══════════════════════════════════════════════╝\n", style="bright_magenta")
        
        self.console.print(menu_text)
        
        # Current topic display
        current_topic = Text()
        current_topic.append("📍 Current Topic: ", style="bright_cyan")
        current_topic.append(self.config.get_topic(), style="bold bright_magenta")
        self.console.print(current_topic)
        self.console.print()
    
    def run_scraper(self) -> None:
        """Execute the scraper with current topic"""
        topic = self.config.get_topic()
        
        self.console.print()
        neon_print(self.console, f"🚀 Launching scraper for: {topic}", color="hot_pink")
        
        # Loading animation
        loading = LoadingAnimation(self.console, spinner_type=0)
        loading.start("Initializing cosmic scraper", style="bright_cyan")
        time.sleep(1.5)
        loading.stop()
        
        # Check if run.py exists
        run_script = Path("run.py")
        if not run_script.exists():
            neon_print(self.console, "⚠️  run.py not found in current directory", color="hot_pink")
            neon_print(self.console, "📝 Please ensure run.py is available in the project root", color="bright_cyan")
            self.console.print()
            input("Press Enter to continue...")
            return
        
        # Execute scraper
        try:
            cmd = [sys.executable, "run.py", "--topic", topic]
            neon_print(self.console, f"📡 Executing: {' '.join(cmd)}", color="bright_cyan")
            self.console.print()
            
            result = subprocess.run(cmd, capture_output=False, text=True)
            
            if result.returncode == 0:
                neon_print(self.console, "✅ Scraper completed successfully!", color="bright_cyan")
                self.readme_summary = f"Successfully processed topic: {topic}"
            else:
                neon_print(self.console, f"⚠️  Scraper exited with code {result.returncode}", color="hot_pink")
        
        except FileNotFoundError:
            neon_print(self.console, "❌ Python executable not found", color="hot_pink")
        except Exception as e:
            neon_print(self.console, f"❌ Error running scraper: {str(e)}", color="hot_pink")
        
        # Update config
        self.config.set_last_run()
        
        self.console.print()
        input("Press Enter to continue...")
    
    def change_topic(self) -> None:
        """Interactive topic change"""
        self.console.print()
        neon_print(self.console, "🎯 Topic Configuration", color="bright_magenta")
        gradient_line(self.console)
        self.console.print()
        
        preset_topics = [
            "Artificial Intelligence",
            "Machine Learning",
            "Data Science",
            "Cloud Computing",
            "Cybersecurity",
            "Web Development",
            "DevOps",
            "Blockchain",
            "Custom Topic"
        ]
        
        for i, topic in enumerate(preset_topics, 1):
            prefix = Text(f"{i}. ", style="hot_pink")
            topic_text = Text(topic, style="bright_cyan")
            self.console.print(prefix + topic_text)
        
        self.console.print()
        
        try:
            choice = input("🔮 Select a topic (1-9) or enter custom: ").strip()
            choice_num = int(choice)
            
            if 1 <= choice_num <= len(preset_topics):
                if preset_topics[choice_num - 1] == "Custom Topic":
                    custom = input("📝 Enter custom topic: ").strip()
                    if custom:
                        self.config.set_topic(custom)
                        neon_print(self.console, f"✅ Topic set to: {custom}", color="bright_cyan")
                else:
                    self.config.set_topic(preset_topics[choice_num - 1])
                    neon_print(self.console, f"✅ Topic set to: {preset_topics[choice_num - 1]}", 
                              color="bright_cyan")
            else:
                neon_print(self.console, "❌ Invalid selection", color="hot_pink")
        
        except ValueError:
            self.console.print()
            self.config.set_topic(choice)
            neon_print(self.console, f"✅ Topic set to: {choice}", color="bright_cyan")
        
        self.console.print()
        input("Press Enter to continue...")
    
    def view_config(self) -> None:
        """Display current configuration"""
        self.console.print()
        
        config_text = f"""
═══════════════════════════════════════
           ⚙️  CONFIGURATION
═══════════════════════════════════════

📍 Current Topic:    {self.config.get_topic()}
⏰ Last Run:         {self.config.get_last_run()}
🎯 Total Runs:       {self.config.config.get('total_runs', 0)}
💾 Config File:      {self.config.config_path}

═══════════════════════════════════════
        """
        
        panel = Panel(
            config_text,
            border_style="bright_cyan",
            title="[bold bright_magenta]System Status[/bold bright_magenta]",
            title_align="center"
        )
        self.console.print(panel)
        
        input("Press Enter to continue...")
    
    def view_readme_summary(self) -> None:
        """Display last README summary"""
        self.console.print()
        
        summary_text = f"""
📋 LAST GENERATION SUMMARY
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

{self.readme_summary}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
        """
        
        panel = Panel(
            summary_text,
            border_style="hot_pink",
            title="[bold bright_cyan]README Summary[/bold bright_cyan]",
            title_align="center"
        )
        self.console.print(panel)
        
        input("Press Enter to continue...")
    
    def clear_terminal(self) -> None:
        """Clear terminal display"""
        os.system('cls' if os.name == 'nt' else 'clear')
        self.display_banner()
    
    def handle_menu_choice(self, choice: str) -> None:
        """Handle menu selection"""
        choice = choice.strip()
        
        if choice == "1":
            self.run_scraper()
        elif choice == "2":
            self.change_topic()
        elif choice == "3":
            self.view_config()
        elif choice == "4":
            self.view_readme_summary()
        elif choice == "5":
            self.clear_terminal()
        elif choice == "6":
            self.exit_program()
        else:
            neon_print(self.console, "❌ Invalid selection. Please choose 1-6", color="hot_pink")
            time.sleep(1)
    
    def exit_program(self) -> None:
        """Exit the program"""
        self.console.print()
        
        exit_msg = Text()
        exit_msg.append("🌌 ", style="bright_magenta")
        exit_msg.append("Thank you for using Cosmic CoWork AI", style="bold bright_cyan")
        exit_msg.append(" 🚀", style="hot_pink")
        self.console.print(exit_msg, justify="center")
        
        gradient_line(self.console)
        
        neon_print(self.console, "✨ Shutting down cosmic servers...", color="bright_cyan")
        time.sleep(0.5)
        neon_print(self.console, "💤 Entering hibernation mode...", color="bright_magenta")
        time.sleep(0.5)
        neon_print(self.console, "👋 See you in the cosmos!", color="hot_pink")
        
        self.console.print()
        self.running = False
    
    def run(self) -> None:
        """Main CLI loop"""
        # Clear screen
        os.system('cls' if os.name == 'nt' else 'clear')
        
        # Display banner
        self.display_banner()
        
        # Startup sequence (only on first run)
        try:
            self.display_startup()
        except KeyboardInterrupt:
            self.console.print()
            neon_print(self.console, "Startup interrupted", color="hot_pink")
        
        # Main loop
        while self.running:
            try:
                self.display_main_menu()
                choice = input("🎯 Select option (1-6): ")
                self.handle_menu_choice(choice)
            
            except KeyboardInterrupt:
                self.console.print()
                neon_print(self.console, "Interrupted by user", color="hot_pink")
                self.exit_program()
            
            except Exception as e:
                neon_print(self.console, f"Error: {str(e)}", color="hot_pink")
                self.console.print()


def main():
    """Entry point"""
    cli = CosmicCLI()
    cli.run()


if __name__ == "__main__":
    main()

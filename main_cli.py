#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║  ██████╗ ██████╗ ███████╗███╗   ███╗██╗ ██████╗                              ║
║  ██╔═══██╗██╔══██╗██╔════╝████╗ ████║██║██╔════╝                              ║
║  ██║   ██║██████╔╝█████╗  ██╔████╔██║██║██║                                   ║
║  ██║   ██║██╔══██╗██╔══╝  ██║╚██╔╝██║██║██║                                   ║
║  ╚██████╔╝██║  ██║███████╗██║ ╚═╝ ██║██║╚██████╗                              ║
║   ╚═════╝ ╚═╝  ╚═╝╚══════╝╚═╝     ╚═╝╚═╝ ╚═════╝                              ║
║                                                                              ║
║   ██████╗ ██████╗ ██╗    ██╗   ██╗ █████╗ ████████╗███████╗██████╗            ║
║  ██╔════╝██╔═══██╗██║    ██║   ██║██╔══██╗╚══██╔══╝██╔════╝██╔══██╗           ║
║  ██║     ██║   ██║██║    ██║   ██║███████║   ██║   █████╗  ██████╔╝           ║
║  ██║     ██║   ██║██║    ╚██╗ ██╔╝██╔══██║   ██║   ██╔══╝  ██╔══██╗           ║
║  ╚██████╗╚██████╔╝███████╗╚████╔╝ ██║  ██║   ██║   ███████╗██║  ██║           ║
║   ╚═════╝ ╚═════╝ ╚══════╝ ╚═══╝  ╚═╝  ╚═╝   ╚═╝   ╚══════╝╚═╝  ╚═╝           ║
║                                                                              ║
║                  Web Scraper → README Generator → GitHub Auto-Updater         ║
║                           Full Implementation CLI                             ║
╚══════════════════════════════════════════════════════════════════════════════╝

Cosmic CoWork AI - Production-Ready CLI with MCP Server Integration
Commands:
    scrape <topic>  - Search and scrape articles for topic
    update          - Generate README from existing data
    push            - Commit and push to GitHub
    all <topic>     - Run full pipeline: scrape → generate → commit → push
    status          - Show repository status
    schedule        - Setup daily automation
"""

import argparse
import sys
import os
from pathlib import Path
from datetime import datetime
from typing import Optional, List

from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.table import Table
from rich.live import Live
from rich.layout import Layout
from rich.align import Align
import time

# Import skills
from skills.search_scrape import SearchAndScrapeSkill
from skills.generate_markdown import GenerateMarkdownSkill
from skills.write_file import WriteToFileSkill
from skills.commit_push import CommitAndPushSkill
from skills.scheduler import RunDailySchedulerSkill
from skills.base import SkillResult

# Import MCP adapters
from mcp_adapters.web_search_adapter import WebSearchAdapter
from mcp_adapters.browser_adapter import BrowserAdapter
from mcp_adapters.filesystem_adapter import FilesystemAdapter
from mcp_adapters.git_adapter import GitAdapter
from mcp_adapters.markdown_adapter import MarkdownAdapter


class CosmicCLI:
    """Main Cosmic CLI Application with Agentic Skills and MCP Integration"""

    # Cosmic ASCII Art Banners
    BANNER_MAIN = """
[bright_magenta]╔══════════════════════════════════════════════════════════════════════════════╗[/bright_magenta]
[bright_cyan]║                                                                              ║[/bright_cyan]
[bright_magenta]║  ██╗  ██╗ ██████╗ ███╗   ██╗███████╗██╗  ██╗ █████╗ ██╗     ██╗     █████╗   ║[/bright_magenta]
[bright_cyan]║  ██║  ██║██╔═══██╗████╗  ██║██╔════╝╚██╗██╔╝██╔══██╗██║     ██║    ██╔══██╗  ║[/bright_cyan]
[hot_pink]║  ███████║██║   ██║██╔██╗ ██║█████╗   ╚███╔╝ ███████║██║     ██║    ███████║  ║[/hot_pink]
[bright_cyan]║  ██╔══██║██║   ██║██║╚██╗██║██╔══╝   ██╔██╗ ██╔══██║██║     ██║    ██╔══██║  ║[/bright_cyan]
[bright_magenta]║  ██║  ██║╚██████╔╝██║ ╚████║███████╗██╔╝ ██╗██║  ██║███████╗███████╗██║  ██║  ║[/bright_magenta]
[hot_pink]║  ╚═╝  ╚═╝ ╚═════╝ ╚═╝  ╚═══╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝╚══════╝╚══════╝╚═╝  ╚═╝  ║[/hot_pink]
[bright_cyan]║                                                                              ║[/bright_cyan]
[bright_magenta]╚══════════════════════════════════════════════════════════════════════════════╝[/bright_magenta]
"""

    BANNER_SMALL = """
[bright_magenta]  🌌 C O S M I C   C O W O R K   A I 🚀[/bright_magenta]
[bright_cyan]  Web Scraper → README Generator → GitHub Auto-Updater[/bright_cyan]
"""

    def __init__(self):
        self.console = Console()
        self.config_path = Path("config.json")
        self.config = self._load_config()

        # Initialize MCP adapters
        self.mcp_adapters = {
            'web_search': WebSearchAdapter(),
            'browser': BrowserAdapter(),
            'filesystem': FilesystemAdapter(),
            'git': GitAdapter(),
            'markdown': MarkdownAdapter(),
        }

        # Initialize skills
        self.skills = {
            'search_scrape': SearchAndScrapeSkill(self.console),
            'generate_markdown': GenerateMarkdownSkill(self.console),
            'write_file': WriteToFileSkill(self.console),
            'commit_push': CommitAndPushSkill(self.console),
            'scheduler': RunDailySchedulerSkill(self.console),
        }

        # Storage for pipeline data
        self.pipeline_data = {}

    def _load_config(self) -> dict:
        """Load configuration from file"""
        import json
        if self.config_path.exists():
            try:
                with open(self.config_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError):
                pass
        return {
            'topic': 'Artificial Intelligence',
            'last_run': None,
            'git_push_enabled': True,
        }

    def _save_config(self):
        """Save configuration to file"""
        import json
        with open(self.config_path, 'w', encoding='utf-8') as f:
            json.dump(self.config, f, indent=2, ensure_ascii=False)

    def display_banner(self):
        """Display cosmic ASCII art banner"""
        self.console.print(self.BANNER_MAIN)
        self.console.print()

    def display_gradient_line(self, char: str = "═", length: int = 80):
        """Display neon gradient line"""
        gradient_colors = ["#FF00FF", "#FF006E", "#00D9FF", "#0081CF"]
        line_text = Text()
        for i in range(length):
            color_idx = int(i / length * len(gradient_colors)) % len(gradient_colors)
            line_text.append(char, style=f"bold {gradient_colors[color_idx]}")
        self.console.print(line_text)

    def log_step(self, step_num: int, message: str, style: str = "bright_cyan"):
        """Log a pipeline step"""
        self.console.print(f"  [bold bright_magenta][{step_num}/5][/bold bright_magenta] [{style}]{message}[/{style}]")

    def log_success(self, message: str):
        """Log success message"""
        self.console.print(f"  [bold bright_cyan]✅ {message}[/bold bright_cyan]")

    def log_error(self, message: str):
        """Log error message"""
        self.console.print(f"  [bold hot_pink]❌ {message}[/bold hot_pink]")

    def log_info(self, message: str):
        """Log info message"""
        self.console.print(f"  [bright_white]ℹ️  {message}[/bright_white]")

    def cmd_scrape(self, topic: str, max_results: int = 10) -> SkillResult:
        """
        Command: scrape <topic>
        Search and scrape articles for a given topic
        """
        self.console.print()
        self.display_gradient_line()
        self.console.print(f"[bold bright_magenta]🔍 SCRAPE MODE[/bold bright_magenta] - Topic: [bold bright_cyan]{topic}[/bold bright_cyan]")
        self.display_gradient_line()
        self.console.print()

        # Connect MCP adapters
        self.mcp_adapters['web_search'].connect()
        self.mcp_adapters['browser'].connect()

        # Execute skill
        skill = self.skills['search_scrape']
        result = skill.execute(topic=topic, max_results=max_results)

        if result.success:
            self.pipeline_data['scrape'] = result.data
            self.config['topic'] = topic
            self._save_config()

            # Display results
            self.console.print()
            self.log_success(f"Scraped {result.data.get('article_count', 0)} articles")
            self.log_info(f"Keywords: {', '.join(result.data.get('keywords', [])[:5])}")
            self.log_info(f"Sources: {', '.join(result.data.get('sources', []))}")

            # Save intermediate data
            self._save_intermediate_data('scrape', result.data)
        else:
            self.log_error(f"Scraping failed: {result.error}")

        return result

    def cmd_update(self, use_cached: bool = True) -> SkillResult:
        """
        Command: update
        Generate README from scraped data
        """
        self.console.print()
        self.display_gradient_line()
        self.console.print(f"[bold bright_magenta]📝 UPDATE MODE[/bold bright_magenta] - Generate README")
        self.display_gradient_line()
        self.console.print()

        # Load data if needed
        if 'scrape' not in self.pipeline_data and use_cached:
            cached = self._load_intermediate_data('scrape')
            if cached:
                self.pipeline_data['scrape'] = cached
                self.log_info("Loaded cached scrape data")

        if 'scrape' not in self.pipeline_data:
            self.log_error("No scrape data available. Run 'scrape <topic>' first.")
            return SkillResult(success=False, error="No data to process")

        # Connect MCP adapters
        self.mcp_adapters['markdown'].connect()
        self.mcp_adapters['filesystem'].connect()

        # Generate markdown
        skill = self.skills['generate_markdown']
        result = skill.execute(data=self.pipeline_data['scrape'])

        if result.success:
            markdown_content = result.data.get('markdown', '')
            self.pipeline_data['markdown'] = markdown_content

            # Write to file
            write_skill = self.skills['write_file']
            write_result = write_skill.execute(
                content=markdown_content,
                filepath="README.md",
                backup=True
            )

            if write_result.success:
                self.log_success(f"README.md generated ({write_result.data.get('size_formatted', 'unknown')})")
                self.pipeline_data['readme_written'] = True
            else:
                self.log_error(f"Failed to write README: {write_result.error}")
                return write_result
        else:
            self.log_error(f"Markdown generation failed: {result.error}")

        return result

    def cmd_push(self, message: str = None) -> SkillResult:
        """
        Command: push
        Commit and push to GitHub
        """
        self.console.print()
        self.display_gradient_line()
        self.console.print(f"[bold bright_magenta]🚀 PUSH MODE[/bold bright_magenta] - Git Operations")
        self.display_gradient_line()
        self.console.print()

        # Connect MCP adapter
        self.mcp_adapters['git'].connect()

        if not self.mcp_adapters['git'].is_connected():
            self.log_error("Not a git repository")
            return SkillResult(success=False, error="Not a git repository")

        # Check if README exists
        if not Path("README.md").exists():
            self.log_error("README.md not found. Run 'update' first.")
            return SkillResult(success=False, error="README.md not found")

        # Execute skill
        skill = self.skills['commit_push']
        result = skill.execute(message=message, files=["README.md"], push=True)

        if result.success:
            self.log_success("Changes committed and pushed to GitHub")
            if result.data.get('commit_hash'):
                self.log_info(f"Commit: {result.data['commit_hash']}")
        else:
            self.log_error(f"Push failed: {result.error}")

        return result

    def cmd_all(self, topic: str, max_results: int = 10, skip_push: bool = False) -> bool:
        """
        Command: all <topic>
        Run full pipeline: scrape → generate → commit → push
        """
        self.console.print()
        self.display_gradient_line()
        self.console.print(f"[bold bright_magenta]🌌 FULL PIPELINE MODE[/bold bright_magenta] - Complete Automation")
        self.display_gradient_line()
        self.console.print()

        start_time = time.time()

        # Progress tracking
        with Progress(
            SpinnerColumn(style="bright_magenta"),
            TextColumn("[progress.description]{task.description}"),
            console=self.console
        ) as progress:

            # Step 1: Scrape
            task = progress.add_task("[bright_cyan]Step 1/4: Scraping articles...", total=None)
            scrape_result = self.cmd_scrape(topic, max_results)
            progress.update(task, completed=True)

            if not scrape_result.success:
                self.log_error("Pipeline failed at scraping step")
                return False

            time.sleep(0.5)

            # Step 2: Generate
            task = progress.add_task("[bright_cyan]Step 2/4: Generating README...", total=None)
            update_result = self.cmd_update(use_cached=False)
            progress.update(task, completed=True)

            if not update_result.success:
                self.log_error("Pipeline failed at update step")
                return False

            time.sleep(0.5)

            # Step 3: Commit
            task = progress.add_task("[bright_cyan]Step 3/4: Committing changes...", total=None)
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M')
            commit_result = self.skills['commit_push'].execute(
                message=f"Auto-update: {timestamp} - {topic}",
                files=["README.md"],
                push=False
            )
            progress.update(task, completed=True)

            time.sleep(0.5)

            # Step 4: Push
            if not skip_push and self.config.get('git_push_enabled', True):
                task = progress.add_task("[bright_cyan]Step 4/4: Pushing to GitHub...", total=None)
                push_result = self.skills['commit_push'].execute(
                    message=None,  # Use existing commit
                    push=True
                )
                progress.update(task, completed=True)
            else:
                self.log_info("Push step skipped")
                push_result = SkillResult(success=True)

        # Summary
        duration = time.time() - start_time

        self.console.print()
        self.display_gradient_line()
        self.console.print(f"[bold bright_magenta]✨ PIPELINE COMPLETED[/bold bright_magenta]")
        self.display_gradient_line()
        self.console.print()

        self.log_success(f"Topic: {topic}")
        self.log_success(f"Articles: {self.pipeline_data.get('scrape', {}).get('article_count', 0)}")
        self.log_success(f"Duration: {duration:.2f}s")
        self.log_success(f"Status: {'✅ Success' if all([scrape_result.success, update_result.success, commit_result.success]) else '❌ Failed'}")

        # Update config
        self.config['last_run'] = datetime.now().isoformat()
        self._save_config()

        return True

    def cmd_status(self):
        """
        Command: status
        Show repository and system status
        """
        self.console.print()
        self.display_gradient_line()
        self.console.print(f"[bold bright_magenta]📊 STATUS MODE[/bold bright_magenta]")
        self.display_gradient_line()
        self.console.print()

        # Create status table
        table = Table(title="System Status", border_style="bright_magenta")
        table.add_column("Component", style="bright_cyan")
        table.add_column("Status", style="bright_white")

        # Check git status
        git_adapter = self.mcp_adapters['git']
        git_connected = git_adapter.connect()
        table.add_row("Git Repository", "✅ Connected" if git_connected else "❌ Not found")

        if git_connected:
            status = git_adapter.status({})
            if status['success']:
                table.add_row("Current Branch", status['data'].get('branch', 'unknown'))
                table.add_row("Changes Pending", "Yes" if status['data'].get('has_changes') else "No")

        # Check MCP adapters
        for name, adapter in self.mcp_adapters.items():
            connected = adapter.connect()
            table.add_row(f"MCP: {name}", "✅ Ready" if connected else "⚠️ Offline")

        # Config info
        table.add_row("Current Topic", self.config.get('topic', 'Not set'))
        table.add_row("Last Run", self.config.get('last_run', 'Never'))
        table.add_row("Git Push", "Enabled" if self.config.get('git_push_enabled', True) else "Disabled")

        self.console.print(table)
        self.console.print()

    def cmd_schedule(self, action: str = "setup", time: str = "09:00"):
        """
        Command: schedule
        Setup or manage daily automation
        """
        self.console.print()
        self.display_gradient_line()
        self.console.print(f"[bold bright_magenta]⏰ SCHEDULER MODE[/bold bright_magenta]")
        self.display_gradient_line()
        self.console.print()

        skill = self.skills['scheduler']

        if action == "setup":
            # Get python path
            import sys
            python_path = sys.executable

            # Build command
            cmd = f"{python_path} {Path(__file__).resolve()} all"

            self.log_info(f"Setting up daily schedule at {time}")
            result = skill.execute(command=cmd, time=time)

            if result.success:
                self.log_success("Daily automation scheduled!")
                self.log_info(f"Runs daily at {time}")
                self.log_info(f"Command: {cmd}")
            else:
                self.log_error(f"Scheduling failed: {result.error}")

        elif action == "remove":
            result = skill.remove_scheduled_task()
            if result.success:
                self.log_success("Scheduled task removed")
            else:
                self.log_error(f"Removal failed: {result.error}")

        elif action == "list":
            result = skill.list_scheduled_tasks()
            if result.success:
                tasks = result.data.get('tasks', [])
                if tasks:
                    self.log_info(f"Found {len(tasks)} scheduled tasks:")
                    for task in tasks:
                        self.console.print(f"  • {task}")
                else:
                    self.log_info("No scheduled tasks found")
            else:
                self.log_error(f"Failed to list tasks: {result.error}")

        self.console.print()

    def _save_intermediate_data(self, stage: str, data: dict):
        """Save intermediate pipeline data"""
        import json
        cache_dir = Path(".cache")
        cache_dir.mkdir(exist_ok=True)

        cache_file = cache_dir / f"{stage}_data.json"
        with open(cache_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    def _load_intermediate_data(self, stage: str) -> Optional[dict]:
        """Load intermediate pipeline data"""
        import json
        cache_file = Path(".cache") / f"{stage}_data.json"

        if cache_file.exists():
            try:
                with open(cache_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception:
                pass
        return None

    def interactive_mode(self):
        """Run in interactive mode"""
        self.display_banner()

        while True:
            self.console.print()
            self.display_gradient_line("─")
            self.console.print(f"[bold bright_cyan]COMMANDS:[/bold bright_cyan]")
            self.console.print("  [bright_magenta]scrape <topic>[/bright_magenta]  - Search and scrape articles")
            self.console.print("  [bright_magenta]update[/bright_magenta]         - Generate README")
            self.console.print("  [bright_magenta]push[/bright_magenta]           - Commit and push")
            self.console.print("  [bright_magenta]all <topic>[/bright_magenta]    - Run full pipeline")
            self.console.print("  [bright_magenta]status[/bright_magenta]         - Show system status")
            self.console.print("  [bright_magenta]schedule[/bright_magenta]       - Setup daily automation")
            self.console.print("  [bright_magenta]quit[/bright_magenta]           - Exit")
            self.display_gradient_line("─")
            self.console.print()

            try:
                command = input("🌌 > ").strip()
            except (KeyboardInterrupt, EOFError):
                self.console.print("\n[bright_cyan]Goodbye! 🚀[/bright_cyan]")
                break

            if not command:
                continue

            parts = command.split(maxsplit=1)
            cmd = parts[0].lower()
            args = parts[1] if len(parts) > 1 else ""

            if cmd == 'quit' or cmd == 'exit':
                self.console.print("\n[bright_cyan]Goodbye! 🚀[/bright_cyan]")
                break

            elif cmd == 'scrape':
                topic = args or self.config.get('topic', 'Artificial Intelligence')
                self.cmd_scrape(topic)

            elif cmd == 'update':
                self.cmd_update()

            elif cmd == 'push':
                self.cmd_push()

            elif cmd == 'all':
                topic = args or self.config.get('topic', 'Artificial Intelligence')
                self.cmd_all(topic)

            elif cmd == 'status':
                self.cmd_status()

            elif cmd == 'schedule':
                self.cmd_schedule()

            else:
                self.log_error(f"Unknown command: {cmd}")


def main():
    """Main entry point with argument parsing"""
    parser = argparse.ArgumentParser(
        description="Cosmic CoWork AI - Web Scraper to GitHub Auto-Updater",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main_cli.py scrape "Machine Learning"   # Scrape articles
  python main_cli.py update                       # Generate README
  python main_cli.py push                         # Commit and push
  python main_cli.py all "AI"                     # Full pipeline
  python main_cli.py status                       # Show status
  python main_cli.py                              # Interactive mode
        """
    )

    parser.add_argument(
        'command',
        nargs='?',
        choices=['scrape', 'update', 'push', 'all', 'status', 'schedule', 'interactive'],
        default='interactive',
        help='Command to execute'
    )

    parser.add_argument(
        'topic',
        nargs='?',
        default=None,
        help='Topic for scraping (used with scrape/all commands)'
    )

    parser.add_argument(
        '--max-results',
        type=int,
        default=10,
        help='Maximum number of articles to scrape (default: 10)'
    )

    parser.add_argument(
        '--no-push',
        action='store_true',
        help='Skip git push in all command'
    )

    parser.add_argument(
        '--time',
        default='09:00',
        help='Schedule time for scheduler (default: 09:00)'
    )

    args = parser.parse_args()

    cli = CosmicCLI()

    if args.command == 'interactive':
        cli.interactive_mode()
    elif args.command == 'scrape':
        topic = args.topic or cli.config.get('topic', 'Artificial Intelligence')
        cli.cmd_scrape(topic, args.max_results)
    elif args.command == 'update':
        cli.cmd_update()
    elif args.command == 'push':
        cli.cmd_push()
    elif args.command == 'all':
        topic = args.topic or cli.config.get('topic', 'Artificial Intelligence')
        cli.cmd_all(topic, args.max_results, skip_push=args.no_push)
    elif args.command == 'status':
        cli.cmd_status()
    elif args.command == 'schedule':
        cli.cmd_schedule(time=args.time)


if __name__ == "__main__":
    main()

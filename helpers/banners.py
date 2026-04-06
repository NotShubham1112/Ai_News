"""
Enhanced ASCII Art Banners for Cosmic CoWork AI
"""

from rich.console import Console
from rich.text import Text

console = Console()


def print_ai_news_banner():
    """Print the main AI News banner"""
    banner = """
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║     █████╗ ██╗   ██╗    ███╗   ██╗███████╗██╗    ██╗███████╗                ║
║    ██╔══██╗██║   ██║    ████╗  ██║██╔════╝██║    ██║██╔════╝                ║
║    ███████║██║   ██║    ██╔██╗ ██║█████╗  ██║ █╗ ██║███████╗                ║
║    ██╔══██║██║   ██║    ██║╚██╗██║██╔══╝  ██║███╗██║╚════██║                ║
║    ██║  ██║╚██████╔╝    ██║ ╚████║███████╗╚███╔███╔╝███████║                ║
║    ╚═╝  ╚═╝ ╚═════╝     ╚═╝  ╚═══╝╚══════╝ ╚══╝╚══╝ ╚══════╝                ║
║                                                                              ║
║                     🤖 LIVE AI NEWS AGGREGATOR 📰                            ║
║                   Auto-Updated • AI-Powered • Open-Source                    ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
    """
    console.print(banner, style="bold cyan")


def print_cosmic_banner():
    """Print the Cosmic CLI banner"""
    banner = """
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║   ██████╗ ██████╗ ███████╗███╗   ███╗██╗ ██████╗                            ║
║  ██╔════╝██╔═══██╗██╔════╝████╗ ████║██║██╔════╝                            ║
║  ██║     ██║   ██║█████╗  ██╔████╔██║██║██║                                 ║
║  ██║     ██║   ██║██╔══╝  ██║╚██╔╝██║██║██║                                 ║
║  ╚██████╗╚██████╔╝███████╗██║ ╚═╝ ██║██║╚██████╗                            ║
║   ╚═════╝ ╚═════╝ ╚══════╝╚═╝     ╚═╝╚═╝ ╚═════╝                            ║
║                                                                              ║
║           🚀 COWORK AI - Research & News Automation 🚀                      ║
║              Scrape • Analyze • Generate • Deploy                            ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
    """
    console.print(banner, style="bold magenta")


def print_pipeline_header(topic: str, mode: str):
    """Print a pipeline mode header"""
    headers = {
        "scrape": "🔍 SCRAPE MODE - Extract Articles",
        "analyze": "🧠 ANALYZE MODE - AI Processing",
        "generate": "📝 GENERATE MODE - Create Markdown",
        "commit": "📦 COMMIT MODE - Git Operations",
        "all": "🌌 FULL PIPELINE - Complete Automation"
    }
    
    header = headers.get(mode, f"⚡ {mode.upper()} MODE")
    
    line = "═" * 80
    console.print(f"\n{line}", style="bold cyan")
    console.print(f"{header}", style="bold cyan")
    if topic:
        console.print(f"Topic: {topic}", style="yellow")
    console.print(f"{line}\n", style="bold cyan")


def print_article_header(title: str, source: str):
    """Print article header"""
    console.print(f"\n📄 {title}", style="bold green")
    console.print(f"   Source: {source}", style="dim yellow")
    console.print("   " + "─" * 70, style="dim")


def print_success_banner(stats: dict):
    """Print success completion banner"""
    banner = f"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║                        ✨ PIPELINE COMPLETED ✨                              ║
║                                                                              ║
║  ✅ Topic: {stats.get('topic', 'N/A'):<55}║
║  ✅ Articles: {stats.get('articles', 0):<54}║
║  ✅ Duration: {stats.get('duration', 'N/A'):<54}║
║  ✅ Files Generated: {stats.get('files', 0):<48}║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
    """
    console.print(banner, style="bold green")


def print_ventures_banner():
    """Print the VENTURES ASCII art (as reference)"""
    banner = """
██╗   ██╗███████╗███╗   ██╗████████╗██╗   ██╗██████╗ ███████╗███████╗
██║   ██║██╔════╝████╗  ██║╚══██╔══╝██║   ██║██╔══██╗██╔════╝██╔════╝
██║   ██║█████╗  ██╔██╗ ██║   ██║   ██║   ██║██████╔╝█████╗  ███████╗
╚██╗ ██╔╝██╔══╝  ██║╚██╗██║   ██║   ██║   ██║██╔══██╗██╔══╝  ╚════██║
 ╚████╔╝ ███████╗██║ ╚████║   ██║   ╚██████╔╝██║  ██║███████╗███████║
  ╚═══╝  ╚══════╝╚═╝  ╚═══╝   ╚═╝    ╚═════╝ ╚═╝  ╚═╝╚══════╝╚══════╝
    """
    console.print(banner, style="bold cyan")

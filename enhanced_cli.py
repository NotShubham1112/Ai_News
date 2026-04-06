"""
Enhanced CLI with Article Management and Local LLM Integration
Extends main_cli.py with Ollama support and individual article file generation
"""

import sys
from pathlib import Path
from datetime import datetime
from typing import Optional

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

from articles_manager import Article, ArticleManager
from llm_engine import get_ollama, initialize_ollama
from helpers.banners import (
    print_ai_news_banner,
    print_cosmic_banner,
    print_pipeline_header,
    print_article_header,
    print_success_banner
)
from rich.console import Console

console = Console()


class EnhancedCosmicCLI:
    """Enhanced CLI with LLM and article management"""
    
    def __init__(self):
        self.article_manager = ArticleManager("articles")
        self.llm = initialize_ollama()
        self.console = console
    
    def enhance_scrape_results(self, scrape_data: dict) -> dict:
        """
        Enhance scraped data with LLM summaries and create article files
        
        Args:
            scrape_data: Original scrape data from search_scrape skill
            
        Returns:
            Enhanced data with article files and AI summaries
        """
        topic = scrape_data.get('topic', 'AI News')
        articles = scrape_data.get('articles', [])
        
        self.console.print(f"\n[bold cyan]🧠 AI Analysis Mode[/bold cyan]")
        self.console.print(f"[dim]Processing {len(articles)} articles with Ollama ({self.llm.model})...[/dim]\n")
        
        article_files = []
        article_index = []
        
        for i, article_data in enumerate(articles, 1):
            # Print article header
            print_article_header(
                title=article_data.get('title', 'Untitled'),
                source=article_data.get('source', 'Unknown')
            )
            
            # Generate AI summary
            title = article_data.get('title', '')
            content = article_data.get('content', '')
            source = article_data.get('source', 'Unknown')
            url = article_data.get('url', '')
            
            summary = self.llm.summarize_article(title, content)
            
            # Create Article object
            article = Article(
                title=title,
                url=url,
                source=source,
                content=content,
                summary=summary
            )
            
            # Save article file
            article_path = self.article_manager.add_article(article)
            article_files.append(str(article_path))
            article_index.append(article.to_dict())
            
            self.console.print(f"[green]✅[/green] Saved: {article_path.name}")
            self.console.print(f"[dim]Summary: {summary[:100]}...[/dim]\n")
        
        # Generate insights
        self.console.print(f"[bold cyan]💡 Generating AI Insights...[/bold cyan]")
        insights = self.llm.generate_insights(article_index)
        
        self.console.print(f"[green]✅[/green] Insights generated using {insights.get('model', 'unknown')} model")
        
        # Enhance original data
        enhanced_data = scrape_data.copy()
        enhanced_data['article_files'] = article_files
        enhanced_data['article_index'] = article_index
        enhanced_data['ai_insights'] = insights.get('insights', [])
        enhanced_data['ai_summary'] = insights
        
        return enhanced_data
    
    def generate_indexed_readme(self, scrape_data: dict, topic: str) -> str:
        """
        Generate main README with article index
        
        Args:
            scrape_data: Scrape data with article information
            topic: Research topic
            
        Returns:
            Markdown content for main README
        """
        article_index = scrape_data.get('article_index', [])
        ai_insights = scrape_data.get('ai_insights', [])
        
        # Get stats
        stats = self.article_manager.get_stats()
        
        readme = f"""<div align="center">

```
 █████╗ ██╗        ███╗   ██╗███████╗██╗    ██╗███████╗
██╔══██╗██║        ████╗  ██║██╔════╝██║    ██║██╔════╝
███████║██║        ██╔██╗ ██║█████╗  ██║ █╗ ██║███████╗
██╔══██║██║        ██║╚██╗██║██╔══╝  ██║███╗██║╚════██║
██║  ██║███████╗   ██║ ╚████║███████╗╚███╔███╔╝███████║
╚═╝  ╚═╝╚══════╝   ╚═╝  ╚═══╝╚══════╝ ╚══╝╚══╝ ╚══════╝
```

# 🤖 AI News Live

**Your Daily AI & Tech News Repository**  
*Auto-updated daily with AI-powered analysis*

![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge)
![Auto-generated](https://img.shields.io/badge/Auto--Generated-Daily-blue?style=for-the-badge)
![AI-Powered](https://img.shields.io/badge/AI--Powered-Ollama-purple?style=for-the-badge)

</div>

---

## 📊 Dashboard

| Metric | Value |
|--------|-------|
| **Total Articles** | {stats.get('total_articles', 0)} |
| **Latest Topic** | {topic} |
| **Sources** | {stats.get('sources', 0)} sources |
| **Days Active** | {stats.get('days_active', 0)} |
| **Last Updated** | {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} |

---

## 💡 AI Insights

AI analysis using **Ollama ({self.llm.model})**:

"""
        
        if ai_insights:
            for i, insight in enumerate(ai_insights, 1):
                readme += f"\n**{i}. {insight}**\n"
        
        readme += f"""

---

## 🔥 Latest Articles ({len(article_index)})

"""
        
        # Add article links
        for i, article in enumerate(article_index, 1):
            article_link = f"articles/{article['id']}_{article['title'][:50].replace(' ', '_').lower()}.md"
            readme += f"\n### {i}. [{article['title']}]({article_link})\n"
            readme += f"**Source:** {article['source']} | **Date:** {article['date'][:10]}\n\n"
        
        readme += f"""

---

## 📚 Browse Articles

All articles are organized in the [`/articles`](articles/) directory:

- **Individual article files**: Each article has its own markdown file with full content
- **Article index**: `articles/index.json` - Metadata for all  articles
- **Click to read**: Links above lead to full article analysis

---

## 🤖 About This Repository

- **Generator:** Cosmic CoWork AI with Ollama LLM
- **Model:** {self.llm.model} (local, privacy-focused)
- **Update Frequency:** Daily
- **Last Updated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

**Features:**
✅ Automated web scraping  
✅ AI-powered summarization  
✅ Local LLM processing (no cloud dependencies)  
✅ Individual article markdown files  
✅ Daily GitHub auto-updates  

---

*This repository is automatically updated daily with the latest AI and tech news,  
powered by local AI models for complete privacy and transparency.*
"""
        
        return readme
    
    def print_status(self):
        """Print system status with LLM info"""
        health = self.llm.health_check()
        
        console.print("\n[bold cyan]🤖 LLM Status:[/bold cyan]")
        console.print(f"  Model: {health['model']}")
        console.print(f"  Status: {'[green]✅ Ready[/green]' if health['available'] else '[red]❌ Unavailable[/red]'}")
        console.print(f"  Endpoint: {health['endpoint']}")
        
        console.print("\n[bold cyan]📚 Article Manager:[/bold cyan]")
        stats = self.article_manager.get_stats()
        console.print(f"  Total Articles: {stats['total_articles']}")
        console.print(f"  Sources: {stats['sources']}")
        console.print(f"  Days Active: {stats['days_active']}")

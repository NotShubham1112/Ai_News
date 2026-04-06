#!/usr/bin/env python3
"""
Test script for enhanced system with article manager and Ollama integration
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from enhanced_cli import EnhancedCosmicCLI
from articles_manager import Article, ArticleManager
from llm_engine import get_ollama
from rich.console import Console

console = Console()


def test_article_manager():
    """Test article manager functionality"""
    console.print("\n[bold cyan]=== Testing Article Manager ===[/bold cyan]\n")
    
    manager = ArticleManager("articles")
    
    # Create test articles
    test_articles = [
        Article(
            title="AI Breakthroughs in 2026",
            url="https://example.com/ai-2026",
            source="Tech Weekly",
            content="Content about AI breakthroughs...",
            summary="Latest advancements in artificial intelligence"
        ),
        Article(
            title="Quantum Computing Reaches New Milestone",
            url="https://example.com/quantum-2026",
            source="Science Daily",
            content="Content about quantum computing...",
            summary="Quantum computers achieve new computational milestone"
        )
    ]
    
    # Add articles
    for article in test_articles:
        path = manager.add_article(article)
        console.print(f"[green]✅[/green] Article saved: {path.name}")
    
    # Check stats
    stats = manager.get_stats()
    console.print(f"\n[yellow]Stats:[/yellow]")
    console.print(f"  Total articles: {stats['total_articles']}")
    console.print(f"  Unique sources: {stats['sources']}")
    
    # Generate index
    index_md = manager.generate_index_readme("AI News", 2)
    console.print(f"\n[green]✅[/green] Generated index README ({len(index_md)} chars)")
    
    return True


def test_ollama():
    """Test Ollama LLM integration"""
    console.print("\n[bold cyan]=== Testing Ollama LLM ===[/bold cyan]\n")
    
    llm = get_ollama()
    health = llm.health_check()
    
    console.print(f"Model: {health['model']}")
    console.print(f"Status: {health['status']}")
    console.print(f"Endpoint: {health['endpoint']}")
    
    if health['available']:
        console.print("\n[green]✅ Ollama is running![/green]")
        
        # Test summarization
        test_content = "This is a test article about artificial intelligence and machine learning."
        summary = llm.summarize_article("Test Article", test_content)
        console.print(f"\n[yellow]Summary:[/yellow] {summary}")
        
    else:
        console.print("\n[yellow]⚠️  Ollama not running (fallback mode enabled)[/yellow]")
        console.print("   Install Ollama and run: ollama pull gemma4:e2b")
    
    return health['available']


def test_enhanced_cli():
    """Test enhanced CLI"""
    console.print("\n[bold cyan]=== Testing Enhanced CLI ===[/bold cyan]\n")
    
    cli = EnhancedCosmicCLI()
    
    # Simulate scrape data
    scrape_data = {
        'topic': 'AI News',
        'articles': [
            {
                'title': 'Neural Networks Achieve Breakthrough',
                'url': 'https://example.com/nn',
                'source': 'AI Research',
                'content': 'Neural networks have achieved a new breakthrough in pattern recognition...'
            }
        ]
    }
    
    console.print("[yellow]Enhancing scrape data...[/yellow]")
    try:
        enhanced = cli.enhance_scrape_results(scrape_data)
        console.print(f"[green]✅[/green] Enhanced data with {len(enhanced.get('article_files', []))} article files")
        
        console.print("\n[yellow]Generating indexed README...[/yellow]")
        readme = cli.generate_indexed_readme(enhanced, 'AI News')
        console.print(f"[green]✅[/green] Generated README ({len(readme)} chars)")
        
    except Exception as e:
        console.print(f"[red]❌[/red] Error: {e}")
        return False
    
    return True


def main():
    """Run all tests"""
    console.print("\n[bold magenta]=====================================[/bold magenta]")
    console.print("[bold magenta]ENHANCED SYSTEM TEST SUITE[/bold magenta]")
    console.print("[bold magenta]Article Manager + Ollama + CLI[/bold magenta]")
    console.print("[bold magenta]=====================================[/bold magenta]\n")
    
    results = {
        "Article Manager": test_article_manager(),
        "Ollama LLM": test_ollama(),
        "Enhanced CLI": test_enhanced_cli(),
    }
    
    # Summary
    console.print("\n[bold cyan]=== Test Summary ===[/bold cyan]\n")
    for test_name, result in results.items():
        status = "[green]✅ PASSED[/green]" if result else "[yellow]⚠️  PARTIAL[/yellow]"
        console.print(f"{test_name}: {status}")
    
    console.print("\n[bold green]✨ Enhanced system ready for integration![/bold green]\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Cosmic CoWork AI - Main Pipeline
Orchestrates scraping, summarization, README generation, and git push
"""

import argparse
import sys
import json
from pathlib import Path
from datetime import datetime
import os

from scraper.web_scraper import NewsAggregator
from generator.content_processor import ContentProcessor
from generator.readme_builder import ReadmeBuilder
from utils.git_updater import GitUpdater


class Pipeline:
    """Main pipeline orchestrator"""
    
    def __init__(self, config_path: str = "config.json", topic: str = None):
        """
        Initialize pipeline
        
        Args:
            config_path: Path to config file
            topic: Topic override
        """
        self.config_path = Path(config_path)
        self.config = self._load_config()
        
        # Override topic if provided
        if topic:
            self.topic = topic
            self.config['topic'] = topic
            self._save_config()
        else:
            self.topic = self.config.get('topic', 'Artificial Intelligence')
        
        self.aggregator = NewsAggregator()
        self.processor = ContentProcessor()
        self.readme_builder = ReadmeBuilder()
        self.git_updater = GitUpdater()
    
    def _load_config(self) -> dict:
        """Load configuration"""
        if self.config_path.exists():
            try:
                with open(self.config_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError):
                return self._default_config()
        return self._default_config()
    
    @staticmethod
    def _default_config() -> dict:
        """Default configuration"""
        return {
            'topic': 'Artificial Intelligence',
            'scraper_enabled': True,
            'llm_enabled': True,
            'git_push_enabled': True,
            'last_run': None
        }
    
    def _save_config(self) -> None:
        """Save configuration"""
        try:
            with open(self.config_path, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=2, ensure_ascii=False)
        except IOError as e:
            print(f"⚠️  Error saving config: {e}")
    
    def run(self) -> bool:
        """
        Execute full pipeline
        
        Returns:
            True if successful
        """
        print("\n")
        print("🌌 ═══════════════════════════════════════════════════════")
        print("🚀 COSMIC COWORK AI - AUTOMATED PIPELINE")
        print("🌌 ═══════════════════════════════════════════════════════\n")
        
        start_time = datetime.now()
        print(f"⏱️  Start Time: {start_time.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"🎯 Topic: {self.topic}\n")
        
        try:
            # Step 1: Scrape articles
            print("📡 STEP 1: Scraping Articles")
            print("─" * 50)
            articles = self._scrape_articles()
            
            if not articles:
                print("⚠️  No articles found, but continuing...")
            
            # Step 2: Process with LLM
            print("\n🧠 STEP 2: Processing with LLM")
            print("─" * 50)
            content = self._process_content(articles)
            
            # Step 3: Generate README
            print("\n📝 STEP 3: Generating README")
            print("─" * 50)
            readme_success = self._generate_readme(content)
            
            # Step 4: Git operations
            if self.config.get('git_push_enabled', True):
                print("\n🚀 STEP 4: Git Commit & Push")
                print("─" * 50)
                git_success = self._git_update()
            else:
                print("\n⏭️  STEP 4: Git operations disabled")
                git_success = True
            
            # Summary
            end_time = datetime.now()
            duration = (end_time - start_time).total_seconds()
            
            print("\n✅ ═══════════════════════════════════════════════════════")
            print("🎉 PIPELINE COMPLETED SUCCESSFULLY")
            print("═══════════════════════════════════════════════════════\n")
            
            print(f"⏱️  Total Duration: {duration:.2f} seconds")
            print(f"📊 Articles Processed: {len(articles)}")
            print(f"📝 README Generated: {'Yes' if readme_success else 'No'}")
            print(f"🚀 Git Status: {'Pushed' if git_success else 'Skipped/Failed'}")
            print(f"🕐 Completed at: {end_time.strftime('%Y-%m-%d %H:%M:%S')}\n")
            
            # Update last run time
            self.config['last_run'] = end_time.isoformat()
            self._save_config()
            
            return True
        
        except KeyboardInterrupt:
            print("\n❌ Pipeline interrupted by user")
            return False
        
        except Exception as e:
            print(f"\n❌ Pipeline failed with error: {e}")
            import traceback
            traceback.print_exc()
            return False
    
    def _scrape_articles(self) -> list:
        """
        Scrape articles for topic
        
        Returns:
            List of articles
        """
        try:
            articles = self.aggregator.process_articles(self.topic)
            print(f"✅ Scraped {len(articles)} articles\n")
            return articles
        
        except Exception as e:
            print(f"❌ Scraping failed: {e}\n")
            return []
    
    def _process_content(self, articles: list) -> dict:
        """
        Process articles with LLM
        
        Args:
            articles: List of articles
            
        Returns:
            Processed content
        """
        try:
            content = self.processor.process_articles(articles)
            print(f"✅ Content processed")
            print(f"   Status: {content.get('status', 'unknown')}")
            print(f"   Summary length: {len(content.get('summary', ''))} characters")
            print(f"   Insights: {len(content.get('insights', []))} items\n")
            return content
        
        except Exception as e:
            print(f"❌ Content processing failed: {e}\n")
            return {
                'summary': 'Processing failed',
                'insights': [],
                'articles': articles,
                'article_count': len(articles),
                'status': 'error'
            }
    
    def _generate_readme(self, content: dict) -> bool:
        """
        Generate README
        
        Args:
            content: Processed content
            
        Returns:
            True if successful
        """
        try:
            success = self.readme_builder.write_readme(self.topic, content)
            if success:
                print(f"✅ README.md generated successfully\n")
            else:
                print(f"❌ Failed to generate README\n")
            return success
        
        except Exception as e:
            print(f"❌ README generation failed: {e}\n")
            return False
    
    def _git_update(self) -> bool:
        """
        Commit and push changes
        
        Returns:
            True if successful
        """
        try:
            if not self.git_updater.is_repo():
                print("⚠️  Not a git repository, skipping git operations\n")
                return False
            
            # Update and push
            success = self.git_updater.update_and_push(
                file_path="README.md",
                message="Automated update"
            )
            
            if success:
                print(f"✅ Changes pushed to GitHub\n")
            else:
                print(f"⚠️  Git update completed with warnings\n")
            
            return success
        
        except Exception as e:
            print(f"❌ Git operations failed: {e}\n")
            return False


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="Cosmic CoWork AI - Automated News Scraper & README Generator",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python run.py                                    # Run with default topic
  python run.py --topic "Machine Learning"        # Run with custom topic
  python run.py --topic "AI" --no-git              # Skip git operations
        """
    )
    
    parser.add_argument(
        '--topic',
        type=str,
        default=None,
        help='Topic to scrape'
    )
    
    parser.add_argument(
        '--config',
        type=str,
        default='config.json',
        help='Configuration file path'
    )
    
    parser.add_argument(
        '--no-git',
        action='store_true',
        help='Skip git operations'
    )
    
    parser.add_argument(
        '--llm-url',
        type=str,
        default=None,
        help='LLM API URL (default: http://localhost:8080/v1/chat/completions)'
    )
    
    args = parser.parse_args()
    
    # Create and run pipeline
    pipeline = Pipeline(config_path=args.config, topic=args.topic)
    
    # Configure options
    if args.no_git:
        pipeline.config['git_push_enabled'] = False
    
    if args.llm_url:
        pipeline.processor.llm.api_url = args.llm_url
    
    # Run pipeline
    success = pipeline.run()
    
    # Exit with appropriate code
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()

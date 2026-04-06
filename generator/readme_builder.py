"""
README Builder Module
Generates and updates README.md with article summaries and insights
"""

from datetime import datetime
from typing import List, Dict, Optional
from pathlib import Path


class ReadmeBuilder:
    """Builds and updates README.md file"""
    
    def __init__(self, readme_path: str = "README.md", output_dir: str = "."):
        """
        Initialize README builder
        
        Args:
            readme_path: Path to README.md file
            output_dir: Output directory
        """
        self.readme_path = Path(output_dir) / readme_path
        self.output_dir = Path(output_dir)
    
    def build_readme(self, topic: str, content: Dict[str, any]) -> str:
        """
        Build README content
        
        Args:
            topic: Topic for README
            content: Processed content with summary and articles
            
        Returns:
            README content string
        """
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        readme_parts = []
        
        # Header
        readme_parts.append("# 🌌 Cosmic CoWork AI - News & Insights Generator\n")
        readme_parts.append(f"## Topic: **{topic}**\n")
        readme_parts.append(f"> Last Updated: `{timestamp}`\n")
        readme_parts.append(f"> Source: Automated news scraper with LLM summaries\n\n")
        
        # Summary Section
        readme_parts.append("## 📋 Summary\n")
        summary = content.get('summary', 'No summary available.')
        readme_parts.append(f"{summary}\n\n")
        
        # Insights Section
        insights = content.get('insights', [])
        if insights:
            readme_parts.append("## 💡 Key Insights\n")
            for i, insight in enumerate(insights, 1):
                readme_parts.append(f"{i}. {insight}\n")
            readme_parts.append("\n")
        
        # Articles Section
        articles = content.get('articles', [])
        if articles:
            readme_parts.append("## 📰 Latest Articles\n\n")
            for idx, article in enumerate(articles, 1):
                title = article.get('title', 'Untitled')
                link = article.get('link', '#')
                readme_parts.append(f"{idx}. [{title}]({link})\n")
            readme_parts.append("\n")
        
        # Statistics
        readme_parts.append("## 📊 Statistics\n")
        readme_parts.append(f"- **Articles Processed**: {content.get('article_count', 0)}\n")
        readme_parts.append(f"- **LLM Status**: {content.get('status', 'unknown')}\n")
        readme_parts.append(f"- **Generation Time**: {timestamp}\n\n")
        
        # Footer
        readme_parts.append("---\n")
        readme_parts.append("*Generated automatically by Cosmic CoWork AI*\n")
        readme_parts.append("🚀 Keep exploring, stay updated! 🌌\n")
        
        return "".join(readme_parts)
    
    def write_readme(self, topic: str, content: Dict[str, any]) -> bool:
        """
        Write README to file
        
        Args:
            topic: Topic for README
            content: Processed content
            
        Returns:
            True if successful
        """
        try:
            readme_content = self.build_readme(topic, content)
            
            self.output_dir.mkdir(parents=True, exist_ok=True)
            
            with open(self.readme_path, 'w', encoding='utf-8') as f:
                f.write(readme_content)
            
            print(f"✅ README written to {self.readme_path}")
            return True
        
        except IOError as e:
            print(f"❌ Error writing README: {e}")
            return False
        
        except Exception as e:
            print(f"❌ Unexpected error: {e}")
            return False
    
    def get_last_summary(self) -> Optional[str]:
        """
        Get summary from last generated README
        
        Returns:
            Last summary or None
        """
        try:
            if self.readme_path.exists():
                with open(self.readme_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Extract summary section
                if "## 📋 Summary" in content:
                    parts = content.split("## 📋 Summary")[1].split("##")
                    return parts[0].strip()
            
            return "No previous README found"
        
        except Exception as e:
            print(f"Error reading README: {e}")
            return None


class MarkdownFormatter:
    """Utility for formatting Markdown content"""
    
    @staticmethod
    def create_heading(text: str, level: int = 1) -> str:
        """Create markdown heading"""
        return "#" * level + f" {text}\n"
    
    @staticmethod
    def create_list_item(text: str, level: int = 0) -> str:
        """Create markdown list item"""
        indent = "  " * level
        return f"{indent}- {text}\n"
    
    @staticmethod
    def create_link(text: str, url: str) -> str:
        """Create markdown link"""
        return f"[{text}]({url})"
    
    @staticmethod
    def create_code_block(code: str, language: str = "") -> str:
        """Create markdown code block"""
        return f"```{language}\n{code}\n```\n"
    
    @staticmethod
    def create_table(headers: List[str], rows: List[List[str]]) -> str:
        """Create markdown table"""
        table = "| " + " | ".join(headers) + " |\n"
        table += "| " + " | ".join(["-" * len(h) for h in headers]) + " |\n"
        
        for row in rows:
            table += "| " + " | ".join(row) + " |\n"
        
        return table + "\n"

"""
Web Scraper Module
Scrapes Google News and processes articles for a given topic
"""

import requests
from bs4 import BeautifulSoup
from typing import List, Dict, Optional
import time
from urllib.parse import quote


class GoogleNewsScraper:
    """Scrapes Google News for articles on a given topic"""
    
    BASE_URL = "https://news.google.com/search"
    TIMEOUT = 10
    MAX_ARTICLES = 10
    
    # User agent to avoid blocking
    HEADERS = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
                      '(KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    
    def __init__(self, timeout: int = TIMEOUT, max_articles: int = MAX_ARTICLES):
        """
        Initialize scraper
        
        Args:
            timeout: Request timeout in seconds
            max_articles: Maximum articles to fetch
        """
        self.timeout = timeout
        self.max_articles = max_articles
    
    def scrape_topic(self, topic: str) -> List[Dict[str, str]]:
        """
        Scrape articles for a given topic
        
        Args:
            topic: Topic to search for
            
        Returns:
            List of article dictionaries with title and link
        """
        articles = []
        
        try:
            # Build search URL
            search_url = f"{self.BASE_URL}?q={quote(topic)}"
            
            print(f"📡 Fetching articles for: {topic}")
            print(f"🔗 URL: {search_url}")
            
            # Fetch page
            response = requests.get(
                search_url,
                headers=self.HEADERS,
                timeout=self.timeout
            )
            response.raise_for_status()
            
            # Parse HTML
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Find article containers
            article_items = soup.find_all('article', limit=self.max_articles)
            
            if not article_items:
                # Fallback: try alternative selectors
                article_items = soup.find_all('div', {'data-article-id': True}, limit=self.max_articles)
            
            print(f"✨ Found {len(article_items)} articles")
            
            for idx, article in enumerate(article_items, 1):
                try:
                    article_dict = self._parse_article(article)
                    if article_dict and article_dict['title'] and article_dict['link']:
                        articles.append(article_dict)
                        print(f"  {idx}. {article_dict['title'][:60]}...")
                
                except Exception as e:
                    print(f"  ⚠️  Error parsing article {idx}: {str(e)}")
                    continue
            
            print(f"✅ Successfully scraped {len(articles)} articles")
            
        except requests.exceptions.ConnectionError:
            print("❌ Connection error: Unable to reach Google News")
            print("💡 Tip: Ensure you have internet connection and are not behind a firewall")
        
        except requests.exceptions.Timeout:
            print(f"❌ Timeout: Request exceeded {self.timeout} seconds")
        
        except requests.exceptions.HTTPError as e:
            print(f"❌ HTTP Error: {e.response.status_code}")
        
        except Exception as e:
            print(f"❌ Error scraping articles: {str(e)}")
        
        return articles
    
    @staticmethod
    def _parse_article(article_element) -> Optional[Dict[str, str]]:
        """
        Parse individual article element
        
        Args:
            article_element: BeautifulSoup article element
            
        Returns:
            Dictionary with article data or None
        """
        try:
            # Try to find title
            title_elem = article_element.find('h3')
            if not title_elem:
                title_elem = article_element.find('p')
            
            # Try to find link
            link_elem = article_element.find('a')
            
            if title_elem and link_elem:
                title = title_elem.get_text(strip=True)
                link = link_elem.get('href', '')
                
                # Ensure link is absolute
                if link.startswith('/'):
                    link = f"https://news.google.com{link}"
                elif not link.startswith('http'):
                    link = f"https://news.google.com{link}"
                
                return {
                    "title": title,
                    "link": link
                }
        
        except Exception as e:
            print(f"Parse error: {str(e)}")
        
        return None


class NewsAggregator:
    """Aggregates news from multiple sources"""
    
    def __init__(self):
        """Initialize aggregator"""
        self.scraper = GoogleNewsScraper()
    
    def fetch_articles(self, topic: str) -> List[Dict[str, str]]:
        """
        Fetch articles for a topic
        
        Args:
            topic: Topic to search
            
        Returns:
            List of articles
        """
        return self.scraper.scrape_topic(topic)
    
    def deduplicate_articles(self, articles: List[Dict[str, str]]) -> List[Dict[str, str]]:
        """
        Remove duplicate articles
        
        Args:
            articles: List of articles
            
        Returns:
            Deduplicated list
        """
        seen = set()
        unique = []
        
        for article in articles:
            article_key = article['title'].lower().strip()
            if article_key not in seen:
                seen.add(article_key)
                unique.append(article)
        
        return unique
    
    def process_articles(self, topic: str) -> List[Dict[str, str]]:
        """
        Complete processing pipeline for articles
        
        Args:
            topic: Topic to search
            
        Returns:
            Processed and deduplicated articles
        """
        articles = self.fetch_articles(topic)
        articles = self.deduplicate_articles(articles)
        return articles

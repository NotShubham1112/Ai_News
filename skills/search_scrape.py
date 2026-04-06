"""
Skill 1: SearchAndScrape
Searches web and scrapes articles using MCP servers
"""

from typing import List, Dict, Optional
import requests
from urllib.parse import quote
from bs4 import BeautifulSoup
import time

from .base import BaseSkill, SkillResult


class SearchAndScrapeSkill(BaseSkill):
    """
    SearchAndScrape Skill

    Accepts user topic, uses web-search and browser MCP servers,
    scrapes top URLs and returns structured, cleaned data.
    """

    def __init__(self, console=None):
        super().__init__(console)
        self.skill_name = "SearchAndScrape"
        self.version = "2.0.0"
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
                          '(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
        }

    def execute(self, topic: str, max_results: int = 10, **kwargs) -> SkillResult:
        """
        Execute search and scrape for a topic

        Args:
            topic: Search topic/query
            max_results: Maximum articles to fetch

        Returns:
            SkillResult with structured data
        """
        self.log_info(f"Starting search for: {topic}")

        try:
            # Step 1: Search for URLs
            self.log("🔍 Searching web sources...", "bright_cyan")
            search_results = self._search_web(topic, max_results)

            if not search_results:
                return SkillResult(
                    success=False,
                    error="No search results found"
                )

            self.log_success(f"Found {len(search_results)} potential sources")

            # Step 2: Scrape content from URLs
            self.log("📡 Scraping article content...", "bright_cyan")
            articles = self._scrape_articles(search_results)

            if not articles:
                return SkillResult(
                    success=False,
                    error="Failed to scrape any articles"
                )

            self.log_success(f"Successfully scraped {len(articles)} articles")

            # Step 3: Extract keywords and structure data
            structured_data = self._structure_data(topic, articles)

            return SkillResult(
                success=True,
                data=structured_data,
                message=f"Scraped {len(articles)} articles about '{topic}'"
            )

        except Exception as e:
            self.log_error(f"Search failed: {str(e)}")
            return SkillResult(
                success=False,
                error=str(e)
            )

    def _search_web(self, topic: str, max_results: int) -> List[Dict[str, str]]:
        """
        Search web for articles using Google News

        Args:
            topic: Search query
            max_results: Max results to return

        Returns:
            List of search results with title and URL
        """
        results = []

        try:
            # Use Google News RSS for reliable results
            search_url = f"https://news.google.com/rss/search?q={quote(topic)}"

            response = requests.get(
                search_url,
                headers=self.headers,
                timeout=15
            )
            response.raise_for_status()

            # Parse RSS feed
            soup = BeautifulSoup(response.content, 'xml')
            items = soup.find_all('item', limit=max_results)

            for item in items:
                title = item.find('title')
                link = item.find('link')

                if title and link:
                    results.append({
                        'title': title.text,
                        'url': link.text,
                        'source': item.find('source', {}).text if item.find('source') else 'Unknown'
                    })

            # Fallback to direct scraping if RSS fails
            if not results:
                results = self._fallback_search(topic, max_results)

        except Exception as e:
            self.log_warning(f"RSS search failed, using fallback: {e}")
            results = self._fallback_search(topic, max_results)

        return results[:max_results]

    def _fallback_search(self, topic: str, max_results: int) -> List[Dict[str, str]]:
        """Fallback search using HTML parsing"""
        results = []

        try:
            search_url = f"https://news.google.com/search?q={quote(topic)}"

            response = requests.get(
                search_url,
                headers=self.headers,
                timeout=15
            )
            response.raise_for_status()

            soup = BeautifulSoup(response.content, 'html.parser')

            # Find article containers
            articles = soup.find_all('article', limit=max_results)

            for article in articles:
                title_elem = article.find('h3')
                link_elem = article.find('a')

                if title_elem and link_elem:
                    title = title_elem.get_text(strip=True)
                    link = link_elem.get('href', '')

                    # Convert relative URLs to absolute
                    if link.startswith('./'):
                        link = f"https://news.google.com{link[1:]}"
                    elif link.startswith('/'):
                        link = f"https://news.google.com{link}"

                    results.append({
                        'title': title,
                        'url': link,
                        'source': 'Google News'
                    })

        except Exception as e:
            self.log_error(f"Fallback search failed: {e}")

        return results

    def _scrape_articles(self, search_results: List[Dict]) -> List[Dict]:
        """
        Scrape content from article URLs

        Args:
            search_results: List of search results

        Returns:
            List of articles with full content
        """
        articles = []

        for idx, result in enumerate(search_results, 1):
            try:
                self.log(f"  [{idx}/{len(search_results)}] Scraping: {result['title'][:50]}...", "bright_magenta")

                # Skip if URL is not valid
                if not result['url'].startswith('http'):
                    continue

                # Add delay to avoid rate limiting
                time.sleep(0.5)

                response = requests.get(
                    result['url'],
                    headers=self.headers,
                    timeout=10,
                    allow_redirects=True
                )
                response.raise_for_status()

                soup = BeautifulSoup(response.content, 'html.parser')

                # Extract article content
                content = self._extract_article_content(soup)

                # Extract important data points
                data_points = self._extract_data_points(soup)

                article = {
                    'title': result['title'],
                    'url': result['url'],
                    'source': result.get('source', 'Unknown'),
                    'content': content,
                    'summary': content[:500] + '...' if len(content) > 500 else content,
                    'data_points': data_points,
                    'scraped_at': time.strftime('%Y-%m-%d %H:%M:%S')
                }

                articles.append(article)

            except Exception as e:
                self.log_warning(f"Failed to scrape article: {str(e)[:50]}")
                continue

        return articles

    def _extract_article_content(self, soup: BeautifulSoup) -> str:
        """Extract main article content from HTML"""
        content = ""

        # Try common article content selectors
        selectors = [
            'article',
            '.article-body',
            '.article-content',
            '.story-body',
            '.post-content',
            'main',
            '[role="main"]',
            '.content',
            '#content',
        ]

        for selector in selectors:
            elements = soup.select(selector)
            if elements:
                for elem in elements:
                    paragraphs = elem.find_all('p')
                    if paragraphs:
                        content = ' '.join(p.get_text(strip=True) for p in paragraphs[:10])
                        if len(content) > 200:
                            return content

        # Fallback: extract all paragraphs
        paragraphs = soup.find_all('p')
        content = ' '.join(p.get_text(strip=True) for p in paragraphs[:15])

        return content[:2000] if content else "Content not available"

    def _extract_data_points(self, soup: BeautifulSoup) -> List[str]:
        """Extract important data points from article"""
        data_points = []

        # Look for dates
        time_elem = soup.find('time')
        if time_elem:
            data_points.append(f"Published: {time_elem.get_text(strip=True)}")

        # Look for author
        author_selectors = ['.author', '.byline', '[rel="author"]', '.writer']
        for selector in author_selectors:
            author = soup.select_one(selector)
            if author:
                data_points.append(f"Author: {author.get_text(strip=True)}")
                break

        return data_points

    def _structure_data(self, topic: str, articles: List[Dict]) -> Dict:
        """
        Structure scraped data for downstream use

        Args:
            topic: Original topic
            articles: List of scraped articles

        Returns:
            Structured data dictionary
        """
        # Extract keywords from titles and content
        all_text = ' '.join([a['title'] + ' ' + a['content'][:200] for a in articles])
        keywords = self._extract_keywords(all_text)

        return {
            'topic': topic,
            'article_count': len(articles),
            'articles': articles,
            'keywords': keywords,
            'sources': list(set(a['source'] for a in articles)),
            'timestamp': time.strftime('%Y-%m-%d %H:%M:%S'),
            'status': 'success'
        }

    def _extract_keywords(self, text: str, top_n: int = 10) -> List[str]:
        """Extract keywords from text"""
        from collections import Counter
        import re

        # Simple keyword extraction
        words = re.findall(r'\b[A-Za-z]{4,}\b', text.lower())

        # Common stop words to filter
        stop_words = {'with', 'from', 'they', 'have', 'this', 'will', 'your', 'that', 'were', 'been', 'their', 'what', 'when', 'where', 'which', 'while', 'about', 'more', 'some', 'only', 'other', 'than', 'them', 'these', 'said', 'each', 'which', 'make', 'time', 'look', 'than', 'them', 'well', 'were', 'them'}

        filtered = [w for w in words if w not in stop_words]

        # Return most common words
        counter = Counter(filtered)
        return [word for word, count in counter.most_common(top_n)]

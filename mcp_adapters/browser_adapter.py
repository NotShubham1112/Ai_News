"""
Browser MCP Adapter
Interface to browser MCP server for web scraping
"""

from typing import Dict, List, Optional
import requests
from bs4 import BeautifulSoup

from .base_adapter import MCPAdapter


class BrowserAdapter(MCPAdapter):
    """
    Adapter for browser MCP server
    Provides web page scraping capabilities
    """

    def __init__(self, config: Dict = None):
        super().__init__('browser', config)
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
                          '(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        }

    def connect(self) -> bool:
        """Simulate connection"""
        self.connected = True
        return True

    def execute(self, tool: str, params: Dict) -> Dict:
        """Execute browser tool"""
        tools = {
            'navigate': self.navigate,
            'scrape': self.scrape,
            'extract_text': self.extract_text,
            'get_title': self.get_title,
        }

        if tool in tools:
            return tools[tool](params)

        return self.format_error(Exception(f"Unknown tool: {tool}"))

    def navigate(self, params: Dict) -> Dict:
        """Navigate to URL and return page content"""
        try:
            url = params.get('url')
            if not url:
                return self.format_error(Exception("URL is required"))

            response = requests.get(
                url,
                headers=self.headers,
                timeout=10
            )
            response.raise_for_status()

            return self.format_success({
                'url': url,
                'status_code': response.status_code,
                'content': response.text,
                'content_type': response.headers.get('content-type', 'unknown')
            })

        except Exception as e:
            return self.format_error(e)

    def scrape(self, params: Dict) -> Dict:
        """Scrape structured data from URL"""
        try:
            url = params.get('url')
            selectors = params.get('selectors', {})

            if not url:
                return self.format_error(Exception("URL is required"))

            response = requests.get(url, headers=self.headers, timeout=10)
            response.raise_for_status()

            soup = BeautifulSoup(response.content, 'html.parser')

            # Extract data using selectors
            result = {
                'url': url,
                'title': soup.title.text if soup.title else 'No title',
                'data': {}
            }

            # Extract by selectors
            if selectors:
                for key, selector in selectors.items():
                    elements = soup.select(selector)
                    result['data'][key] = [
                        elem.get_text(strip=True) for elem in elements
                    ]

            # Extract paragraphs
            paragraphs = soup.find_all('p')
            result['content'] = '\n\n'.join([
                p.get_text(strip=True) for p in paragraphs[:10]
            ])

            # Extract links
            links = soup.find_all('a', href=True)
            result['links'] = [
                {
                    'text': link.get_text(strip=True)[:50],
                    'href': link['href']
                }
                for link in links[:20]
            ]

            return self.format_success(result)

        except Exception as e:
            return self.format_error(e)

    def extract_text(self, params: Dict) -> Dict:
        """Extract clean text from URL"""
        try:
            url = params.get('url')
            if not url:
                return self.format_error(Exception("URL is required"))

            response = requests.get(url, headers=self.headers, timeout=10)
            response.raise_for_status()

            soup = BeautifulSoup(response.content, 'html.parser')

            # Remove script and style elements
            for script in soup(['script', 'style', 'nav', 'footer', 'header']):
                script.decompose()

            # Get text
            text = soup.get_text(separator='\n', strip=True)

            # Clean up
            lines = [line.strip() for line in text.split('\n') if line.strip()]
            clean_text = '\n'.join(lines)

            return self.format_success({
                'url': url,
                'text': clean_text[:5000]  # Limit text
            })

        except Exception as e:
            return self.format_error(e)

    def get_title(self, params: Dict) -> Dict:
        """Get page title"""
        try:
            url = params.get('url')
            if not url:
                return self.format_error(Exception("URL is required"))

            response = requests.head(url, headers=self.headers, timeout=5)

            # For HEAD request, we need to do GET to get title
            if response.status_code < 400:
                response = requests.get(url, headers=self.headers, timeout=5)
                soup = BeautifulSoup(response.content, 'html.parser')
                title = soup.title.text if soup.title else 'No title'
            else:
                title = 'Unavailable'

            return self.format_success({
                'url': url,
                'title': title.strip()
            })

        except Exception as e:
            return self.format_error(e)

"""
Content Processor Module
Processes articles using local LLM (Gemma 4) via e2b or OpenAI-compatible API
"""

import requests
import json
from typing import List, Dict, Optional, Tuple
import time


class LLMProcessor:
    """Processes content using local LLM API"""
    
    # Default local LLM endpoint (e.g., Gemma 4 running on e2b or local server)
    DEFAULT_API_URL = "http://localhost:8080/v1/chat/completions"
    DEFAULT_MODEL = "gemma-7b"
    TIMEOUT = 30
    MAX_RETRIES = 3
    
    def __init__(self, api_url: str = None, model: str = None, api_key: str = None):
        """
        Initialize LLM processor
        
        Args:
            api_url: LLM API endpoint URL
            model: Model name/ID
            api_key: API key (if required)
        """
        self.api_url = api_url or self.DEFAULT_API_URL
        self.model = model or self.DEFAULT_MODEL
        self.api_key = api_key
        self.timeout = self.TIMEOUT
    
    def _make_request(self, prompt: str, max_tokens: int = 500) -> Optional[str]:
        """
        Make request to LLM API
        
        Args:
            prompt: Prompt to send
            max_tokens: Maximum tokens in response
            
        Returns:
            Response text or None
        """
        headers = {
            'Content-Type': 'application/json'
        }
        
        if self.api_key:
            headers['Authorization'] = f'Bearer {self.api_key}'
        
        payload = {
            'model': self.model,
            'messages': [
                {'role': 'system', 'content': 'You are a helpful AI assistant that summarizes news and generates insights.'},
                {'role': 'user', 'content': prompt}
            ],
            'temperature': 0.7,
            'max_tokens': max_tokens
        }
        
        for attempt in range(self.MAX_RETRIES):
            try:
                print(f"📡 Sending request to LLM (attempt {attempt + 1}/{self.MAX_RETRIES})...")
                
                response = requests.post(
                    self.api_url,
                    json=payload,
                    headers=headers,
                    timeout=self.timeout
                )
                
                response.raise_for_status()
                
                data = response.json()
                
                # Extract response
                if 'choices' in data and len(data['choices']) > 0:
                    return data['choices'][0]['message']['content'].strip()
                
                print(f"⚠️  Unexpected response format: {data}")
                return None
            
            except requests.exceptions.ConnectionError:
                print(f"❌ Connection error: Unable to reach LLM at {self.api_url}")
                if attempt < self.MAX_RETRIES - 1:
                    wait_time = 2 ** attempt
                    print(f"⏳ Retrying in {wait_time} seconds...")
                    time.sleep(wait_time)
            
            except requests.exceptions.Timeout:
                print(f"❌ LLM request timeout ({self.timeout}s)")
                if attempt < self.MAX_RETRIES - 1:
                    print(f"⏳ Retrying...")
                    time.sleep(2)
            
            except requests.exceptions.HTTPError as e:
                print(f"❌ HTTP Error: {e.response.status_code}")
                print(f"Response: {e.response.text}")
            
            except json.JSONDecodeError:
                print("❌ Invalid JSON response from LLM")
            
            except Exception as e:
                print(f"❌ Error: {str(e)}")
        
        return None
    
    def summarize_articles(self, articles: List[Dict[str, str]]) -> Dict[str, any]:
        """
        Summarize a list of articles
        
        Args:
            articles: List of articles with title and link
            
        Returns:
            Dictionary with summary and insights
        """
        if not articles:
            return {
                'summary': 'No articles found to summarize.',
                'insights': [],
                'status': 'error'
            }
        
        # Prepare article list for prompt
        article_text = "\n".join([
            f"- {article['title']}"
            for article in articles[:10]  # Limit to 10 articles
        ])
        
        prompt = f"""Based on these news articles about latest technology trends:

{article_text}

Please provide:
1. A brief 5-8 line summary of the main themes
2. Exactly 5 key insights

Format your response as:

SUMMARY:
[Your summary here]

INSIGHTS:
1. [Insight 1]
2. [Insight 2]
3. [Insight 3]
4. [Insight 4]
5. [Insight 5]"""
        
        print("📝 Summarizing articles with LLM...")
        response = self._make_request(prompt, max_tokens=600)
        
        if response:
            parsed = self._parse_response(response)
            return parsed
        
        return {
            'summary': self._generate_fallback_summary(articles),
            'insights': self._generate_fallback_insights(articles),
            'status': 'fallback'
        }
    
    @staticmethod
    def _parse_response(response: str) -> Dict[str, any]:
        """
        Parse LLM response
        
        Args:
            response: Raw LLM response
            
        Returns:
            Parsed dictionary
        """
        try:
            summary = ""
            insights = []
            
            lines = response.split('\n')
            in_summary = False
            in_insights = False
            
            for line in lines:
                line = line.strip()
                
                if 'SUMMARY:' in line.upper():
                    in_summary = True
                    in_insights = False
                    continue
                
                if 'INSIGHTS:' in line.upper():
                    in_summary = False
                    in_insights = True
                    continue
                
                if in_summary and line:
                    summary += line + "\n"
                
                if in_insights and line and not line.startswith('-'):
                    # Extract insight text
                    insight = line.lstrip('0123456789.-) ')
                    if insight:
                        insights.append(insight)
            
            return {
                'summary': summary.strip(),
                'insights': insights[:5],  # Ensure 5 insights
                'status': 'success'
            }
        
        except Exception as e:
            print(f"⚠️  Error parsing response: {str(e)}")
            return {'summary': response, 'insights': [], 'status': 'partial'}
    
    @staticmethod
    def _generate_fallback_summary(articles: List[Dict[str, str]]) -> str:
        """Generate fallback summary if LLM unavailable"""
        if not articles:
            return "No articles available."
        
        titles = [a['title'] for a in articles[:5]]
        summary = f"Latest updates on this topic include the following {len(articles)} articles:\n"
        summary += "\n".join([f"- {title}" for title in titles])
        return summary
    
    @staticmethod
    def _generate_fallback_insights(articles: List[Dict[str, str]]) -> List[str]:
        """Generate fallback insights if LLM unavailable"""
        if len(articles) >= 5:
            return [
                f"Topic is actively discussed in news media",
                f"Multiple perspectives available from {len(articles)} sources",
                f"Recent developments indicate ongoing evolution",
                f"Industry and community interest remains high",
                f"Continued monitoring recommended for updates"
            ]
        
        return [
            "Limited article sources found",
            "Topic may need refinement for better results",
            "Consider searching with different keywords",
            "Check back later for more updates",
            "Related topics might yield more results"
        ]


class ContentProcessor:
    """High-level content processing orchestrator"""
    
    def __init__(self, llm_url: str = None):
        """
        Initialize processor
        
        Args:
            llm_url: LLM API URL
        """
        self.llm = LLMProcessor(api_url=llm_url)
    
    def process_articles(self, articles: List[Dict[str, str]]) -> Dict[str, any]:
        """
        Process articles through full pipeline
        
        Args:
            articles: List of articles
            
        Returns:
            Processed content
        """
        if not articles:
            print("⚠️  No articles to process")
            return {
                'summary': 'No articles found.',
                'insights': [],
                'article_count': 0
            }
        
        print(f"📊 Processing {len(articles)} articles...")
        
        result = self.llm.summarize_articles(articles)
        result['article_count'] = len(articles)
        result['articles'] = articles
        
        return result

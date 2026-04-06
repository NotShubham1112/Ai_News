"""
Local LLM Integration with Ollama
Uses Gemma or other local models for article summarization and analysis
"""

import requests
import json
from typing import Optional
from datetime import datetime
import logging


class OllamaLLM:
    """Interface for Ollama local LLM"""
    
    def __init__(self, model: str = "gemma4:e2b", base_url: str = "http://localhost:11434"):
        self.model = model
        self.base_url = base_url
        self.api_endpoint = f"{base_url}/api/generate"
        self.logger = logging.getLogger(__name__)
        self.available = self._check_availability()
    
    def _check_availability(self) -> bool:
        """Check if Ollama is running and model is available"""
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=2)
            if response.status_code == 200:
                models = response.json().get("models", [])
                model_names = [m["name"] for m in models]
                return any(self.model in m for m in model_names)
            return False
        except (requests.ConnectionError, requests.Timeout):
            self.logger.warning(f"Ollama not running at {self.base_url}")
            return False
    
    def summarize_article(self, title: str, content: str, max_length: int = 300) -> str:
        """Generate AI summary of article using local model"""
        if not self.available:
            self.logger.warning(f"Ollama model {self.model} not available, using fallback")
            return self._fallback_summary(content, max_length)
        
        prompt = f"""Summarize this article in {max_length} characters or less. Be concise and highlight key insights.

Article Title: {title}

Content:
{content[:1000]}

Summary:"""
        
        try:
            response = requests.post(
                self.api_endpoint,
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False,
                    "temperature": 0.7
                },
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                summary = result.get("response", "").strip()
                return summary[:max_length] if summary else self._fallback_summary(content, max_length)
            else:
                return self._fallback_summary(content, max_length)
        
        except Exception as e:
            self.logger.error(f"Error generating summary: {e}")
            return self._fallback_summary(content, max_length)
    
    def generate_insights(self, articles: list) -> dict:
        """Generate AI insights about multiple articles"""
        if not self.available:
            return self._fallback_insights(articles)
        
        topics = ", ".join([a.get("title", "") for a in articles[:5]])
        
        prompt = f"""Analyze these articles and provide 3 key insights about the AI/Tech news trends:

Topics: {topics}

Provide insights in this format:
1. [Insight 1]
2. [Insight 2]
3. [Insight 3]

Insights:"""
        
        try:
            response = requests.post(
                self.api_endpoint,
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False,
                    "temperature": 0.8
                },
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                insights_text = result.get("response", "").strip()
                insights = self._parse_insights(insights_text)
                return {
                    "status": "success",
                    "insights": insights,
                    "model": self.model,
                    "generated_at": datetime.now().isoformat()
                }
            else:
                return self._fallback_insights(articles)
        
        except Exception as e:
            self.logger.error(f"Error generating insights: {e}")
            return self._fallback_insights(articles)
    
    def _parse_insights(self, text: str) -> list:
        """Parse insights from response"""
        insights = []
        lines = text.split('\n')
        for line in lines:
            if line.strip() and any(line.startswith(f"{i}.") for i in range(1, 6)):
                insight = line.split('.', 1)[1].strip()
                if insight:
                    insights.append(insight)
        return insights[:3]
    
    def _fallback_summary(self, content: str, max_length: int = 300) -> str:
        """Fallback summary using simple extraction"""
        sentences = content.split('.')
        summary = ""
        for sentence in sentences:
            if len(summary) + len(sentence) < max_length:
                summary += sentence + ". "
            else:
                break
        return summary.strip() or content[:max_length]
    
    def _fallback_insights(self, articles: list) -> dict:
        """Fallback insights"""
        return {
            "status": "fallback",
            "insights": [
                "AI and machine learning continue to drive innovation across industries",
                "Local models enable privacy-focused AI capabilities",
                "Automated analysis improves news discovery efficiency"
            ],
            "model": "fallback",
            "generated_at": datetime.now().isoformat()
        }
    
    def health_check(self) -> dict:
        """Check Ollama health"""
        return {
            "model": self.model,
            "available": self.available,
            "endpoint": self.base_url,
            "status": "ready" if self.available else "unavailable"
        }


# Singleton instance
_ollama_instance: Optional[OllamaLLM] = None


def get_ollama() -> OllamaLLM:
    """Get or create Ollama instance"""
    global _ollama_instance
    if _ollama_instance is None:
        _ollama_instance = OllamaLLM()
    return _ollama_instance


def initialize_ollama(model: str = "gemma4:e2b", base_url: str = "http://localhost:11434") -> OllamaLLM:
    """Initialize Ollama with custom settings"""
    global _ollama_instance
    _ollama_instance = OllamaLLM(model=model, base_url=base_url)
    return _ollama_instance

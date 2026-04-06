"""
Agent Skills Package
Provides modular skills for the Cosmic CoWork AI system
"""

from .search_scrape import SearchAndScrapeSkill
from .generate_markdown import GenerateMarkdownSkill
from .write_file import WriteToFileSkill
from .commit_push import CommitAndPushSkill
from .scheduler import RunDailySchedulerSkill

__all__ = [
    'SearchAndScrapeSkill',
    'GenerateMarkdownSkill',
    'WriteToFileSkill',
    'CommitAndPushSkill',
    'RunDailySchedulerSkill',
]

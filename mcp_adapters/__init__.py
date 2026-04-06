"""
MCP Server Adapters Package
Provides standardized interfaces to MCP servers
"""

from .base_adapter import MCPAdapter
from .web_search_adapter import WebSearchAdapter
from .browser_adapter import BrowserAdapter
from .filesystem_adapter import FilesystemAdapter
from .git_adapter import GitAdapter
from .markdown_adapter import MarkdownAdapter

__all__ = [
    'MCPAdapter',
    'WebSearchAdapter',
    'BrowserAdapter',
    'FilesystemAdapter',
    'GitAdapter',
    'MarkdownAdapter',
]

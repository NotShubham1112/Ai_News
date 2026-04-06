"""
Base MCP Adapter
Provides common functionality for all MCP adapters
"""

from abc import ABC, abstractmethod
from typing import Any, Dict, Optional
import json


class MCPAdapter(ABC):
    """Base class for MCP server adapters"""

    def __init__(self, server_name: str, config: Dict = None):
        self.server_name = server_name
        self.config = config or {}
        self.connected = False

    @abstractmethod
    def connect(self) -> bool:
        """Connect to MCP server"""
        pass

    @abstractmethod
    def execute(self, tool: str, params: Dict) -> Dict:
        """Execute tool on MCP server"""
        pass

    def is_connected(self) -> bool:
        """Check connection status"""
        return self.connected

    def format_error(self, error: Exception) -> Dict:
        """Format error response"""
        return {
            'success': False,
            'error': str(error),
            'server': self.server_name
        }

    def format_success(self, data: Any) -> Dict:
        """Format success response"""
        return {
            'success': True,
            'data': data,
            'server': self.server_name
        }

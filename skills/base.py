"""
Base Skill Class
Provides common functionality for all agent skills
"""

from abc import ABC, abstractmethod
from typing import Any, Dict, Optional
from rich.console import Console
from datetime import datetime


class SkillResult:
    """Result container for skill execution"""

    def __init__(self, success: bool, data: Any = None, message: str = "", error: str = ""):
        self.success = success
        self.data = data
        self.message = message
        self.error = error
        self.timestamp = datetime.now().isoformat()

    def __bool__(self):
        return self.success

    def __repr__(self):
        status = "✅" if self.success else "❌"
        return f"{status} SkillResult: {self.message or self.error}"


class BaseSkill(ABC):
    """Base class for all agent skills"""

    def __init__(self, console: Optional[Console] = None):
        self.console = console or Console()
        self.skill_name = self.__class__.__name__
        self.version = "1.0.0"

    @abstractmethod
    def execute(self, **kwargs) -> SkillResult:
        """Execute the skill with given parameters"""
        pass

    def log(self, message: str, style: str = "bright_cyan"):
        """Log a message to console"""
        if self.console:
            self.console.print(f"  {message}", style=style)

    def log_success(self, message: str):
        """Log success message"""
        self.log(f"✅ {message}", "bright_cyan")

    def log_error(self, message: str):
        """Log error message"""
        self.log(f"❌ {message}", "hot_pink")

    def log_warning(self, message: str):
        """Log warning message"""
        self.log(f"⚠️  {message}", "bright_magenta")

    def log_info(self, message: str):
        """Log info message"""
        self.log(f"ℹ️  {message}", "bright_white")

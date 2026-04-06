"""
Skill 3: WriteToFile
Writes/updates files using filesystem MCP server
"""

from typing import Dict, Any, Optional
from pathlib import Path
import os
import json

from .base import BaseSkill, SkillResult


class WriteToFileSkill(BaseSkill):
    """
    WriteToFile Skill

    Uses filesystem MCP server to write or update README.md
    Overwrites previous version automatically
    """

    def __init__(self, console=None):
        super().__init__(console)
        self.skill_name = "WriteToFile"
        self.version = "2.0.0"

    def execute(
        self,
        content: str,
        filepath: str = "README.md",
        backup: bool = True,
        **kwargs
    ) -> SkillResult:
        """
        Write content to file

        Args:
            content: Content to write
            filepath: Target file path
            backup: Whether to backup existing file

        Returns:
            SkillResult with file info
        """
        self.log_info(f"Writing to file: {filepath}")

        try:
            path = Path(filepath)
            abs_path = path.resolve()

            # Ensure directory exists
            path.parent.mkdir(parents=True, exist_ok=True)

            # Backup existing file if requested
            if backup and path.exists():
                backup_path = self._create_backup(path)
                self.log(f"📦 Created backup: {backup_path.name}", "bright_magenta")

            # Write file
            with open(path, 'w', encoding='utf-8') as f:
                f.write(content)

            # Get file stats
            stats = os.stat(path)
            file_size = self._format_size(stats.st_size)

            self.log_success(f"File written: {abs_path}")
            self.log(f"   Size: {file_size}", "bright_cyan")

            return SkillResult(
                success=True,
                data={
                    'filepath': str(abs_path),
                    'size': stats.st_size,
                    'size_formatted': file_size
                },
                message=f"Successfully wrote {file_size} to {filepath}"
            )

        except PermissionError as e:
            self.log_error(f"Permission denied: {filepath}")
            return SkillResult(
                success=False,
                error=f"Permission denied: {e}"
            )

        except Exception as e:
            self.log_error(f"Write failed: {str(e)}")
            return SkillResult(
                success=False,
                error=str(e)
            )

    def _create_backup(self, path: Path) -> Path:
        """Create timestamped backup of existing file"""
        from datetime import datetime

        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        backup_name = f"{path.stem}_{timestamp}{path.suffix}"
        backup_path = path.parent / '.backups' / backup_name

        # Ensure backup directory exists
        backup_path.parent.mkdir(parents=True, exist_ok=True)

        # Copy file
        import shutil
        shutil.copy2(path, backup_path)

        return backup_path

    def _format_size(self, size_bytes: int) -> str:
        """Format file size for display"""
        for unit in ['B', 'KB', 'MB']:
            if size_bytes < 1024.0:
                return f"{size_bytes:.1f} {unit}"
            size_bytes /= 1024.0
        return f"{size_bytes:.1f} GB"

    def append_to_file(
        self,
        content: str,
        filepath: str = "README.md",
        separator: str = "\n\n"
    ) -> SkillResult:
        """
        Append content to existing file

        Args:
            content: Content to append
            filepath: Target file path
            separator: Separator between existing and new content

        Returns:
            SkillResult
        """
        try:
            path = Path(filepath)

            if path.exists():
                with open(path, 'a', encoding='utf-8') as f:
                    f.write(separator + content)
            else:
                return self.execute(content, filepath)

            self.log_success(f"Content appended to {filepath}")

            return SkillResult(
                success=True,
                data={'filepath': str(path.resolve())},
                message=f"Appended to {filepath}"
            )

        except Exception as e:
            return SkillResult(
                success=False,
                error=str(e)
            )

    def read_file(self, filepath: str) -> SkillResult:
        """Read file contents"""
        try:
            path = Path(filepath)

            if not path.exists():
                return SkillResult(
                    success=False,
                    error=f"File not found: {filepath}"
                )

            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()

            return SkillResult(
                success=True,
                data={'content': content, 'size': len(content)},
                message=f"Read {len(content)} characters from {filepath}"
            )

        except Exception as e:
            return SkillResult(
                success=False,
                error=str(e)
            )

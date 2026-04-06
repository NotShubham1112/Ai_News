"""
Filesystem MCP Adapter
Interface to filesystem MCP server
"""

from typing import Dict, Any, Optional, List
from pathlib import Path
import os
import shutil

from .base_adapter import MCPAdapter


class FilesystemAdapter(MCPAdapter):
    """
    Adapter for filesystem MCP server
    Provides file read/write capabilities
    """

    def __init__(self, config: Dict = None):
        super().__init__('filesystem', config)
        self.base_path = Path(config.get('base_path', '.')) if config else Path('.')

    def connect(self) -> bool:
        """Simulate connection"""
        self.connected = True
        return True

    def execute(self, tool: str, params: Dict) -> Dict:
        """Execute filesystem tool"""
        tools = {
            'read_file': self.read_file,
            'write_file': self.write_file,
            'delete_file': self.delete_file,
            'list_directory': self.list_directory,
            'create_directory': self.create_directory,
            'file_exists': self.file_exists,
            'get_file_info': self.get_file_info,
        }

        if tool in tools:
            return tools[tool](params)

        return self.format_error(Exception(f"Unknown tool: {tool}"))

    def read_file(self, params: Dict) -> Dict:
        """Read file contents"""
        try:
            path = Path(params.get('path'))
            full_path = self._resolve_path(path)

            if not full_path.exists():
                return self.format_error(FileNotFoundError(f"File not found: {path}"))

            with open(full_path, 'r', encoding='utf-8') as f:
                content = f.read()

            return self.format_success({
                'path': str(full_path),
                'content': content,
                'size': len(content)
            })

        except Exception as e:
            return self.format_error(e)

    def write_file(self, params: Dict) -> Dict:
        """Write content to file"""
        try:
            path = Path(params.get('path'))
            content = params.get('content', '')
            append = params.get('append', False)
            create_dirs = params.get('create_dirs', True)

            full_path = self._resolve_path(path)

            # Create directories if needed
            if create_dirs:
                full_path.parent.mkdir(parents=True, exist_ok=True)

            # Write file
            mode = 'a' if append else 'w'
            with open(full_path, mode, encoding='utf-8') as f:
                f.write(content)

            return self.format_success({
                'path': str(full_path),
                'size': len(content),
                'appended': append
            })

        except Exception as e:
            return self.format_error(e)

    def delete_file(self, params: Dict) -> Dict:
        """Delete file"""
        try:
            path = Path(params.get('path'))
            full_path = self._resolve_path(path)

            if not full_path.exists():
                return self.format_error(FileNotFoundError(f"File not found: {path}"))

            full_path.unlink()

            return self.format_success({
                'path': str(full_path),
                'deleted': True
            })

        except Exception as e:
            return self.format_error(e)

    def list_directory(self, params: Dict) -> Dict:
        """List directory contents"""
        try:
            path = Path(params.get('path', '.'))
            full_path = self._resolve_path(path)

            if not full_path.exists():
                return self.format_error(FileNotFoundError(f"Directory not found: {path}"))

            if not full_path.is_dir():
                return self.format_error(NotADirectoryError(f"Not a directory: {path}"))

            items = []
            for item in full_path.iterdir():
                items.append({
                    'name': item.name,
                    'path': str(item),
                    'is_file': item.is_file(),
                    'is_dir': item.is_dir(),
                    'size': item.stat().st_size if item.is_file() else 0,
                    'modified': item.stat().st_mtime
                })

            return self.format_success({
                'path': str(full_path),
                'items': items,
                'count': len(items)
            })

        except Exception as e:
            return self.format_error(e)

    def create_directory(self, params: Dict) -> Dict:
        """Create directory"""
        try:
            path = Path(params.get('path'))
            parents = params.get('parents', True)
            exist_ok = params.get('exist_ok', True)

            full_path = self._resolve_path(path)
            full_path.mkdir(parents=parents, exist_ok=exist_ok)

            return self.format_success({
                'path': str(full_path),
                'created': True
            })

        except Exception as e:
            return self.format_error(e)

    def file_exists(self, params: Dict) -> Dict:
        """Check if file exists"""
        try:
            path = Path(params.get('path'))
            full_path = self._resolve_path(path)

            exists = full_path.exists()
            is_file = full_path.is_file() if exists else False
            is_dir = full_path.is_dir() if exists else False

            return self.format_success({
                'path': str(full_path),
                'exists': exists,
                'is_file': is_file,
                'is_dir': is_dir
            })

        except Exception as e:
            return self.format_error(e)

    def get_file_info(self, params: Dict) -> Dict:
        """Get file metadata"""
        try:
            path = Path(params.get('path'))
            full_path = self._resolve_path(path)

            if not full_path.exists():
                return self.format_error(FileNotFoundError(f"File not found: {path}"))

            stat = full_path.stat()

            return self.format_success({
                'path': str(full_path),
                'name': full_path.name,
                'extension': full_path.suffix,
                'size': stat.st_size,
                'created': stat.st_ctime,
                'modified': stat.st_mtime,
                'accessed': stat.st_atime,
                'is_file': full_path.is_file(),
                'is_dir': full_path.is_dir()
            })

        except Exception as e:
            return self.format_error(e)

    def _resolve_path(self, path: Path) -> Path:
        """Resolve path relative to base path"""
        if path.is_absolute():
            return path
        return self.base_path / path

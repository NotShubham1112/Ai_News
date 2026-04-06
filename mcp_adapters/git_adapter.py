"""
Git MCP Adapter
Interface to git MCP server
"""

from typing import Dict, Any, Optional, List
from pathlib import Path
import subprocess
import os

from .base_adapter import MCPAdapter


class GitAdapter(MCPAdapter):
    """
    Adapter for git MCP server
    Provides git automation capabilities
    """

    def __init__(self, config: Dict = None):
        super().__init__('git', config)
        self.repo_path = Path(config.get('repo_path', '.')) if config else Path('.')
        self.timeout = 30

    def connect(self) -> bool:
        """Check if we're in a git repo"""
        git_dir = self.repo_path / '.git'
        self.connected = git_dir.exists()
        return self.connected

    def execute(self, tool: str, params: Dict) -> Dict:
        """Execute git tool"""
        tools = {
            'status': self.status,
            'add': self.add,
            'commit': self.commit,
            'push': self.push,
            'pull': self.pull,
            'log': self.log,
            'branch': self.branch,
            'checkout': self.checkout,
            'clone': self.clone,
            'remote': self.remote,
        }

        if tool in tools:
            return tools[tool](params)

        return self.format_error(Exception(f"Unknown tool: {tool}"))

    def _run_command(self, command: str) -> tuple[bool, str]:
        """Run git command"""
        try:
            result = subprocess.run(
                command,
                shell=True,
                cwd=str(self.repo_path),
                capture_output=True,
                text=True,
                timeout=self.timeout
            )

            output = result.stdout.strip()
            if result.stderr and result.returncode != 0:
                output += f"\n{result.stderr.strip()}"

            return result.returncode == 0, output

        except subprocess.TimeoutExpired:
            return False, "Command timed out"
        except Exception as e:
            return False, str(e)

    def status(self, params: Dict) -> Dict:
        """Get git status"""
        try:
            success, output = self._run_command('git status')

            if not success:
                return self.format_error(Exception(output))

            # Check for changes
            success2, changes = self._run_command('git status --porcelain')
            has_changes = len(changes.strip()) > 0

            # Get branch
            success3, branch = self._run_command('git rev-parse --abbrev-ref HEAD')

            return self.format_success({
                'status': output,
                'has_changes': has_changes,
                'branch': branch if success3 else 'unknown'
            })

        except Exception as e:
            return self.format_error(e)

    def add(self, params: Dict) -> Dict:
        """Stage files"""
        try:
            files = params.get('files', '.')

            if isinstance(files, list):
                file_str = ' '.join(f'"{f}"' for f in files)
            else:
                file_str = files

            success, output = self._run_command(f'git add {file_str}')

            if not success:
                return self.format_error(Exception(output))

            return self.format_success({
                'files': files,
                'staged': True
            })

        except Exception as e:
            return self.format_error(e)

    def commit(self, params: Dict) -> Dict:
        """Create commit"""
        try:
            message = params.get('message', 'Automated commit')
            # Escape quotes in message
            message = message.replace('"', '\\"')

            success, output = self._run_command(f'git commit -m "{message}"')

            if not success:
                if "nothing to commit" in output.lower():
                    return self.format_success({
                        'committed': False,
                        'reason': 'nothing_to_commit'
                    })
                return self.format_error(Exception(output))

            # Get commit hash
            success2, commit_hash = self._run_command('git rev-parse --short HEAD')

            return self.format_success({
                'committed': True,
                'message': message,
                'hash': commit_hash if success2 else 'unknown'
            })

        except Exception as e:
            return self.format_error(e)

    def push(self, params: Dict) -> Dict:
        """Push to remote"""
        try:
            remote = params.get('remote', 'origin')
            branch = params.get('branch', None)

            if branch:
                success, output = self._run_command(f'git push {remote} {branch}')
            else:
                success, output = self._run_command(f'git push -u {remote}')

            if not success:
                return self.format_error(Exception(output))

            return self.format_success({
                'pushed': True,
                'remote': remote,
                'branch': branch or 'current'
            })

        except Exception as e:
            return self.format_error(e)

    def pull(self, params: Dict) -> Dict:
        """Pull from remote"""
        try:
            remote = params.get('remote', 'origin')
            branch = params.get('branch', None)

            if branch:
                success, output = self._run_command(f'git pull {remote} {branch}')
            else:
                success, output = self._run_command('git pull')

            if not success:
                return self.format_error(Exception(output))

            return self.format_success({
                'pulled': True,
                'remote': remote,
                'branch': branch or 'current'
            })

        except Exception as e:
            return self.format_error(e)

    def log(self, params: Dict) -> Dict:
        """Get commit log"""
        try:
            limit = params.get('limit', 10)
            format_str = params.get('format', '%h - %s (%cr) <%an>')

            success, output = self._run_command(
                f'git log --pretty=format:"{format_str}" -n {limit}'
            )

            if not success:
                return self.format_error(Exception(output))

            commits = output.split('\n') if output else []

            return self.format_success({
                'commits': commits,
                'count': len(commits)
            })

        except Exception as e:
            return self.format_error(e)

    def branch(self, params: Dict) -> Dict:
        """List or manage branches"""
        try:
            success, output = self._run_command('git branch -a')

            if not success:
                return self.format_error(Exception(output))

            branches = [b.strip().strip('* ') for b in output.split('\n') if b.strip()]

            # Get current branch
            success2, current = self._run_command('git rev-parse --abbrev-ref HEAD')

            return self.format_success({
                'branches': branches,
                'current': current if success2 else 'unknown'
            })

        except Exception as e:
            return self.format_error(e)

    def checkout(self, params: Dict) -> Dict:
        """Checkout branch"""
        try:
            branch = params.get('branch')
            if not branch:
                return self.format_error(Exception("Branch name is required"))

            success, output = self._run_command(f'git checkout {branch}')

            if not success:
                return self.format_error(Exception(output))

            return self.format_success({
                'checked_out': True,
                'branch': branch
            })

        except Exception as e:
            return self.format_error(e)

    def clone(self, params: Dict) -> Dict:
        """Clone repository"""
        try:
            url = params.get('url')
            destination = params.get('destination', None)

            if not url:
                return self.format_error(Exception("URL is required"))

            cmd = f'git clone "{url}"'
            if destination:
                cmd += f' "{destination}"'

            success, output = self._run_command(cmd)

            if not success:
                return self.format_error(Exception(output))

            return self.format_success({
                'cloned': True,
                'url': url,
                'destination': destination or url.split('/')[-1].replace('.git', '')
            })

        except Exception as e:
            return self.format_error(e)

    def remote(self, params: Dict) -> Dict:
        """Manage remotes"""
        try:
            action = params.get('action', 'list')

            if action == 'list':
                success, output = self._run_command('git remote -v')

                if not success:
                    return self.format_error(Exception(output))

                remotes = {}
                for line in output.split('\n'):
                    if line.strip():
                        parts = line.split()
                        if len(parts) >= 2:
                            remotes[parts[0]] = parts[1]

                return self.format_success({
                    'remotes': remotes
                })

            elif action == 'add':
                name = params.get('name', 'origin')
                url = params.get('url')

                if not url:
                    return self.format_error(Exception("URL is required"))

                success, output = self._run_command(f'git remote add {name} "{url}"')

                if not success:
                    return self.format_error(Exception(output))

                return self.format_success({
                    'added': True,
                    'name': name,
                    'url': url
                })

            return self.format_error(Exception(f"Unknown action: {action}"))

        except Exception as e:
            return self.format_error(e)

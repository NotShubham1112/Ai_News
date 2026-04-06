"""
Skill 4: CommitAndPush
Automates git add, commit, and push using git MCP server
"""

from typing import Dict, Any, Optional, List
from pathlib import Path
import subprocess
import os

from .base import BaseSkill, SkillResult


class CommitAndPushSkill(BaseSkill):
    """
    CommitAndPush Skill

    Uses git MCP server to automate:
    - git add .
    - git commit -m "Auto-update: <timestamp>"
    - git push origin main
    """

    def __init__(self, console=None):
        super().__init__(console)
        self.skill_name = "CommitAndPush"
        self.version = "2.0.0"
        self.timeout = 30

    def execute(
        self,
        message: str = None,
        files: List[str] = None,
        branch: str = "main",
        push: bool = True,
        **kwargs
    ) -> SkillResult:
        """
        Execute git commit and push

        Args:
            message: Commit message (auto-generated if None)
            files: Specific files to stage (None = all)
            branch: Target branch
            push: Whether to push after commit

        Returns:
            SkillResult with git output
        """
        from datetime import datetime

        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        commit_msg = message or f"Auto-update: {timestamp}"

        self.log_info("Starting git operations...")

        try:
            # Step 1: Check if in git repo
            if not self._is_git_repo():
                return SkillResult(
                    success=False,
                    error="Not a git repository"
                )

            # Step 2: Check for changes
            self.log("🔍 Checking for changes...", "bright_cyan")
            if not self._has_changes():
                self.log_warning("No changes to commit")
                return SkillResult(
                    success=True,
                    data={'status': 'no_changes'},
                    message="No changes to commit"
                )

            # Step 3: Stage files
            self.log("📦 Staging files...", "bright_cyan")
            if files:
                for file in files:
                    success, output = self._run_git_command(f'git add "{file}"')
                    if not success:
                        return SkillResult(
                            success=False,
                            error=f"Failed to stage {file}: {output}"
                        )
            else:
                success, output = self._run_git_command('git add .')
                if not success:
                    return SkillResult(
                        success=False,
                        error=f"Failed to stage files: {output}"
                    )

            self.log_success("Files staged")

            # Step 4: Commit
            self.log("📝 Creating commit...", "bright_cyan")
            success, output = self._run_git_command(f'git commit -m "{commit_msg}"')

            if not success:
                if "nothing to commit" in output.lower():
                    self.log_warning("Nothing to commit")
                    return SkillResult(
                        success=True,
                        data={'status': 'nothing_to_commit'},
                        message="Nothing to commit"
                    )
                return SkillResult(
                    success=False,
                    error=f"Commit failed: {output}"
                )

            self.log_success(f"Committed: {commit_msg}")

            # Step 5: Push
            if push:
                self.log("🚀 Pushing to remote...", "bright_cyan")
                success, output = self._run_git_command(f'git push origin {branch}')

                if not success:
                    return SkillResult(
                        success=False,
                        error=f"Push failed: {output}"
                    )

                self.log_success(f"Pushed to origin/{branch}")

            # Get commit info
            commit_info = self._get_commit_info()

            return SkillResult(
                success=True,
                data={
                    'status': 'committed_and_pushed' if push else 'committed',
                    'commit_message': commit_msg,
                    'branch': branch,
                    'commit_hash': commit_info.get('hash', 'unknown'),
                    'total_commits': commit_info.get('count', 0)
                },
                message="Git operations completed successfully"
            )

        except Exception as e:
            self.log_error(f"Git operation failed: {str(e)}")
            return SkillResult(
                success=False,
                error=str(e)
            )

    def _is_git_repo(self) -> bool:
        """Check if current directory is a git repository"""
        git_dir = Path('.git')
        if git_dir.exists():
            return True

        success, _ = self._run_git_command('git rev-parse --git-dir')
        return success

    def _has_changes(self) -> bool:
        """Check if there are uncommitted changes"""
        success, output = self._run_git_command('git status --porcelain')
        return success and len(output.strip()) > 0

    def _run_git_command(self, command: str) -> tuple[bool, str]:
        """
        Run git command

        Args:
            command: Git command to run

        Returns:
            Tuple of (success, output)
        """
        try:
            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True,
                timeout=self.timeout,
                cwd=os.getcwd()
            )

            output = result.stdout.strip()
            if result.stderr:
                output += f"\n{result.stderr.strip()}"

            return result.returncode == 0, output

        except subprocess.TimeoutExpired:
            return False, "Command timed out"

        except Exception as e:
            return False, str(e)

    def _get_commit_info(self) -> Dict[str, Any]:
        """Get current commit info"""
        info = {}

        # Get commit hash
        success, output = self._run_git_command('git rev-parse --short HEAD')
        if success:
            info['hash'] = output

        # Get commit count
        success, output = self._run_git_command('git rev-list --count HEAD')
        if success:
            try:
                info['count'] = int(output)
            except ValueError:
                info['count'] = 0

        # Get current branch
        success, output = self._run_git_command('git rev-parse --abbrev-ref HEAD')
        if success:
            info['branch'] = output

        return info

    def get_repo_status(self) -> SkillResult:
        """Get detailed repository status"""
        try:
            if not self._is_git_repo():
                return SkillResult(
                    success=False,
                    error="Not a git repository"
                )

            status_info = {}

            # Get status
            success, output = self._run_git_command('git status')
            status_info['status'] = output

            # Get branch
            success, output = self._run_git_command('git rev-parse --abbrev-ref HEAD')
            status_info['branch'] = output

            # Get remote URL
            success, output = self._run_git_command('git config --get remote.origin.url')
            status_info['remote'] = output

            # Check for changes
            status_info['has_changes'] = self._has_changes()

            return SkillResult(
                success=True,
                data=status_info,
                message="Repository status retrieved"
            )

        except Exception as e:
            return SkillResult(
                success=False,
                error=str(e)
            )

    def setup_remote(self, remote_url: str, name: str = "origin") -> SkillResult:
        """Setup remote repository"""
        try:
            success, output = self._run_git_command(f'git remote add {name} {remote_url}')

            if success:
                return SkillResult(
                    success=True,
                    data={'remote': remote_url},
                    message=f"Remote '{name}' added"
                )
            else:
                return SkillResult(
                    success=False,
                    error=output
                )

        except Exception as e:
            return SkillResult(
                success=False,
                error=str(e)
            )

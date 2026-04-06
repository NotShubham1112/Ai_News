"""
Git Auto-Pusher Module
Automatically commit and push changes to GitHub
"""

import subprocess
from pathlib import Path
from typing import Tuple, Optional
import os


class GitUpdater:
    """Handles git operations for automated commits and pushes"""
    
    def __init__(self, repo_path: str = ".", branch: str = "main"):
        """
        Initialize git updater
        
        Args:
            repo_path: Repository path
            branch: Git branch to push to
        """
        self.repo_path = Path(repo_path)
        self.branch = branch
    
    def is_repo(self) -> bool:
        """
        Check if directory is a git repository
        
        Returns:
            True if git repo
        """
        git_dir = self.repo_path / ".git"
        return git_dir.exists() or self._run_command("git rev-parse --git-dir")[1] == 0
    
    def _run_command(self, command: str) -> Tuple[str, int]:
        """
        Run shell command in repo directory
        
        Args:
            command: Command to run
            
        Returns:
            Tuple of (output, return_code)
        """
        try:
            result = subprocess.run(
                command,
                shell=True,
                cwd=self.repo_path,
                capture_output=True,
                text=True,
                timeout=30
            )
            return result.stdout.strip(), result.returncode
        
        except subprocess.TimeoutExpired:
            print("❌ Command timeout")
            return "", 1
        
        except Exception as e:
            print(f"❌ Command error: {e}")
            return "", 1
    
    def get_status(self) -> str:
        """
        Get git status
        
        Returns:
            Git status output
        """
        output, code = self._run_command("git status")
        return output if code == 0 else "Unknown"
    
    def has_changes(self) -> bool:
        """
        Check if there are uncommitted changes
        
        Returns:
            True if changes exist
        """
        output, code = self._run_command("git status --porcelain")
        return len(output) > 0 if code == 0 else False
    
    def add_all(self) -> bool:
        """
        Stage all changes
        
        Returns:
            True if successful
        """
        output, code = self._run_command("git add .")
        
        if code == 0:
            print("✅ Files staged for commit")
            return True
        else:
            print(f"❌ Failed to stage files: {output}")
            return False
    
    def add_file(self, file_path: str) -> bool:
        """
        Stage specific file
        
        Args:
            file_path: Path to file
            
        Returns:
            True if successful
        """
        output, code = self._run_command(f'git add "{file_path}"')
        
        if code == 0:
            print(f"✅ Staged: {file_path}")
            return True
        else:
            print(f"❌ Failed to stage {file_path}: {output}")
            return False
    
    def commit(self, message: str = "Automated update") -> bool:
        """
        Commit staged changes
        
        Args:
            message: Commit message
            
        Returns:
            True if successful
        """
        # Escape quotes in message
        message = message.replace('"', '\\"')
        
        output, code = self._run_command(f'git commit -m "{message}"')
        
        if code == 0:
            print(f'✅ Committed: "{message}"')
            return True
        else:
            if "nothing to commit" in output.lower():
                print("⚠️  Nothing to commit")
                return True  # Not an error
            print(f"❌ Commit failed: {output}")
            return False
    
    def push(self, branch: str = None) -> bool:
        """
        Push to remote repository
        
        Args:
            branch: Branch to push (defaults to configured branch)
            
        Returns:
            True if successful
        """
        target_branch = branch or self.branch
        output, code = self._run_command(f"git push -u origin {target_branch}")
        
        if code == 0:
            print(f"✅ Pushed to origin/{target_branch}")
            return True
        else:
            print(f"❌ Push failed: {output}")
            return False
    
    def push_force(self, branch: str = None) -> bool:
        """
        Force push to remote repository
        
        Args:
            branch: Branch to push
            
        Returns:
            True if successful
        """
        target_branch = branch or self.branch
        output, code = self._run_command(f"git push -f origin {target_branch}")
        
        if code == 0:
            print(f"✅ Force pushed to origin/{target_branch}")
            return True
        else:
            print(f"❌ Force push failed: {output}")
            return False
    
    def get_current_branch(self) -> str:
        """
        Get current branch name
        
        Returns:
            Branch name
        """
        output, code = self._run_command("git rev-parse --abbrev-ref HEAD")
        return output if code == 0 else "unknown"
    
    def update_and_push(self, file_path: str = None, message: str = "Automated update") -> bool:
        """
        Complete pipeline: add, commit, and push
        
        Args:
            file_path: Specific file to add (all if None)
            message: Commit message
            
        Returns:
            True if successful
        """
        try:
            if not self.is_repo():
                print("❌ Not a git repository")
                return False
            
            print("📦 Starting git update pipeline...")
            
            # Check for changes
            if not self.has_changes():
                print("⚠️  No changes to commit")
                return True
            
            # Stage changes
            if file_path:
                if not self.add_file(file_path):
                    return False
            else:
                if not self.add_all():
                    return False
            
            # Commit
            if not self.commit(message):
                return False
            
            # Push
            if not self.push():
                return False
            
            print("✅ Git update pipeline completed successfully!")
            return True
        
        except Exception as e:
            print(f"❌ Error in git pipeline: {e}")
            return False
    
    def get_remote_url(self) -> str:
        """
        Get remote repository URL
        
        Returns:
            Remote URL or empty string
        """
        output, code = self._run_command("git config --get remote.origin.url")
        return output if code == 0 else ""
    
    def get_commit_count(self) -> int:
        """
        Get number of commits
        
        Returns:
            Commit count
        """
        output, code = self._run_command("git rev-list --count HEAD")
        try:
            return int(output) if code == 0 else 0
        except ValueError:
            return 0

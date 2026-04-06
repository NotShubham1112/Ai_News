# GitHub Setup & Auto-Push Guide

This guide explains how to set up GitHub repository integration for automatic commits and pushes.

## Prerequisites

- GitHub account
- Git installed on your system
- SSH key configured (or personal access token)

## Step 1: Create GitHub Repository

1. Go to https://github.com/new
2. Create a new repository
3. Name it (e.g., `cowork-ai-news`)
4. **Do NOT** initialize with README (we generate one)
5. Click "Create repository"

## Step 2: Set Up SSH Keys

### On Windows

```bash
# Open Git Bash or PowerShell as Administrator
ssh-keygen -t ed25519 -C "your-email@example.com"
# Or use RSA if ed25519 not supported:
ssh-keygen -t rsa -b 4096 -C "your-email@example.com"

# When prompted, press Enter to accept default location
# Enter passphrase (optional, but recommended)
```

### On macOS/Linux

```bash
ssh-keygen -t ed25519 -C "your-email@example.com"
# When prompted, press Enter to accept default location
# Enter passphrase (optional, but recommended)
```

### Add SSH Key to GitHub

1. Copy your public key:

**Windows (PowerShell):**
```powershell
Get-Content $env:USERPROFILE\.ssh\id_ed25519.pub | Set-Clipboard
```

**macOS/Linux:**
```bash
cat ~/.ssh/id_ed25519.pub | pbcopy  # macOS
cat ~/.ssh/id_ed25519.pub | xclip   # Linux
```

2. Go to https://github.com/settings/keys
3. Click "New SSH key"
4. Paste the public key
5. Click "Add SSH key"

### Test SSH Connection

```bash
ssh -T git@github.com
# Should output: "Hi username! You've successfully authenticated..."
```

## Step 3: Clone Repository Locally

```bash
cd /path/to/workspace
git clone git@github.com:your-username/cowork-ai-news.git
cd cowork-ai-news
```

## Step 4: Copy Project Files

Copy all Cosmic CoWork AI files into the cloned directory:

```bash
# From cosmic project directory
cp -r * /path/to/cowork-ai-news/
```

## Step 5: Initial Commit

```bash
cd /path/to/cowork-ai-news

# Initialize git (if not already done)
git init

# Add files
git add .

# Commit
git commit -m "Initial commit: Cosmic CoWork AI setup"

# Push to GitHub
git push -u origin main
```

## Step 6: Run Cosmic CLI

```bash
python cosmic_cli.py
```

## Step 7: Verify Auto-Push Works

1. Run the scraper through CLI (option 1)
2. Once complete, go to GitHub and check:
   - New README.md appears
   - Commit message is "Automated update"
   - Timestamp is current

## Alternative: Using Personal Access Token

If SSH doesn't work:

### Create Token on GitHub

1. Go to https://github.com/settings/tokens
2. Click "Generate new token (classic)"
3. Check: `repo`, `workflow`
4. Click "Generate token"
5. **Copy the token immediately** (won't show again!)

### Configure Git

```bash
# When asked for password, use the token as password
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"

# For each repository
git clone https://your-username:TOKEN@github.com/your-username/repo-name.git
```

## Disable Auto-Push (Optional)

If you want to test without pushing:

```bash
python run.py --no-git --topic "AI"
```

Or edit `config.json`:

```json
{
  "topic": "AI",
  "git_push_enabled": false
}
```

## Troubleshooting

### "Permission denied (publickey)"

**Solution 1: Check SSH key permissions**
```bash
# Windows (PowerShell - Admin):
icacls "$env:USERPROFILE\.ssh\id_ed25519" /inheritance:r /grant:r "$env:USERNAME:(F)"

# macOS/Linux:
chmod 600 ~/.ssh/id_ed25519
chmod 700 ~/.ssh
```

**Solution 2: Add SSH key to agent**
```bash
# Windows (Git Bash):
eval $(ssh-agent -s)
ssh-add ~/.ssh/id_ed25519

# macOS/Linux:
eval $(ssh-agent -s)
ssh-add ~/.ssh/id_ed25519
```

### "fatal: Not a git repository"

**Solution:** Initialize git first
```bash
git init
git remote add origin git@github.com:your-username/repo-name.git
git branch -M main
```

### "fatal: 'origin' does not appear to be a git repository"

**Solution:** Add remote
```bash
git remote add origin git@github.com:your-username/repo-name.git
```

### Push fails with "403 Forbidden"

**Solution 1:** Check repository permissions
- Go to https://github.com/settings/repositories
- Ensure you have write access

**Solution 2:** Verify SSH key is added
```bash
ssh -T git@github.com
```

**Solution 3:** Use HTTPS instead of SSH
```bash
git remote set-url origin https://github.com/your-username/repo-name.git
```

## Multiple Repositories

To use the project with multiple GitHub repositories:

1. Create a new repo on GitHub
2. Clone it in a new directory
3. Copy Cosmic CoWork AI files
4. Each directory maintains its own README and history

## Scheduled Auto-Push

Set up cron/Task Scheduler to run automatically:

### Linux/Mac

```bash
# Edit crontab
crontab -e

# Add line (runs daily at 9 AM):
0 9 * * * cd /path/to/project && python run.py
```

### Windows Task Scheduler

1. Open Task Scheduler
2. Create Basic Task
3. Set trigger (daily, 9 AM)
4. Set action: `python C:\path\to\project\run.py`

## Security Notes

⚠️ **Never commit SSH keys or access tokens!**

- `.gitignore` already excludes SSH keys
- Use environment variables for sensitive data
- Regenerate tokens if accidentally exposed
- Use read-only tokens when possible

## Resources

- GitHub SSH Documentation: https://docs.github.com/en/authentication/connecting-to-github-with-ssh
- Personal Access Tokens: https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/creating-a-personal-access-token

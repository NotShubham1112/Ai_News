# 🆘 Troubleshooting Guide

## Common Issues & Solutions

---

## 🔴 **Module Import Errors**

### Error: `ModuleNotFoundError: No module named 'rich'`

**Cause:** Dependencies not installed

**Solution:**
```bash
pip install -r requirements.txt
```

Or install individually:
```bash
pip install rich pyfiglet beautifulsoup4 requests GitPython
```

### Error: `ModuleNotFoundError: No module named 'scraper'`

**Cause:** Running from wrong directory

**Solution:**
```bash
# Must be in project root directory
cd /path/to/cosmic_ai_project
python cosmic_cli.py
```

---

## 🔴 **LLM Connection Issues**

### Error: `Connection error: Unable to reach LLM at http://localhost:8080`

**Causes & Solutions:**

1. **LLM server not running**
   ```bash
   # Start Ollama (macOS/Linux)
   ollama serve
   
   # Or launch LM Studio GUI
   ```

2. **Wrong port**
   ```bash
   # Verify service is on port 8080
   netstat -an | grep 8080  # Linux/Mac
   netstat -ano | find "8080"  # Windows
   ```

3. **Firewall blocking**
   - Allow port 8080 in firewall settings
   - Check antivirus software

4. **Service not fully started**
   ```bash
   # Test connection
   curl http://localhost:8080/v1/chat/completions
   # Should give response, not "connection refused"
   ```

### Error: `timeout: timed out`

**Cause:** LLM taking too long to respond

**Solutions:**
```bash
# 1. Use smaller model
ollama run gemma:2b

# 2. Skip LLM for testing
python run.py --no-llm

# 3. Increase timeout in content_processor.py:
# Change: TIMEOUT = 30
# To:     TIMEOUT = 60
```

### Error: `Invalid JSON response from LLM`

**Cause:** LLM returned unexpected format

**Solutions:**
```bash
# 1. Verify correct model
ollama list

# 2. Check model actually supports chat endpoint
ollama run gemma:7b "test"

# 3. Update to latest version
ollama update
```

---

## 🔴 **Scraping Issues**

### Error: `No articles found`

**Causes & Solutions:**

1. **Internet connection down**
   ```bash
   ping google.com
   ```

2. **Google News blocked in your region**
   - Try VPN or proxy
   - Test with different search term

3. **Rate limited**
   - Wait a few minutes
   - Add delay in web_scraper.py

4. **Topic too obscure**
   ```bash
   # Try broader terms
   python run.py --topic "Artificial Intelligence"  # Good
   python run.py --topic "AI x3PQ"                  # Bad
   ```

### Error: `403 Forbidden`

**Cause:** Website blocking web scraper

**Solutions:**
```bash
# 1. Update user-agent in scraper/web_scraper.py
# 2. Wait and retry
# 3. Try different scraping source
```

### Error: `Connection timeout`

**Solutions:**
```bash
# 1. Check internet connection
ping -c 5 google.com

# 2. Retry (retry logic built in)
python run.py --topic "AI"

# 3. Check system resources
# (if RAM/CPU maxed out)
```

---

## 🔴 **Git/GitHub Issues**

### Error: `Not a git repository`

**Cause:** Directory not initialized as git repo

**Solutions:**
```bash
# 1. Clone from GitHub
git clone git@github.com:YOUR_USER/REPO.git
cd REPO

# 2. Or initialize new repo
git init
git remote add origin git@github.com:YOUR_USER/REPO.git
git branch -M main
```

### Error: `Permission denied (publickey)`

**Cause:** SSH connection failed

**Solutions:**

```bash
# 1. Verify SSH key exists
ls ~/.ssh/id_ed25519  # Mac/Linux
dir %userprofile%\.ssh\id_ed25519  # Windows

# 2. If not, generate new key
ssh-keygen -t ed25519 -C "your-email@example.com"

# 3. Add to GitHub
cat ~/.ssh/id_ed25519.pub  # Copy this
# Go to: https://github.com/settings/keys
# Paste and save

# 4. Test connection
ssh -T git@github.com
```

### Error: `fatal: 'origin' does not appear to be a 'git' repository`

**Cause:** Remote not configured

**Solutions:**
```bash
# 1. Check current remote
git remote -v

# 2. Add remote
git remote add origin git@github.com:YOUR_USER/REPO.git

# 3. Or fix existing remote
git remote set-url origin git@github.com:YOUR_USER/REPO.git

# 4. Try push again
git push -u origin main
```

### Error: `fatal: The remote end hung up unexpectedly`

**Causes & Solutions:**

```bash
# 1. Network issue - retry
git push

# 2. Large file issue
git config http.postBuffer 157286400  # Increase buffer

# 3. SSH timeout - use HTTPS instead
git remote set-url origin https://TOKEN@github.com/USER/REPO.git
git push
```

### Error: `403 Forbidden: Insufficient permissions to push to this repository`

**Solutions:**

1. Check repository permission
2. Verify SSH key is associated with account
3. Use personal access token instead:
   ```bash
   git remote set-url origin https://USERNAME:TOKEN@github.com/USER/REPO.git
   ```

---

## 🔴 **README Generation Issues**

### Error: `README.md not found`

**Cause:** First run hasn't completed successfully

**Solution:**
```bash
# Run scraper successfully first
python run.py --topic "AI"

# Then README should exist
ls README.md
```

### Error: `Permission denied writing README.md`

**Cause:** File locked or permission denied

**Solutions:**
```bash
# 1. Check file permissions
chmod 644 README.md  # Linux/Mac

# 2. Ensure directory is writable
ls -ld .

# 3. Close file if open in another program

# 4. Run with admin privileges if needed
sudo python run.py  # Not recommended
```

### README not updating on GitHub

**Solutions:**
```bash
# 1. Check git status
git status

# 2. Manually verify push
git push -u origin main

# 3. Clear git cache
git rm --cached README.md
git add README.md
git commit -m "Force update README"
git push
```

---

## 🔴 **Configuration Issues**

### Error: `config.json not found`

**Solution:**
```bash
# Create default config.json
cat > config.json << 'EOF'
{
  "topic": "Artificial Intelligence",
  "git_push_enabled": true
}
EOF
```

### Error: `JSON decode error in config.json`

**Cause:** Invalid JSON format

**Solution:**
```bash
# Validate JSON at: https://jsonlint.com/
# Or use Python to check:
python -m json.tool config.json

# Fix and save with proper formatting:
cat > config.json << 'EOF'
{
  "topic": "Python Programming",
  "git_push_enabled": true
}
EOF
```

---

## 🔴 **Performance Issues**

### Slow scraping

**Solutions:**
```bash
# 1. Check internet speed
# 2. Use smaller article limit in web_scraper.py
# 3. Skip LLM processing to test
python run.py --no-llm

# 4. Check system resources
top  # Linux
Activity Monitor  # macOS
Task Manager  # Windows
```

### Slow LLM processing

**Solutions:**
```bash
# 1. Use smaller model (2B instead of 7B)
ollama run gemma:2b

# 2. Use GPU acceleration if available

# 3. Enable GPU in Ollama
OLLAMA_GPU=1 ollama serve

# 4. Reduce context/max_tokens
# Edit content_processor.py: max_tokens=300
```

### Out of memory errors

**Solutions:**

```bash
# 1. Close other applications
# 2. Use smaller model
ollama run mistral:latest  # Faster/lighter

# 3. Increase system RAM or swap
# 4. Run on cloud GPU:
# - e2b Sandbox
# - RunwayML
# - Cloud GPUs (AWS, GCP, Azure)
```

---

## 🔴 **CLI Display Issues**

### Unicode/Character display problems

**Solutions:**

```bash
# 1. Set UTF-8 encoding (Windows)
$env:PYTHONIOENCODING = "utf-8"
python cosmic_cli.py

# 2. Or in PowerShell:
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

# 3. Update terminal to support UTF-8
```

### Colors not showing

**Causes & Solutions:**

```bash
# 1. Terminal doesn't support colors
# 2. Try different terminal:
# - Windows: Windows Terminal or Git Bash
# - macOS: Terminal, iTerm2
# - Linux: GNOME Terminal, Konsole

# 3. Or disable colors:
# Edit cosmic_cli.py and remove color styles
```

### Animations freezing

**Solutions:**
```bash
# 1. Press Ctrl+C to skip startup
# 2. Disable animations by reducing sleep times
# 3. Use simpler terminal (less features = faster)
```

---

## 🔴 **Scheduling Issues**

### Cron job not running

**Causes & Solutions:**

```bash
# 1. Check cron is enabled
sudo systemctl status cron  # Linux

# 2. Verify crontab entry
crontab -l | grep "run.py"

# 3. Check logs
grep CRON /var/log/syslog  # Linux

# 4. Ensure Python path is correct
which python3
# Update cron: /usr/bin/python3 (full path)

# 5. Add to crontab properly:
crontab -e
# Add: 0 9 * * * cd /full/path && /usr/bin/python3 run.py
```

### Task Scheduler not running (Windows)

**Causes & Solutions:**

1. Check task is enabled
2. Verify Python path: `where python`
3. Run task manually to test
4. Check event viewer for errors
5. Ensure adequate permissions

---

## 📞 **Getting Help**

### Before asking for help, try:

1. Check error message carefully
2. Search this guide
3. Try the suggested solutions
4. Check internet connection
5. Verify all dependencies installed
6. Test each component individually

### Required info when asking for help:

- **Full error message** (copy-paste)
- **Your environment** (OS, Python version)
- **Steps to reproduce** the issue
- **What you've already tried**
- **Output of:**
  ```bash
  python --version
  pip list | grep -E "rich|beautifulsoup|requests"
  ```

---

## ✅ **Verification Checklist**

Use this to verify everything works:

```bash
# 1. Python version
python --version  # Should be 3.10+ ✓

# 2. Dependencies
pip list  # Should show all packages ✓

# 3. Project structure
ls scraper/ generator/ utils/ helpers/  # All exist ✓

# 4. Config file
cat config.json  # Check structure ✓

# 5. CLI works
python cosmic_cli.py  # Should start ✓

# 6. Pipeline works
python run.py --no-git  # Test without git ✓

# 7. LLM works
curl http://localhost:8080/v1/chat/completions  # ✓

# 8. Git works
git status  # Should show repo status ✓

# 9. README generated
cat README.md  # Should exist ✓

# 10. All tests pass
python -m pytest tests/  # If you have tests ✓
```

✅ All checks passed? You're ready to go!

---

<div align="center">

**Still stuck?** 🤔

- Check [INSTALLATION.md](INSTALLATION.md)
- See [LLM_SETUP.md](LLM_SETUP.md)
- Read [GITHUB_SETUP.md](GITHUB_SETUP.md)

**Or** create an issue on GitHub with:
- Full error message
- Steps to reproduce
- Your environment details

</div>

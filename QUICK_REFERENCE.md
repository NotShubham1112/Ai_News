# 🚀 Quick Reference Guide

## Quick Commands

### Setup (First Time)
```bash
pip install -r requirements.txt
```

### Run CLI (Interactive)
```bash
python cosmic_cli.py
```

### Run Pipeline (Automated)
```bash
# Default topic
python run.py

# Custom topic
python run.py --topic "Machine Learning"

# Skip git push
python run.py --no-git

# Custom LLM endpoint
python run.py --llm-url "http://localhost:11434/v1/chat/completions"
```

### Setup LLM

```bash
# Ollama (recommended)
ollama pull gemma:7b
ollama serve

# Or LM Studio
# - Download from https://lmstudio.ai/
# - Select Gemma 7B
# - Click "Start Server"
```

### Schedule Daily Run

#### Linux/Mac
```bash
# Edit crontab
crontab -e

# Add line (9 AM daily):
0 9 * * * cd /path/to/project && python run.py
```

#### Windows
```
Open Task Scheduler
→ Create Basic Task
→ Trigger: Daily, 9:00 AM
→ Action: python C:\path\to\project\run.py
```

---

## File Reference

| File | Purpose |
|------|---------|
| `cosmic_cli.py` | Main interactive CLI |
| `run.py` | Pipeline orchestrator |
| `config.json` | Topic configuration |
| `scraper/web_scraper.py` | Web scraping |
| `generator/content_processor.py` | LLM integration |
| `generator/readme_builder.py` | README generation |
| `utils/git_updater.py` | Git operations |
| `helpers/colors.py` | UI colors & styling |
| `helpers/animation.py` | Terminal animations |

---

## Configuration

**config.json**
```json
{
  "topic": "Your Topic Here",
  "git_push_enabled": true
}
```

---

## Environment Variables (Optional)

```bash
# Custom LLM endpoint
export LLM_URL="http://localhost:8080/v1/chat/completions"

# Python UTF-8 encoding (Windows)
set PYTHONIOENCODING=utf-8
```

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| "ModuleNotFoundError" | `pip install -r requirements.txt` |
| "Connection refused" (LLM) | Start LLM server: `ollama serve` |
| "Permission denied" (Git) | Set up SSH: `ssh-keygen -t ed25519` |
| No articles found | Check internet, try different topic |
| README not updating | Verify git push: `git push -u origin main` |

---

## Documentation

- 📖 **Full Setup:** [INSTALLATION.md](INSTALLATION.md)
- 🧠 **LLM Setup:** [LLM_SETUP.md](LLM_SETUP.md)
- 🔗 **GitHub:** [GITHUB_SETUP.md](GITHUB_SETUP.md)
- 🆘 **Issues:** [TROUBLESHOOTING.md](TROUBLESHOOTING.md)
- 📊 **Full Details:** [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)

---

## CLI Menu Options

```
1. 🚀 Run scraper now
   → Executes full pipeline
   → Scrapes, processes, generates README, pushes to GitHub

2. 🎯 Change topic
   → Interactive topic selection
   → Saves to config.json

3. ⚙️ View current config
   → Shows topic, last run, stats

4. 📋 View last README
   → Shows previous generation summary

5. 🧹 Clear terminal
   → Clears screen, shows banner

6. 🚪 Exit
   → Closes program
```

---

## Output Files

After running scraper:

- `README.md` – Auto-generated with summary & articles
- `config.json` – Updated with last run timestamp
- GitHub commit – Automatic push with message "Automated update"

---

## Common Tasks

### View Generated README
```bash
cat README.md
```

### Check Git Status
```bash
git status
git log --oneline -5
```

### View Execution Logs
```bash
python run.py 2>&1 | tee output.log
```

### Test LLM Connection
```bash
curl http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model":"gemma-7b","messages":[{"role":"user","content":"test"}]}'
```

---

## Performance Tips

### Faster Execution
- Use smaller LLM model: `gemma:2b` instead of `7b`
- Enable GPU acceleration in LLM settings
- Increase timeout if server is slow

### Better Results
- Use more capable model: `mistral` or `yi:34b`
- Provide more articles by increasing limit
- Use specific, narrow search topics

---

## Advanced Usage

### Custom LLM URL
```bash
python run.py --llm-url "http://cloud-server:8080/v1/chat/completions"
```

### Multiple Topics Sequentially
```bash
python run.py --topic "AI"
python run.py --topic "blockchain"
python run.py --topic "ML"
```

### Skip Git for Testing
```bash
python run.py --no-git
```

### Check Last Run
```bash
cat config.json | grep last_run
```

---

## Deployment Checklist

- [ ] Install dependencies: `pip install -r requirements.txt`
- [ ] Create GitHub repo and clone locally
- [ ] Set up SSH keys for auto-push
- [ ] Configure topic in `config.json`
- [ ] Start LLM server: `ollama serve`
- [ ] Test manually: `python run.py --no-git`
- [ ] Set up cron/Task Scheduler for daily runs
- [ ] Verify README generated after first run
- [ ] Check GitHub repo shows committed files
- [ ] Monitor first 2-3 automated runs

---

## Support

**Before contacting support:**
1. Check [TROUBLESHOOTING.md](TROUBLESHOOTING.md)
2. Verify all prerequisites installed
3. Test each component individually
4. Check GitHub for similar issues

**When asking for help, provide:**
- Full error message (copy-paste)
- OS and Python version
- Steps to reproduce
- What you've already tried

---

## Additional Resources

- Python docs: https://docs.python.org/3/
- Rich library: https://rich.readthedocs.io/
- BeautifulSoup: https://www.crummy.com/software/BeautifulSoup/
- Git docs: https://git-scm.com/doc
- GitHub SSH: https://docs.github.com/en/authentication/connecting-to-github-with-ssh

---

## Version Info

- **Version:** 1.0.0
- **Release Date:** April 2026
- **Status:** Production Ready ✅
- **License:** MIT
- **Python:** 3.10+

---

**Last Updated:** April 2026
**Questions?** See full documentation in project root.

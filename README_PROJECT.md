# 🌌 Cosmic CoWork AI
## Automated News Scraper & README Generator with LLM Integration

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Status](https://img.shields.io/badge/Status-Production--Ready-brightgreen)]()

---

## 🚀 What Is Cosmic CoWork AI?

**Cosmic CoWork AI** is a fully-automated, production-ready Python system that:

1. 🌍 **Scrapes the web** for latest articles on any topic
2. 🧠 **Uses local LLM** (Gemma) to intelligently summarize and extract insights
3. 📝 **Generates beautiful README** with formatted summaries and article lists
4. 🔄 **Auto-pushes to GitHub** with intelligent commits
5. ⏰ **Runs on schedule** via cron/Task Scheduler for daily updates
6. 🎨 **Features a gorgeous CLI** with animations and neon styling

Perfect for:
- Automated knowledge bases
- Daily news digests
- Topic tracking
- Content aggregation
- Personal research dashboards

---

## ✨ Features at a Glance

### 🎯 Core Functionality
- ✅ Web scraping (HTML parsing with BeautifulSoup)
- ✅ LLM summarization (local Gemma 7B or compatible)
- ✅ Intelligent README generation
- ✅ Git auto-commit & push
- ✅ Configurable topics
- ✅ Error handling & fallbacks

### 🎨 UI/UX
- ✅ Beautiful cosmic-themed CLI
- ✅ Typing animations
- ✅ Loading spinners
- ✅ Gradient text effects
- ✅ Neon color schemes
- ✅ Startup cinematic sequence

### 🔧 Developer Features
- ✅ Fully modular architecture
- ✅ Clean separation of concerns
- ✅ Comprehensive error handling
- ✅ Extensive logging
- ✅ CLI with multiple options
- ✅ Configuration file support

---

## 📁 Project Structure

```
cosmic_ai_project/
│
├── 📄 cosmic_cli.py                 # Main CLI interface (run this!)
├── 📄 run.py                        # Pipeline orchestrator
├── 📄 config.json                   # Configuration (topic, settings)
├── 📄 requirements.txt              # Python dependencies
├── 📄 README.md                     # This file
│
├── 📂 scraper/                      # Web scraping components
│   ├── __init__.py
│   └── web_scraper.py              # Google News scraping
│
├── 📂 generator/                    # Content generation
│   ├── __init__.py
│   ├── content_processor.py        # LLM summarization
│   └── readme_builder.py           # README generation
│
├── 📂 utils/                        # Utility modules
│   ├── __init__.py
│   └── git_updater.py              # Git operations
│
├── 📂 helpers/                      # UI helpers
│   ├── __init__.py
│   ├── colors.py                   # Colors & gradients
│   └── animation.py                # Animations & effects
│
├── 📚 Documentation Files:
│   ├── INSTALLATION.md             # Detailed setup guide
│   ├── LLM_SETUP.md                # LLM configuration
│   ├── GITHUB_SETUP.md             # GitHub integration
│   ├── TROUBLESHOOTING.md          # Common issues
│   │
└── 🔧 Setup Scripts:
    ├── setup.sh                    # Linux/Mac setup
    ├── setup.bat                   # Windows setup
    └── setup_cron.sh               # Cron scheduling
```

---

## 🎯 Quick Start (5 minutes)

### 1️⃣ Install Dependencies

**Windows:**
```bash
setup.bat
```

**Linux/Mac:**
```bash
bash setup.sh
source venv/bin/activate
```

**Or manually:**
```bash
pip install -r requirements.txt
```

### 2️⃣ Verify Setup

```bash
python --version  # Should be 3.10 or higher
pip list | grep -E "rich|beautifulsoup|requests"
```

### 3️⃣ Run the CLI

```bash
python cosmic_cli.py
```

### 4️⃣ Choose Your Topic

- Select option 2 to change topic
- Choose from presets or enter custom
- Selected topic saves to `config.json`

### 5️⃣ Run the Scraper

- Select option 1 to launch scraper
- Watch the magic happen! ✨

---

## 💻 Usage Examples

### Run Through Beautiful CLI (Recommended)
```bash
python cosmic_cli.py
```

Interactive menu with full control:
- Change topics
- View config
- Browse previous summaries
- Clear terminal
- Real-time status updates

### Run Pipeline Directly

**Default topic (from config.json):**
```bash
python run.py
```

**Custom topic:**
```bash
python run.py --topic "Machine Learning"
```

**Skip git push:**
```bash
python run.py --topic "AI" --no-git
```

**Custom LLM endpoint:**
```bash
python run.py --llm-url "http://custom:8080/v1/chat/completions"
```

**Combine options:**
```bash
python run.py --topic "Blockchain" --no-git --llm-url "http://localhost:11434/v1/chat/completions"
```

---

## 🧠 Setting Up LLM (Local AI)

### Option 1: Ollama (Easiest)

```bash
# Install: https://ollama.ai/download
# Then run:
ollama pull gemma:7b
ollama serve
```

### Option 2: LM Studio

1. Download from https://lmstudio.ai/
2. Download Gemma 7B model
3. Click "Start Server"

### Option 3: Docker

```bash
docker run -p 11434:11434 ollama/ollama:latest
docker exec [container_id] ollama pull gemma:7b
```

**See [LLM_SETUP.md](LLM_SETUP.md) for detailed instructions.**

---

## 🔄 GitHub Integration

### One-Time Setup

```bash
# Create GitHub repo (see GITHUB_SETUP.md for details)
git clone git@github.com:YOUR_USERNAME/cosmic-ai.git
cd cosmic-ai
cp -r /path/to/cosmic_project/* ./
git add .
git commit -m "Initial commit: Cosmic CoWork AI"
git push
```

Once set up, the scraper auto-commits and pushes! 🚀

**See [GITHUB_SETUP.md](GITHUB_SETUP.md) for detailed instructions.**

---

## ⏰ Schedule Daily Execution

### Linux/Mac - Cron

```bash
bash setup_cron.sh
```

Or manually:
```bash
crontab -e
# Add line: 0 9 * * * cd /path/to/project && python run.py
```

### Windows - Task Scheduler

1. Open Task Scheduler
2. Create Basic Task
3. Set trigger: Daily, 9:00 AM
4. Action: `python.exe C:\path\to\project\run.py`

---

## 🛠️ Configuration

### config.json

```json
{
  "topic": "Artificial Intelligence",
  "git_push_enabled": true,
  "last_run": "2026-04-06T10:30:00"
}
```

**Edit directly to change defaults permanently.**

Command-line options override config.json:
```bash
python run.py --topic "Override Topic"
```

---

## 🌈 What Gets Generated

After running the scraper, you get:

📄 **README.md** with:
- Current topic and timestamp
- AI-generated summary (5-8 lines)
- 5 key insights
- List of source articles with links
- Basic statistics
- Beautiful markdown formatting

📊 **config.json** updated with:
- Last run timestamp
- Total runs count
- Current topic

🔗 **GitHub Commit**:
- Automatically committed if repo set up
- Commit message: "Automated update"
- All tracked in version history

---

## 🚨 Troubleshooting

### LLM Connection Issues
```bash
# Test connection
curl http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model":"gemma-7b","messages":[{"role":"user","content":"test"}]}'
```

### Git Push Fails
```bash
# Check SSH setup
ssh -T git@github.com

# Or use HTTPS and personal token
git remote set-url origin https://TOKEN@github.com/USER/REPO.git
```

### No Articles Found
- Check internet connection
- Try different search term
- Verify Google News accessible in your region

**See [TROUBLESHOOTING.md](TROUBLESHOOTING.md) for detailed solutions.**

---

## 📚 Full Documentation

- [📖 Installation Guide](INSTALLATION.md) – Detailed setup
- [🧠 LLM Setup](LLM_SETUP.md) – Configure AI engine
- [🔗 GitHub Integration](GITHUB_SETUP.md) – Set up auto-push
- [🆘 Troubleshooting](TROUBLESHOOTING.md) – Common issues

---

## 🔧 Development

### Project Architecture

**Modular Design:**
- `scraper/` – Web data collection
- `generator/` – Content processing & generation
- `utils/` – Git and utility functions
- `helpers/` – UI components and animations
- `cosmic_cli.py` – User interface layer

**Design Principles:**
- ✅ Single responsibility per module
- ✅ Comprehensive error handling
- ✅ Graceful degradation (fallbacks)
- ✅ No external dependencies beyond requirements.txt
- ✅ Cross-platform (Windows/Mac/Linux)

### Technologies Used

```
beautifulsoup4  – HTML parsing
requests        – HTTP requests  
GitPython       – Git operations
rich            – Beautiful CLI
pyfiglet        – ASCII art text
```

---

## 📊 Performance

- **Scraping:** ~5-10 seconds (depends on connection)
- **LLM Processing:** ~10-30 seconds (depends on model/GPU)
- **README Generation:** <1 second
- **Git Push:** ~5 seconds
- **Total:** ~20-45 seconds per run

---

## 🎨 Customization

### Change Colors/Theme

Edit `helpers/colors.py`:
```python
class CosmicColors:
    NEON_PURPLE = "bright_magenta"
    NEON_CYAN = "bright_cyan"
    # ... customize here
```

### Add Custom Scrapers

Extend `scraper/web_scraper.py`:
```python
class WikipediaScraper(BaseScraper):
    def scrape_topic(self, topic):
        # Your implementation
        pass
```

### Modify README Template

Edit `generator/readme_builder.py`:
```python
def build_readme(self, topic, content):
    # Customize the template here
    pass
```

---

## ⚖️ License

MIT License – Free for personal and commercial use!

---

## 🌟 Give It a Star!

If you find Cosmic CoWork AI useful, consider starring this repository! ⭐

---

## 📞 Support

### Common Questions

**Q: Do I need GPU?**
A: No, but it makes LLM processing faster. CPU works fine for Gemma 7B.

**Q: Can I use a different LLM?**
A: Yes! Any OpenAI-compatible API works. Set `--llm-url` when running.

**Q: What if I don't have internet?**
A: Scraping will fail, but README generation has fallbacks.

**Q: How do I disable git auto-push?**
A: Use `--no-git` flag or set `git_push_enabled: false` in config.json

**Q: Can it run on schedule?**
A: Yes! Use cron (Linux/Mac) or Task Scheduler (Windows).

---

## 🚀 Future Enhancements

- [ ] Web UI dashboard
- [ ] Multiple topic tracking
- [ ] Email/Slack notifications
- [ ] Sentiment analysis
- [ ] Article categorization
- [ ] Custom RSS feed support
- [ ] API endpoint
- [ ] Database integration

---

<div align="center">

### 🌌 Made with ❤️ by Cosmic CoWork AI

**Keep exploring, stay updated! 🚀**

*Automated news meets intelligent summarization meets beautiful formatting.* ✨

</div>

---

**Last Updated:** April 2026
**Version:** 1.0.0 (Production Ready)

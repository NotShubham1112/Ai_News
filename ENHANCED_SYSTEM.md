
# 🤖 AI News Live - Enhanced Article System

**Automatic AI-powered news aggregator with local LLM processing and GitHub auto-publishing**

> Your daily AI & tech news in a beautiful, auto-updating GitHub repository
> Powered by **Ollama** (Gemma 4) - runs completely on your machine, zero cloud dependencies

---

## 📋 What This Does

This system automates the entire workflow of:

1. **🔍 Scraping** - Extract latest articles from the web
2. **🧠 Analysis** - Use local AI (Gemma 4) to summarize and analyze
3. **📄 Publishing** - Generate beautiful markdown files for each article
4. **📊 Indexing** - Create a dashboard README with article links
5. **🚀 Deployment** - Auto-commit and push to GitHub
6. **⏰ Scheduling** - Runs daily without any manual work

---

## 🎯 Architecture

### Four Core Systems

```
┌─────────────────────────────────────────────────────────────┐
│  COSMIC COWORK AI - Article Processing Pipeline             │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  Input Topic (e.g., "AI News")                              │
│         ↓                                                    │
│  ┌──────────────────┐                                       │
│  │ Web Scraper      │ → Fetch articles from internet        │
│  └──────┬───────────┘                                       │
│         ↓                                                    │
│  ┌──────────────────────────────────────┐                   │
│  │ Ollama LLM Engine (Gemma 4)          │                   │
│  │ - Summarize each article             │                   │
│  │ - Generate insights                  │                   │
│  │ - Extract key points                 │                   │
│  └──────┬───────────────────────────────┘                   │
│         ↓                                                    │
│  ┌──────────────────┐                                       │
│  │ Article Manager  │ → Save individual .md files           │
│  │                  │ → Create index.json metadata          │
│  └──────┬───────────┘                                       │
│         ↓                                                    │
│  ┌──────────────────┐                                       │
│  │ README Generator │ → Create indexed README with links    │
│  └──────┬───────────┘                                       │
│         ↓                                                    │
│  ┌──────────────────┐                                       │
│  │ Git + GitHub     │ → Commit and push automatically       │
│  └──────────────────┘                                       │
│                                                              │
│  Output: Updated GitHub repository                          │
│  Files: README.md + /articles/*.md + /articles/index.json   │
└─────────────────────────────────────────────────────────────┘
```

### File Structure

```
/articles/
├── index.json                    ← Metadata for all articles
├── 5c0201e62682_neural_networks_achieve_breakthrough.md
├── 6cfdde6fe906_ai_breakthroughs_in_2026.md
└── b786d2352310_quantum_computing_reaches_new_milestone.md

README.md                        ← Main dashboard (auto-generated)
config.json                      ← Configuration & settings
```

---

## 🚀 Quick Start

### 1. Prerequisites

```bash
# Install Ollama from https://ollama.ai
# Pull the Gemma 4 model (7.2 GB)
ollama pull gemma4:e2b

# Verify it's running
curl http://localhost:11434/api/tags
```

### 2. Clone & Setup

```bash
git clone https://github.com/NotShubham1112/Ai_News.git
cd Ai_News

# Create virtual environment
python -m venv .venv_fresh
.venv_fresh\Scripts\Activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Run the Pipeline

```bash
# Full pipeline: Search → Analyze → Generate → Commit → Push
python main_cli.py all "Machine Learning"

# Or use enhanced CLI with better status
python enhanced_cli.py
```

---

## 🧠 How the AI Works

### Ollama Integration

The system uses **Gemma 4 (7.2 GB)** via Ollama for:

```python
# Summarization
summary = llm.summarize_article(title, content)
# → "Article about AI breakthroughs in neural networks..."

# Multi-article insights
insights = llm.generate_insights(articles)
# → ["Trend 1: ...", "Trend 2: ...", "Trend 3: ..."]
```

### Local Processing

- **Privacy**: No data sent to cloud services
- **Speed**: Local processing on your hardware
- **Cost**: Completely free (no API fees)
- **Control**: 100% yours to modify and customize

---

## 📚 Article Structure

### Individual Article Template

Each article gets its own markdown file:

```markdown
# Article Title

**Source:** [Source Name](article-url)  
**Date:** 2026-04-06  
**Article ID:** `5c0201e62682`

---

## 📰 Summary

[AI-generated summary of the article]

---

## 📖 Full Content

[Complete article text]

---

## 🔗 Original Source

[Read original article →](url)
```

### Article Index (JSON)

```json
[
  {
    "id": "5c0201e62682",
    "title": "Neural Networks Achieve Breakthrough",
    "url": "https://...",
    "source": "AI Research",
    "summary": "AI-generated summary...",
    "date": "2026-04-06T22:09:21"
  }
]
```

---

## 🎯 Commands

### Main CLI

```bash
# Full pipeline
python main_cli.py all "Topic"

# Individual steps
python main_cli.py scrape "Topic"      # Fetch articles
python main_cli.py update              # Generate README
python main_cli.py push                # Commit & push
python main_cli.py status              # System status
python main_cli.py schedule --time 09:00

# Options
--max-results N    # Limit articles (default 10)
--no-push         # Skip git push
```

### Enhanced CLI

```bash
# Test system
python test_enhanced.py

# Check LLM status
python enhanced_cli.py
```

---

## 📊 Configuration

Edit `config.json`:

```json
{
  "topic": "AI News",
  "last_run": "2026-04-06T21:47:38",
  "git_push_enabled": true
}
```

---

## ⏰ Daily Automation

### Windows Task Scheduler

Automatic daily runs are set up with:

```
Task: CosmicDailyUpdate
Time: 09:00 AM 
Action: python main_cli.py all "Your Topic"
```

This runs without any manual intervention!

---

## 🛠️ System Components

### 1. **Articles Manager** (`articles_manager.py`)
- Saves individual article markdown files
- Maintains indexed JSON metadata
- Generates index READMEs
- Provides statistics and analytics

### 2. **LLM Engine** (`llm_engine.py`)
- Ollama HTTP client
- Local model integration
- Graceful fallback if model unavailable
- Summarization and insight generation

### 3. **Enhanced CLI** (`enhanced_cli.py`)
- Wraps existing pipeline
- Integrates article management
- LLM processing
- Status reporting

### 4. **Banners** (`helpers/banners.py`)
- Beautiful ASCII art
- Pipeline headers
- Status displays
- Success messages

---

## 📶 System Status

Check health with:

```bash
python main_cli.py status
```

Output shows:
- Git repository status
- MCP server availability
- Ollama LLM status
- Article manager statistics
- Current topic & settings

---

## 🔧 Troubleshooting

### Ollama Not Running

```
⚠️ Ollama not running at http://localhost:11434

Solution:
1. Download Ollama from https://ollama.ai
2. Install and start the application
3. Run: ollama pull gemma4:e2b
4. Verify: curl http://localhost:11434/api/tags
```

### Article Files Not Generating

Check logs and ensure:
- `articles/` directory exists
- Write permissions on folder
- JSON index file is valid

### Git Push Failing

```bash
# Check remote configuration
git remote -v

# Add if missing
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPO.git

# Test with
git push origin master
```

---

## 📈 Analytics

The system tracks:
- Total articles generated
- Unique sources
- Days active
- Articles per week
- AI processing timestamps

View with:

```bash
python -c "from articles_manager import ArticleManager; 
m = ArticleManager();
print(m.get_stats())"
```

---

## 🚀 Advanced Usage

### Custom Topics

Create daily updates for multiple topics:

```bash
# Add custom schedule
python main_cli.py schedule --time 14:00
```

Then modify Windows Task to run for different topics.

### Custom Model

Change Ollama model:

```python
from llm_engine import initialize_ollama
llm = initialize_ollama(model="mistral:latest")
```

### Webhook Notifications

Extend `commit_push.py` to send notifications on successful updates.

---

## 📦 Requirements

- Python 3.10+
- Ollama with Gemma 4 (7.2 GB locally)
- Git
- GitHub account

### Dependencies

```
beautifulsoup4==4.12.2
requests==2.31.0
rich==13.7.0
pyfiglet==0.8.post1
GitPython==3.1.40
lxml==5.1.0
```

---

## 🎨 Customization

### Modify Article Template

Edit in `articles_manager.py`, `_generate_article_markdown()` method

### Change Banner Style

Edit `helpers/banners.py` for custom ASCII art

### Adjust LLM Prompts

Modify `llm_engine.py` for different summarization styles

---

## 🤝 Contributing

Feel free to:
- Add new article sources
- Improve LLM prompts
- Add more templates
- Extend scheduling

---

## 📄 License

MIT License - Use freely for any purpose

---

## 🎯 Next Steps

1. ✅ Install Ollama and Gemma 4
2. ✅ Run first pipeline: `python main_cli.py all "Your Topic"`
3. ✅ Check generated articles in `/articles/`
4. ✅ Review main README with AI insights
5. ✅ Set up daily automation: `python main_cli.py schedule`
6. ✅ Push to your GitHub repository
7. ✅ Sit back as your repo updates automatically!

---

**Built with ❤️ using Cosmic CoWork AI**  
*Auto-updated daily with local AI, zero cloud dependencies*

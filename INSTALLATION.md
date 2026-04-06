# Cosmic CoWork AI - Automated Scraper & README Generator

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

🌌 **Cosmic CoWork AI** – Automated news scraper with LLM integration and GitHub automation.

## ✨ Features

- 🚀 **Automated News Scraping** – Fetches latest articles on any topic
- 🧠 **LLM Integration** – Summarizes and generates insights using local Gemma model
- 📝 **Auto-Generated README** – Creates beautiful markdown documentation
- 🔄 **Git Automation** – Auto-commits and pushes to GitHub
- 🌈 **Cosmic CLI** – Beautiful terminal UI with animations
- ⏰ **Scheduled Execution** – Can run daily via cron jobs

## 🎯 Quick Start

### Prerequisites

- Python 3.10 or higher
- Git installed and configured
- GitHub repository (for auto-push)
- Local LLM running on `http://localhost:8080` (optional, will fallback)

### Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd github_fetcher
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure your topic in `config.json`:
```json
{
  "topic": "Artificial Intelligence"
}
```

### Usage

#### Run through CLI (Recommended)
```bash
python cosmic_cli.py
```

#### Run pipeline directly
```bash
python run.py --topic "Machine Learning"
```

#### Skip git operations
```bash
python run.py --topic "AI" --no-git
```

#### Custom LLM endpoint
```bash
python run.py --llm-url "http://custom-server:8080/v1/chat/completions"
```

## 📁 Project Structure

```
project/
├── cosmic_cli.py              # Main CLI interface
├── run.py                     # Pipeline orchestrator
├── config.json               # Configuration file
├── README.md                 # Auto-generated documentation
├── requirements.txt          # Python dependencies
│
├── scraper/
│   ├── __init__.py
│   └── web_scraper.py       # Web scraping module
│
├── generator/
│   ├── __init__.py
│   ├── content_processor.py  # LLM summarization
│   └── readme_builder.py     # README generation
│
├── utils/
│   ├── __init__.py
│   └── git_updater.py       # Git operations
│
└── helpers/
    ├── __init__.py
    ├── colors.py            # Color & gradient utilities
    └── animation.py         # Animation effects
```

## 🔧 Configuration

### config.json Options

```json
{
  "topic": "Your Topic Here",
  "git_push_enabled": true,
  "last_run": "2026-04-06T10:30:00"
}
```

## ⏰ Scheduling with Cron

To run daily at 9 AM:

```bash
0 9 * * * cd /path/to/project && python run.py
```

For Windows Task Scheduler:
```
python C:\path\to\project\run.py
```

## 🧠 LLM Setup

The project expects a local LLM API at `http://localhost:8080/v1/chat/completions`.

### Option 1: Using e2b Sandbox
```bash
e2b run -p 8080 --model gemma-7b
```

### Option 2: Using Ollama
```bash
ollama run gemma:7b
ollama serve --api-server http://localhost:8080
```

### Option 3: Using LM Studio
- Download LM Studio
- Select Gemma 7B model
- Start server on port 8080

## 📊 How It Works

1. **Scraping** → Fetches latest articles on your topic
2. **Summarization** → Sends articles to local LLM
3. **Generation** → Creates formatted README with insights
4. **Git Sync** → Auto-commits and pushes to GitHub

## 🌈 CLI Features

- 🎨 Beautiful neon gradient UI
- ✨ Typing animations
- 🌟 Loading spinners
- 🔮 Startup cinematic sequence
- 📊 Real-time status updates

## 🛠️ Development

### Project Dependencies

- `beautifulsoup4` – HTML parsing
- `requests` – HTTP requests
- `GitPython` – Git operations
- `rich` – Beautiful terminal output
- `pyfiglet` – ASCII art text

### Running Tests

```bash
python -m pytest tests/
```

## ⚠️ Troubleshooting

### LLM Connection Failed
- Check if LLM server is running
- Verify port 8080 is accessible
- Check firewall settings

### Git Push Failed
- Verify SSH keys are configured
- Check GitHub repository access
- Ensure branch exists on remote

### No Articles Found
- Verify internet connection
- Try different search topic
- Check if Google News is accessible in your region

## 📝 License

MIT License – Feel free to use and modify!

## 🚀 Future Enhancements

- [ ] Multiple topic support
- [ ] Custom scraper backends
- [ ] Email notifications
- [ ] Web dashboard
- [ ] Article categorization
- [ ] Sentiment analysis

---

*Made with ❤️ by Cosmic CoWork AI*
🌌 Keep exploring, stay updated! 🚀

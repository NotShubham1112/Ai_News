# Cosmic CoWork AI - Complete Documentation

## Project Overview

A production-ready agentic system that automates web scraping, README generation, and GitHub updates with a cosmic-themed CLI.

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                      CLI Layer (main_cli.py)                   │
│  ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐   │
│  │  scrape │ │ update  │ │  push   │ │   all   │ │ schedule│   │
│  └────┬────┘ └────┬────┘ └────┬────┘ └────┬────┘ └────┬────┘   │
└───────┼─────────────┼───────────┼───────────┼───────────┼───────┘
        │             │           │           │           │
        ▼             ▼           ▼           ▼           ▼
┌─────────────────────────────────────────────────────────────────┐
│                      Skills Layer                               │
│  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────┐   │
│  │  SearchAndScrape │  │ GenerateMarkdown │  │ WriteToFile  │   │
│  └──────────────────┘  └──────────────────┘  └──────────────┘   │
│  ┌──────────────────┐  ┌──────────────────┐                    │
│  │  CommitAndPush   │  │ RunDailyScheduler│                    │
│  └──────────────────┘  └──────────────────┘                    │
└─────────────────────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────────────────┐
│                    MCP Adapters Layer                           │
│  ┌────────────┐ ┌────────────┐ ┌────────────┐ ┌────────────┐  │
│  │ WebSearch  │ │  Browser   │ │ Filesystem │ │    Git     │  │
│  └────────────┘ └────────────┘ └────────────┘ └────────────┘  │
│  ┌────────────┐ ┌────────────┐ ┌────────────┐                │
│  │  Markdown  │ │   Shell    │ │ Scheduler  │                │
│  └────────────┘ └────────────┘ └────────────┘                │
└─────────────────────────────────────────────────────────────────┘
```

## Commands

### scrape <topic>
```bash
python main_cli.py scrape "Machine Learning"
```

Searches web for articles on the topic and scrapes content.

**Output:**
- Structured data with articles, keywords, sources
- Cached to `.cache/scrape_data.json`

### update
```bash
python main_cli.py update
```

Generates README from previously scraped data.

**Output:**
- `README.md` file
- Backup in `.backups/`

### push
```bash
python main_cli.py push
```

Commits README.md and pushes to GitHub.

**Output:**
- Git commit
- Push to origin/main

### all <topic>
```bash
python main_cli.py all "Artificial Intelligence"
```

Full pipeline: scrape → generate → commit → push

### status
```bash
python main_cli.py status
```

Shows system status and MCP adapter connections.

### schedule
```bash
python main_cli.py schedule --time 09:00
```

Sets up daily automation.

## Configuration

### config.json
```json
{
  "topic": "Artificial Intelligence",
  "last_run": "2024-01-01T12:00:00",
  "git_push_enabled": true
}
```

### mcp_config.json
Configure MCP servers (see MCP_SERVERS.md)

## Project Structure

```
github_fetcher/
├── main_cli.py              # Main CLI entry point
├── config.json              # Configuration
├── mcp_config.json          # MCP server config
├── requirements.txt         # Dependencies
│
├── skills/                  # Agent skills
│   ├── __init__.py
│   ├── base.py             # BaseSkill class
│   ├── search_scrape.py    # Skill 1
│   ├── generate_markdown.py # Skill 2
│   ├── write_file.py       # Skill 3
│   ├── commit_push.py      # Skill 4
│   └── scheduler.py        # Skill 5
│
├── mcp_adapters/           # MCP adapters
│   ├── __init__.py
│   ├── base_adapter.py
│   ├── web_search_adapter.py
│   ├── browser_adapter.py
│   ├── filesystem_adapter.py
│   ├── git_adapter.py
│   └── markdown_adapter.py
│
├── templates/              # README templates
│   ├── __init__.py
│   ├── default_template.py
│   ├── minimal_template.py
│   └── detailed_template.py
│
├── scraper/               # Legacy scraper
├── generator/             # Legacy generator
├── utils/                 # Utilities
├── helpers/               # Helper modules
└── cosmic_cli.py          # Legacy CLI
```

## Installation

```bash
# Clone repository
git clone <repository>
cd github_fetcher

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt

# Run
python main_cli.py
```

## Usage Examples

### Basic Usage

```bash
# Interactive mode
python main_cli.py

# Scrape specific topic
python main_cli.py scrape "Blockchain Technology"

# Generate README
python main_cli.py update

# Push to GitHub
python main_cli.py push

# Full pipeline
python main_cli.py all "Quantum Computing"
```

### Advanced Usage

```bash
# Scrape with custom max results
python main_cli.py scrape "Cloud Computing" --max-results 20

# Full pipeline without push
python main_cli.py all "Data Science" --no-push

# Schedule daily at 2 PM
python main_cli.py schedule --time 14:00
```

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `MCP_WEB_SEARCH_ENGINE` | Search engine | `google` |
| `MCP_BROWSER_HEADLESS` | Headless mode | `true` |
| `MCP_GIT_AUTHOR_NAME` | Git author | `Cosmic CoWork AI` |
| `GIT_TOKEN` | GitHub token | None |

## Features

### Web Scraping
- ✅ Google News RSS integration
- ✅ Multiple source support
- ✅ Keyword extraction
- ✅ Content cleaning
- ✅ Rate limiting

### README Generation
- ✅ Professional templates
- ✅ Markdown formatting
- ✅ Statistics generation
- ✅ Auto-timestamp
- ✅ Multiple styles (default/minimal/detailed)

### Git Automation
- ✅ Automatic staging
- ✅ Timestamped commits
- ✅ Remote push
- ✅ Status checking
- ✅ Error handling

### Scheduling
- ✅ Windows Task Scheduler
- ✅ Linux/Mac cron jobs
- ✅ Flexible timing
- ✅ Task management

### CLI Features
- ✅ Cosmic ASCII art
- ✅ Neon gradient colors
- ✅ Progress animations
- ✅ Rich console output
- ✅ Interactive mode

## MCP Integration

The system integrates with MCP servers but includes built-in fallbacks:

### With MCP Servers
```
CLI → Skills → MCP Adapters → MCP Servers → Services
```

### Without MCP Servers
```
CLI → Skills → Built-in Adapters → Direct APIs
```

## Troubleshooting

### Common Issues

**Issue:** No articles found
- **Solution:** Check internet connection, verify topic is specific enough

**Issue:** Git push fails
- **Solution:** Ensure repository has remote configured, check credentials

**Issue:** Schedule doesn't work
- **Solution:** Run as administrator (Windows) or check cron permissions (Linux/Mac)

## API Reference

### Skills API

```python
from skills.search_scrape import SearchAndScrapeSkill
from skills.generate_markdown import GenerateMarkdownSkill
from skills.write_file import WriteToFileSkill
from skills.commit_push import CommitAndPushSkill

# Scrape
scrape = SearchAndScrapeSkill()
result = scrape.execute(topic="AI", max_results=10)

# Generate
generate = GenerateMarkdownSkill()
result = generate.execute(data=scrape_result.data)

# Write
write = WriteToFileSkill()
result = write.execute(content=markdown, filepath="README.md")

# Commit
commit = CommitAndPushSkill()
result = commit.execute(files=["README.md"], push=True)
```

### MCP Adapters API

```python
from mcp_adapters.web_search_adapter import WebSearchAdapter

adapter = WebSearchAdapter()
result = adapter.search({'query': 'Python', 'num_results': 5})
```

## Testing

```bash
# Run tests
pytest tests/

# Test specific skill
python -m pytest tests/test_search_scrape.py -v
```

## Contributing

1. Fork repository
2. Create feature branch
3. Add tests
4. Submit PR

## License

MIT License - See LICENSE file

## Support

- Documentation: See `.md` files
- Issues: GitHub Issues
- Discussions: GitHub Discussions

## Acknowledgments

- Rich library for beautiful CLI
- BeautifulSoup for web scraping
- MCP protocol for AI integration

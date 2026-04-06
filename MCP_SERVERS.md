# MCP Server Integration Guide

This document explains how to set up and configure the MCP (Model Context Protocol) servers used by Cosmic CoWork AI.

## Overview

MCP servers provide standardized interfaces for:
- **web-search** - Internet search capabilities
- **browser** - Web scraping and content extraction
- **filesystem** - File read/write operations
- **git** - Git automation
- **markdown** - Markdown processing
- **shell** - Shell command execution
- **scheduler** - Task scheduling

## Required MCP Servers

### 1. Web Search MCP Server

**Purpose:** Search the internet for articles and content

**Configuration:**
```json
{
  "mcpServers": {
    "web-search": {
      "command": "python",
      "args": ["-m", "mcp.server.web_search"],
      "env": {
        "SEARCH_ENGINE": "google",
        "MAX_RESULTS": "10"
      }
    }
  }
}
```

**Alternative:** Our system includes a built-in adapter that uses Google News RSS when MCP server is not available.

### 2. Browser MCP Server

**Purpose:** Scrape web pages and extract content

**Configuration:**
```json
{
  "mcpServers": {
    "browser": {
      "command": "python",
      "args": ["-m", "mcp.server.browser"],
      "env": {
        "HEADLESS": "true",
        "TIMEOUT": "30"
      }
    }
  }
}
```

**Fallback:** Uses `requests` + `BeautifulSoup` when MCP unavailable.

### 3. Filesystem MCP Server

**Purpose:** Read/write files to disk

**Configuration:**
```json
{
  "mcpServers": {
    "filesystem": {
      "command": "python",
      "args": ["-m", "mcp.server.filesystem", "."],
      "env": {}
    }
  }
}
```

**Note:** Built-in adapter available in `mcp_adapters/filesystem_adapter.py`

### 4. Git MCP Server

**Purpose:** Git operations (add, commit, push)

**Configuration:**
```json
{
  "mcpServers": {
    "git": {
      "command": "python",
      "args": ["-m", "mcp.server.git"],
      "env": {
        "GIT_AUTHOR_NAME": "Cosmic CoWork AI",
        "GIT_AUTHOR_EMAIL": "cosmic@automation.local"
      }
    }
  }
}
```

**Alternative:** Direct git command execution via subprocess.

### 5. Markdown MCP Server

**Purpose:** Markdown processing and validation

**Configuration:**
```json
{
  "mcpServers": {
    "markdown": {
      "command": "python",
      "args": ["-m", "mcp.server.markdown"],
      "env": {}
    }
  }
}
```

**Built-in:** Markdown processing available in `mcp_adapters/markdown_adapter.py`

### 6. Shell MCP Server (Optional)

**Purpose:** Execute shell commands

**Configuration:**
```json
{
  "mcpServers": {
    "shell": {
      "command": "python",
      "args": ["-m", "mcp.server.shell"],
      "env": {
        "ALLOWED_COMMANDS": "git,python,echo,ls,cat"
      }
    }
  }
}
```

### 7. Scheduler MCP Server (Optional)

**Purpose:** Schedule recurring tasks

**Configuration:**
```json
{
  "mcpServers": {
    "scheduler": {
      "command": "python",
      "args": ["-m", "mcp.server.scheduler"],
      "env": {
        "DEFAULT_TIME": "09:00"
      }
    }
  }
}
```

**Built-in:** Platform-specific scheduling (cron/Task Scheduler) in `skills/scheduler.py`

## MCP Fallback Strategy

Our system is designed with **graceful degradation**:

1. **Primary:** Try MCP server if available
2. **Secondary:** Use built-in adapters with direct implementations
3. **Tertiary:** Use alternative APIs or methods

### Example Fallback Chain

```python
# 1. Try MCP
result = mcp_adapters.web_search.search(topic)

# 2. Fallback to built-in adapter
if not result.success:
    result = built_in_scraper.search(topic)

# 3. Final fallback to alternative method
if not result.success:
    result = alternative_search_method(topic)
```

## Installation

### Option 1: Using Claude Code MCP Support

If using Claude Code, MCP servers can be configured in settings:

```json
{
  "mcpServers": {
    "web-search": {
      "command": "python",
      "args": ["-m", "mcp.server.web_search"]
    }
  }
}
```

### Option 2: Standalone MCP Servers

Install MCP server packages:

```bash
pip install mcp-server-web-search
pip install mcp-server-browser
pip install mcp-server-filesystem
pip install mcp-server-git
pip install mcp-server-markdown
```

### Option 3: No MCP Servers (Built-in Only)

The system works without MCP servers using built-in adapters:

```bash
python main_cli.py all "Your Topic"
```

## Testing MCP Connections

```python
from mcp_adapters.web_search_adapter import WebSearchAdapter
from mcp_adapters.browser_adapter import BrowserAdapter

# Test web search
web = WebSearchAdapter()
print(f"Web Search connected: {web.connect()}")

# Test browser
browser = BrowserAdapter()
print(f"Browser connected: {browser.connect()}")
```

## Troubleshooting

### MCP Server Not Found

**Error:** `ModuleNotFoundError: No module named 'mcp.server.xxx'`

**Solution:** System uses built-in adapters automatically. No action needed.

### Connection Refused

**Error:** `Connection refused to MCP server`

**Solution:** Check if MCP server is running or use built-in adapters.

### Permission Denied

**Error:** `Permission denied when accessing MCP server`

**Solution:** Ensure proper file permissions and environment variables.

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `MCP_WEB_SEARCH_ENGINE` | Search engine to use | `google` |
| `MCP_BROWSER_HEADLESS` | Run browser headless | `true` |
| `MCP_GIT_AUTHOR_NAME` | Git commit author | `Cosmic CoWork AI` |
| `MCP_SCHEDULER_TIME` | Default schedule time | `09:00` |

## Integration with Skills

Each skill uses MCP adapters:

```python
from skills.search_scrape import SearchAndScrapeSkill
from mcp_adapters.web_search_adapter import WebSearchAdapter
from mcp_adapters.browser_adapter import BrowserAdapter

# Initialize with MCP adapters
skill = SearchAndScrapeSkill()
skill.web_search = WebSearchAdapter()
skill.browser = BrowserAdapter()

# Execute
result = skill.execute(topic="Machine Learning")
```

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     Skills Layer                             │
│  ┌──────────────┐ ┌──────────────┐ ┌──────────────┐          │
│  │   Search     │ │  Generate    │ │    Write     │          │
│  │   & Scrape   │ │  Markdown    │ │    File      │          │
│  └──────┬───────┘ └──────┬───────┘ └──────┬───────┘          │
└─────────┼──────────────────┼──────────────────┼────────────────┘
          │                  │                  │
          ▼                  ▼                  ▼
┌─────────────────────────────────────────────────────────────┐
│                    MCP Adapters Layer                      │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐       │
│  │   Web    │ │ Browser  │ │Filesystem│ │   Git    │       │
│  │  Search  │ │          │ │          │ │          │       │
│  └────┬─────┘ └────┬─────┘ └────┬─────┘ └────┬─────┘       │
└───────┼────────────┼────────────┼────────────┼────────────┘
        │            │            │            │
        ▼            ▼            ▼            ▼
┌─────────────────────────────────────────────────────────────┐
│                     MCP Servers Layer                        │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐       │
│  │   MCP    │ │   MCP    │ │   MCP    │ │   MCP    │       │
│  │  Server  │ │  Server  │ │  Server  │ │  Server  │       │
│  │ web-search│ │ browser  │ │filesystem│ │   git    │       │
│  └──────────┘ └──────────┘ └──────────┘ └──────────┘       │
└─────────────────────────────────────────────────────────────┘
```

## Support

For MCP server issues:
1. Check MCP documentation: https://modelcontextprotocol.io
2. Use built-in adapters (no MCP required)
3. Configure fallback in `mcp_config.json`

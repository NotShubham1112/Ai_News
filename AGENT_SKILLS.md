# Agent Skills Documentation

This document describes the agentic skills implemented in Cosmic CoWork AI.

## Skill Architecture

```
skills/
├── __init__.py           # Package exports
├── base.py               # BaseSkill class
├── search_scrape.py      # Skill 1: SearchAndScrape
├── generate_markdown.py  # Skill 2: GenerateMarkdown
├── write_file.py         # Skill 3: WriteToFile
├── commit_push.py        # Skill 4: CommitAndPush
└── scheduler.py          # Skill 5: RunDailyScheduler
```

## Skill 1: SearchAndScrape

**File:** `skills/search_scrape.py`

**Purpose:** Search the web and scrape article content

### Capabilities
- Web search using Google News RSS
- Content extraction from URLs
- Keyword extraction
- Data point identification
- Duplicate removal

### Usage

```python
from skills.search_scrape import SearchAndScrapeSkill

skill = SearchAndScrapeSkill()
result = skill.execute(
    topic="Machine Learning",
    max_results=10
)

if result.success:
    data = result.data
    print(f"Found {data['article_count']} articles")
    print(f"Keywords: {data['keywords']}")
```

### Output Format

```python
{
    'topic': 'Machine Learning',
    'article_count': 10,
    'articles': [
        {
            'title': 'Article Title',
            'url': 'https://...',
            'source': 'Source Name',
            'content': 'Full text...',
            'summary': 'First 500 chars...',
            'data_points': ['Author: John', 'Published: 2024-01-01'],
            'scraped_at': '2024-01-01 12:00:00'
        }
    ],
    'keywords': ['ai', 'neural', 'data'],
    'sources': ['Source1', 'Source2'],
    'timestamp': '2024-01-01 12:00:00',
    'status': 'success'
}
```

## Skill 2: GenerateMarkdown

**File:** `skills/generate_markdown.py`

**Purpose:** Generate professional README from scraped data

### Capabilities
- Multi-section README generation
- Automatic summary creation
- Key insights extraction
- Table formatting
- Statistics generation

### Usage

```python
from skills.generate_markdown import GenerateMarkdownSkill

skill = GenerateMarkdownSkill()
result = skill.execute(
    data=scrape_result.data,
    template="default"
)

if result.success:
    markdown = result.data['markdown']
    print(f"Generated {result.data['word_count']} words")
```

### Templates

- **default** - Professional full-featured README
- **minimal** - Simple clean output
- **detailed** - Comprehensive analysis

## Skill 3: WriteToFile

**File:** `skills/write_file.py`

**Purpose:** Write content to filesystem

### Capabilities
- Write files with backup
- Append to existing files
- Automatic directory creation
- File size formatting
- Read file contents

### Usage

```python
from skills.write_file import WriteToFileSkill

skill = WriteToFileSkill()
result = skill.execute(
    content=markdown_content,
    filepath="README.md",
    backup=True
)

if result.success:
    print(f"Wrote {result.data['size_formatted']}")
```

## Skill 4: CommitAndPush

**File:** `skills/commit_push.py`

**Purpose:** Automate git operations

### Capabilities
- Stage files
- Create commits
- Push to remote
- Get repository status
- Setup remote repositories

### Usage

```python
from skills.commit_push import CommitAndPushSkill

skill = CommitAndPushSkill()

# Full pipeline
result = skill.execute(
    message="Auto-update: Daily refresh",
    files=["README.md"],
    branch="main",
    push=True
)

# Get status
status = skill.get_repo_status()
```

## Skill 5: RunDailyScheduler

**File:** `skills/scheduler.py`

**Purpose:** Schedule daily automation

### Capabilities
- Windows Task Scheduler integration
- Linux/Mac cron job setup
- Task removal
- Task listing
- Cross-platform support

### Usage

```python
from skills.scheduler import RunDailySchedulerSkill

skill = RunDailySchedulerSkill()

# Setup daily at 9:00 AM
result = skill.execute(
    command="python main_cli.py all",
    time="09:00",
    task_name="CosmicDailyUpdate"
)

# List tasks
tasks = skill.list_scheduled_tasks()

# Remove
skill.remove_scheduled_task("CosmicDailyUpdate")
```

## Skill Base Class

**File:** `skills/base.py`

### BaseSkill Features

```python
from skills.base import BaseSkill, SkillResult

class MySkill(BaseSkill):
    def __init__(self, console=None):
        super().__init__(console)
        self.skill_name = "MySkill"
        self.version = "1.0.0"

    def execute(self, **kwargs) -> SkillResult:
        try:
            # Your logic here
            self.log_info("Starting operation...")

            # Do work
            data = self._process()

            self.log_success("Operation complete!")

            return SkillResult(
                success=True,
                data=data,
                message="Success message"
            )

        except Exception as e:
            self.log_error(f"Failed: {e}")
            return SkillResult(
                success=False,
                error=str(e)
            )
```

### SkillResult Properties

- `success` - Boolean indicating success
- `data` - Dictionary of result data
- `message` - Success message
- `error` - Error message if failed
- `timestamp` - ISO timestamp of execution

## Skill Integration in CLI

```python
class CosmicCLI:
    def __init__(self):
        self.skills = {
            'search_scrape': SearchAndScrapeSkill(),
            'generate_markdown': GenerateMarkdownSkill(),
            'write_file': WriteToFileSkill(),
            'commit_push': CommitAndPushSkill(),
            'scheduler': RunDailySchedulerSkill(),
        }

    def cmd_all(self, topic):
        # Step 1: Scrape
        scrape_result = self.skills['search_scrape'].execute(topic=topic)

        # Step 2: Generate
        gen_result = self.skills['generate_markdown'].execute(data=scrape_result.data)

        # Step 3: Write
        write_result = self.skills['write_file'].execute(content=gen_result.data['markdown'])

        # Step 4: Commit
        commit_result = self.skills['commit_push'].execute(files=["README.md"])
```

## Error Handling

All skills follow consistent error handling:

```python
result = skill.execute(...)

if result.success:
    # Handle success
    data = result.data
else:
    # Handle error
    error = result.error
    logger.error(f"Skill failed: {error}")
```

## Logging

Skills provide rich console output:

```python
self.log_info("Information message")
self.log_success("Success message")
self.log_error("Error message")
self.log_warning("Warning message")
```

## Testing Skills

```python
import pytest
from skills.search_scrape import SearchAndScrapeSkill

def test_search_scrape():
    skill = SearchAndScrapeSkill()
    result = skill.execute(topic="Python Programming")

    assert result.success
    assert 'articles' in result.data
    assert result.data['article_count'] > 0
```

## MCP Integration

Skills use MCP adapters when available:

```python
class SearchAndScrapeSkill(BaseSkill):
    def __init__(self, console=None):
        super().__init__(console)
        from mcp_adapters.web_search_adapter import WebSearchAdapter
        from mcp_adapters.browser_adapter import BrowserAdapter

        self.web_search = WebSearchAdapter()
        self.browser = BrowserAdapter()
```

## Skill Versioning

Each skill has version tracking:

```python
self.skill_name = "SearchAndScrape"
self.version = "2.0.0"
```

Versions follow semantic versioning:
- Major: Breaking changes
- Minor: New features
- Patch: Bug fixes

## Extending Skills

To create a new skill:

1. Create file: `skills/my_skill.py`
2. Inherit from `BaseSkill`
3. Implement `execute()` method
4. Return `SkillResult`
5. Add to `skills/__init__.py`

Example:

```python
"""My Custom Skill"""
from .base import BaseSkill, SkillResult

class MyCustomSkill(BaseSkill):
    def __init__(self, console=None):
        super().__init__(console)
        self.skill_name = "MyCustomSkill"
        self.version = "1.0.0"

    def execute(self, param: str, **kwargs) -> SkillResult:
        try:
            # Your logic
            return SkillResult(success=True, data={"result": param})
        except Exception as e:
            return SkillResult(success=False, error=str(e))
```

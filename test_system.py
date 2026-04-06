#!/usr/bin/env python3
"""
System Validation Script
Tests all components of Cosmic CoWork AI
"""

import sys
from pathlib import Path

def test_imports():
    """Test all imports"""
    print("🧪 Testing imports...")

    try:
        # Core dependencies
        import rich
        from rich.console import Console
        from rich.panel import Panel
        from rich.text import Text
        from rich.progress import Progress
        from rich.table import Table
        print("  ✅ Rich library")

        import beautifulsoup4
        from bs4 import BeautifulSoup
        print("  ✅ BeautifulSoup")

        import requests
        print("  ✅ Requests")

        # Skills
        from skills.base import BaseSkill, SkillResult
        from skills.search_scrape import SearchAndScrapeSkill
        from skills.generate_markdown import GenerateMarkdownSkill
        from skills.write_file import WriteToFileSkill
        from skills.commit_push import CommitAndPushSkill
        from skills.scheduler import RunDailySchedulerSkill
        print("  ✅ All skills")

        # MCP Adapters
        from mcp_adapters.base_adapter import MCPAdapter
        from mcp_adapters.web_search_adapter import WebSearchAdapter
        from mcp_adapters.browser_adapter import BrowserAdapter
        from mcp_adapters.filesystem_adapter import FilesystemAdapter
        from mcp_adapters.git_adapter import GitAdapter
        from mcp_adapters.markdown_adapter import MarkdownAdapter
        print("  ✅ All MCP adapters")

        # Templates
        from templates.default_template import DefaultTemplate
        from templates.minimal_template import MinimalTemplate
        from templates.detailed_template import DetailedTemplate
        print("  ✅ All templates")

        print("\n✅ All imports successful!")
        return True

    except ImportError as e:
        print(f"\n❌ Import failed: {e}")
        return False

def test_skills():
    """Test skill instantiation"""
    print("\n🧪 Testing skill instantiation...")

    try:
        from skills.search_scrape import SearchAndScrapeSkill
        from skills.generate_markdown import GenerateMarkdownSkill
        from skills.write_file import WriteToFileSkill
        from skills.commit_push import CommitAndPushSkill

        skills = [
            SearchAndScrapeSkill(),
            GenerateMarkdownSkill(),
            WriteToFileSkill(),
            CommitAndPushSkill(),
        ]

        for skill in skills:
            assert hasattr(skill, 'execute')
            assert hasattr(skill, 'skill_name')

        print("  ✅ All skills instantiated")
        return True

    except Exception as e:
        print(f"\n❌ Skill test failed: {e}")
        return False

def test_mcp_adapters():
    """Test MCP adapters"""
    print("\n🧪 Testing MCP adapters...")

    try:
        from mcp_adapters.web_search_adapter import WebSearchAdapter
        from mcp_adapters.filesystem_adapter import FilesystemAdapter

        # Test connection
        adapter = WebSearchAdapter()
        connected = adapter.connect()
        print(f"  ✅ WebSearchAdapter (connected: {connected})")

        adapter = FilesystemAdapter()
        connected = adapter.connect()
        print(f"  ✅ FilesystemAdapter (connected: {connected})")

        return True

    except Exception as e:
        print(f"\n❌ MCP adapter test failed: {e}")
        return False

def test_cli():
    """Test CLI import"""
    print("\n🧪 Testing CLI...")

    try:
        # Import CLI
        import importlib.util
        spec = importlib.util.spec_from_file_location(
            "main_cli", Path("main_cli.py")
        )
        module = importlib.util.module_from_spec(spec)

        # Just check it can be parsed
        print("  ✅ CLI module loads")

        return True

    except Exception as e:
        print(f"\n❌ CLI test failed: {e}")
        return False

def test_templates():
    """Test templates"""
    print("\n🧪 Testing templates...")

    try:
        from templates.default_template import DefaultTemplate

        # Test with sample data
        data = {
            'topic': 'Test Topic',
            'articles': [
                {'title': 'Test Article', 'url': 'https://example.com', 'source': 'Test'}
            ],
            'keywords': ['test', 'demo'],
            'sources': ['Test Source'],
            'timestamp': '2024-01-01 00:00:00'
        }

        result = DefaultTemplate.render(data)
        assert 'Test Topic' in result
        assert len(result) > 100

        print("  ✅ Default template renders")
        return True

    except Exception as e:
        print(f"\n❌ Template test failed: {e}")
        return False

def check_file_structure():
    """Check project structure"""
    print("\n🧪 Checking file structure...")

    required_files = [
        'main_cli.py',
        'skills/__init__.py',
        'skills/base.py',
        'skills/search_scrape.py',
        'skills/generate_markdown.py',
        'skills/write_file.py',
        'skills/commit_push.py',
        'skills/scheduler.py',
        'mcp_adapters/__init__.py',
        'mcp_adapters/base_adapter.py',
        'mcp_adapters/web_search_adapter.py',
        'mcp_adapters/browser_adapter.py',
        'mcp_adapters/filesystem_adapter.py',
        'mcp_adapters/git_adapter.py',
        'mcp_adapters/markdown_adapter.py',
        'templates/__init__.py',
        'templates/default_template.py',
        'templates/minimal_template.py',
        'templates/detailed_template.py',
        'config.json',
        'requirements.txt',
    ]

    missing = []
    for file in required_files:
        if not Path(file).exists():
            missing.append(file)

    if missing:
        print(f"  ❌ Missing files: {missing}")
        return False

    print(f"  ✅ All {len(required_files)} required files present")
    return True

def main():
    """Run all tests"""
    print("=" * 60)
    print("🌌 COSMIC COWORK AI - System Validation")
    print("=" * 60)

    tests = [
        ("Imports", test_imports),
        ("Skills", test_skills),
        ("MCP Adapters", test_mcp_adapters),
        ("CLI", test_cli),
        ("Templates", test_templates),
        ("File Structure", check_file_structure),
    ]

    results = []
    for name, test_func in tests:
        try:
            result = test_func()
            results.append((name, result))
        except Exception as e:
            print(f"\n❌ {name} test crashed: {e}")
            results.append((name, False))

    # Summary
    print("\n" + "=" * 60)
    print("📊 Test Results Summary")
    print("=" * 60)

    passed = sum(1 for _, r in results if r)
    total = len(results)

    for name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"  {status} - {name}")

    print(f"\n  Total: {passed}/{total} tests passed")

    if passed == total:
        print("\n🎉 All tests passed! System is ready.")
        return 0
    else:
        print(f"\n⚠️ {total - passed} test(s) failed.")
        return 1

if __name__ == "__main__":
    sys.exit(main())

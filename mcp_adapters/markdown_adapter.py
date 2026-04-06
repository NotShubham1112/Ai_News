"""
Markdown MCP Adapter
Interface to markdown MCP server
"""

from typing import Dict, Any, Optional
from datetime import datetime

from .base_adapter import MCPAdapter


class MarkdownAdapter(MCPAdapter):
    """
    Adapter for markdown MCP server
    Provides markdown processing and formatting
    """

    def __init__(self, config: Dict = None):
        super().__init__('markdown', config)

    def connect(self) -> bool:
        """Simulate connection"""
        self.connected = True
        return True

    def execute(self, tool: str, params: Dict) -> Dict:
        """Execute markdown tool"""
        tools = {
            'render': self.render,
            'validate': self.validate,
            'convert': self.convert,
            'format_table': self.format_table,
            'toc': self.toc,
        }

        if tool in tools:
            return tools[tool](params)

        return self.format_error(Exception(f"Unknown tool: {tool}"))

    def render(self, params: Dict) -> Dict:
        """Render markdown to HTML"""
        try:
            content = params.get('content', '')

            # Simple markdown to HTML conversion
            html = self._markdown_to_html(content)

            return self.format_success({
                'html': html,
                'original_length': len(content)
            })

        except Exception as e:
            return self.format_error(e)

    def validate(self, params: Dict) -> Dict:
        """Validate markdown syntax"""
        try:
            content = params.get('content', '')

            issues = []

            # Check for unclosed code blocks
            code_block_count = content.count('```')
            if code_block_count % 2 != 0:
                issues.append("Unclosed code block detected")

            # Check for unclosed brackets in links
            open_brackets = content.count('[') - content.count(']')
            if open_brackets != 0:
                issues.append(f"Unbalanced brackets: {open_brackets}")

            # Check for broken image links
            import re
            image_pattern = r'!\[([^\]]*)\]\(([^)]+)\)'
            images = re.findall(image_pattern, content)

            return self.format_success({
                'valid': len(issues) == 0,
                'issues': issues,
                'stats': {
                    'headings': len(re.findall(r'^#{1,6}\s', content, re.MULTILINE)),
                    'links': len(re.findall(r'\[([^\]]+)\]\(([^)]+)\)', content)),
                    'images': len(images),
                    'code_blocks': code_block_count // 2
                }
            })

        except Exception as e:
            return self.format_error(e)

    def convert(self, params: Dict) -> Dict:
        """Convert between formats"""
        try:
            content = params.get('content', '')
            target = params.get('target', 'html')

            if target == 'html':
                result = self._markdown_to_html(content)
            elif target == 'plain':
                result = self._markdown_to_plain(content)
            else:
                return self.format_error(Exception(f"Unknown target format: {target}"))

            return self.format_success({
                'content': result,
                'format': target
            })

        except Exception as e:
            return self.format_error(e)

    def format_table(self, params: Dict) -> Dict:
        """Format data as markdown table"""
        try:
            headers = params.get('headers', [])
            rows = params.get('rows', [])

            if not headers:
                return self.format_error(Exception("Headers are required"))

            # Build table
            lines = []

            # Header row
            lines.append('| ' + ' | '.join(headers) + ' |')

            # Separator
            lines.append('|' + '|'.join(['---' for _ in headers]) + '|')

            # Data rows
            for row in rows:
                lines.append('| ' + ' | '.join(str(cell) for cell in row) + ' |')

            return self.format_success({
                'table': '\n'.join(lines)
            })

        except Exception as e:
            return self.format_error(e)

    def toc(self, params: Dict) -> Dict:
        """Generate table of contents"""
        try:
            content = params.get('content', '')

            import re

            # Find all headings
            headings = re.findall(r'^(#{1,6})\s+(.+)$', content, re.MULTILINE)

            toc_lines = ['## Table of Contents\n']

            for level, title in headings:
                indent = '  ' * (len(level) - 1)
                anchor = title.lower().replace(' ', '-').replace('.', '').replace(',', '')
                toc_lines.append(f"{indent}- [{title}](#{anchor})")

            return self.format_success({
                'toc': '\n'.join(toc_lines),
                'headings_count': len(headings)
            })

        except Exception as e:
            return self.format_error(e)

    def _markdown_to_html(self, markdown: str) -> str:
        """Convert markdown to HTML"""
        import re

        html = markdown

        # Code blocks
        html = re.sub(
            r'```(\w+)?\n(.*?)```',
            r'<pre><code>\2</code></pre>',
            html,
            flags=re.DOTALL
        )

        # Headers
        for i in range(6, 0, -1):
            html = re.sub(
                rf'^{"#" * i}\s+(.+)$',
                rf'<h{i}>\1</{i}>',
                html,
                flags=re.MULTILINE
            )

        # Bold and italic
        html = re.sub(r'\*\*\*(.+?)\*\*\*', r'<strong><em>\1</em></strong>', html)
        html = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', html)
        html = re.sub(r'\*(.+?)\*', r'<em>\1</em>', html)

        # Links
        html = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', html)

        # Images
        html = re.sub(r'!\[([^\]]*)\]\(([^)]+)\)', r'<img src="\2" alt="\1" />', html)

        # Paragraphs
        html = re.sub(r'\n\n+', '</p>\n<p>', html)
        html = '<p>' + html + '</p>'

        return html

    def _markdown_to_plain(self, markdown: str) -> str:
        """Convert markdown to plain text"""
        import re

        text = markdown

        # Remove code blocks
        text = re.sub(r'```.*?```', '', text, flags=re.DOTALL)

        # Remove inline code
        text = re.sub(r'`([^`]+)`', r'\1', text)

        # Remove links, keep text
        text = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', text)

        # Remove images
        text = re.sub(r'!\[([^\]]*)\]\([^)]+\)', '', text)

        # Remove headers markers
        text = re.sub(r'^#{1,6}\s+', '', text, flags=re.MULTILINE)

        # Remove bold/italic markers
        text = re.sub(r'\*{1,3}(.+?)\*{1,3}', r'\1', text)

        return text.strip()

# /// script
# requires-python = ">=3.10"
# dependencies = ["cmarkgfm==2025.10.22"]
# ///
"""Render course documents as GitHub Flavored Markdown. Run with uv run scripts/check_markdown.py."""

from html.parser import HTMLParser
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote

from cmarkgfm import github_flavored_markdown_to_html
from cmarkgfm.cmark import Options


ROOT = Path(__file__).resolve().parents[1]


class Document(HTMLParser):
    """Inspect rendered prose, leaving literal Markdown in code samples alone."""

    def __init__(self, source: str):
        super().__init__()
        self.lines = source.splitlines()
        self.issues: list[str] = []
        self.line = 1
        self.in_code = False
        self.titles = 0
        self.feed(github_flavored_markdown_to_html(source, Options.CMARK_OPT_SOURCEPOS))
        self.close()
        if self.titles != 1:
            self.issues.append(f"expected one document title, found {self.titles}")

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        position = attributes.get("data-sourcepos")
        if position:
            self.line = int(position.split(":")[0])
        if tag == "code":
            self.in_code = True
        elif tag == "h1":
            self.titles += 1
        elif tag == "pre" and position:
            # GFM accepts an unterminated fence and consumes the rest of the file.
            fence = re.match(r"\s*(`{3,}|~{3,})", self.lines[self.line - 1])
            end = int(position.split("-")[1].split(":")[0])
            if fence and (end == self.line or not self.lines[end - 1].strip().startswith(fence[1])):
                self.issues.append(f"{self.line}: unclosed code fence")
        elif tag == "del":
            line = self.lines[self.line - 1]
            if re.search(r"\d~\d", line):
                self.issues.append(f"{self.line}: strikethrough in a number range; use an en dash")
        elif tag == "a":
            url = unquote(attributes.get("href", ""))
            if re.search(r"[?&][^=]+=\d+(?:을|를|은|는|에|에서|으로)$", url):
                self.issues.append(f"{self.line}: check for Korean text inside the URL")

    def handle_endtag(self, tag):
        if tag == "code":
            self.in_code = False

    def handle_data(self, data):
        if not self.in_code:
            for offset, line in enumerate(data.splitlines()):
                if "**" in line or re.search(r"(?<!\w)__[^_\s]", line):
                    self.issues.append(f"{self.line + offset}: unrendered emphasis in {line[:80]!r}")


def main() -> int:
    paths = subprocess.check_output(
        [
            "git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--",
            ":(icase)*.md", ":(icase)*.markdown",
        ],
        cwd=ROOT,
    ).decode().split("\0")
    paths = [name for name in paths if name and (ROOT / name).is_file()]
    failures = 0
    for name in paths:
        document = Document((ROOT / name).read_text(encoding="utf-8"))
        for issue in document.issues:
            print(f"{name}:{issue}")
            failures += 1
    print(f"GitHub Markdown: {len(paths)} documents, {failures} issues")
    return int(not paths or failures > 0)


if __name__ == "__main__":
    raise SystemExit(main())

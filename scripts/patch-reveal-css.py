#!/usr/bin/env python3
"""Insert css/reveal.css before performance.css on pages that lack it."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP = {"dist", "vendor", "node_modules", ".git", "scripts"}


def main() -> None:
    n = 0
    for path in ROOT.rglob("*.html"):
        if any(part in SKIP for part in path.parts):
            continue
        text = path.read_text(encoding="utf-8")
        if "css/reveal.css" in text:
            continue
        if "css/performance.css" not in text:
            continue

        def repl(m: re.Match[str]) -> str:
            href = m.group(1)
            reveal = href.replace("performance.css", "reveal.css")
            return f'{reveal}">\n  <link rel="stylesheet" {href}'

        new_text, count = re.subn(
            r'(href="(?:\.\./)*css/performance\.css")',
            repl,
            text,
            count=1,
        )
        if count:
            path.write_text(new_text, encoding="utf-8")
            n += 1
    print(f"Patched reveal.css into {n} HTML files")


if __name__ == "__main__":
    main()

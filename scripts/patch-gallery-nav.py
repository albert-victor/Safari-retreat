#!/usr/bin/env python3
"""Point Gallery nav links to gallery.html across public HTML pages."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP = {"scripts", "vendor", "node_modules", ".git", ".cursor", "dist"}


def main() -> None:
    count = 0
    for html in ROOT.rglob("*.html"):
        if any(p in SKIP for p in html.parts):
            continue
        text = html.read_text(encoding="utf-8")
        depth = len(html.relative_to(ROOT).parts) - 1
        prefix = "../" * depth
        old = f"{prefix}index.html#gallery"
        new = f"{prefix}gallery.html"
        if old not in text:
            continue
        html.write_text(text.replace(old, new), encoding="utf-8")
        count += 1
    print(f"Updated gallery links in {count} HTML files")


if __name__ == "__main__":
    main()

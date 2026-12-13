#!/usr/bin/env python3
"""Prepend Life on Safari main 01-03 to the front of about.html (keep existing front)."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ABOUT = ROOT / "about.html"

ITEM_RE = re.compile(r'<figure class="about-gallery__item">[\s\S]*?</figure>', re.I)

# Three "main" field photos - go first on page 1
FRONT_MAINS = [
    (
        "assets/images/about/about20-main.jpg",
        "Safari team ready for a game drive",
    ),
    (
        "assets/images/about/about21-main.jpg",
        "Guide team before a game drive",
    ),
    (
        "assets/images/about/about24-main.jpg",
        "Guests on safari with Safari and Bush Retreats",
    ),
]


def figure(src: str, alt: str) -> str:
    return (
        f'<figure class="about-gallery__item">\n'
        f'              <div class="about-gallery__frame">\n'
        f'                <img src="{src}" alt="{alt}" loading="lazy" decoding="async" '
        f'width="600" height="450">\n'
        f'                <span class="card-golden-overlay" aria-hidden="true"></span>\n'
        f"              </div>\n"
        f"            </figure>"
    )


def main() -> None:
    text = ABOUT.read_text(encoding="utf-8")
    items = ITEM_RE.findall(text)
    if not items:
        raise SystemExit("No about-gallery items found")

    front_srcs = {src for src, _ in FRONT_MAINS}
    # Drop existing copies of the three mains so we can prepend without duplicates
    kept = [item for item in items if not any(src in item for src in front_srcs)]
    new_front = [figure(src, alt) for src, alt in FRONT_MAINS]
    ordered = new_front + kept

    # Replace the whole gallery item sequence between first and last figure
    first = text.find(items[0])
    last = text.find(items[-1]) + len(items[-1])
    joined = "\n            ".join(ordered)
    text = text[:first] + joined + text[last:]

    # Match gallery page: show more photos before Next
    text = re.sub(
        r'(id="aboutGallery"[^>]*data-per-page=")[^"]+(")',
        r"\g<1>16\2",
        text,
        count=1,
    )
    if 'data-per-page="' not in text[text.find("aboutGallery") : text.find("aboutGallery") + 80]:
        text = text.replace(
            'id="aboutGallery"',
            'id="aboutGallery" data-per-page="16"',
            1,
        )

    ABOUT.write_text(text, encoding="utf-8")
    print(f"Updated about.html: {len(ordered)} Life on Safari items (3 mains at front)")


if __name__ == "__main__":
    main()

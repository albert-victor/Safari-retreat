#!/usr/bin/env python3
"""Create web-sized JPEG copies of Life on Safari / Birds / wildlife folders."""
from __future__ import annotations

import re
from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
OUT_ROOT = ROOT / "assets" / "gallery-web"
MAX_EDGE = 1400
JPEG_QUALITY = 78
EXTS = {".jpg", ".jpeg", ".png", ".webp", ".gif"}

FOLDERS = [
    (ROOT / "assets" / "life on safari", "life-on-safari"),
    (ROOT / "assets" / "Birds", "birds"),
    (ROOT / "assets" / "wildlife", "wildlife"),
]


def safe_name(name: str) -> str:
    stem = Path(name).stem
    stem = re.sub(r"[^a-zA-Z0-9._-]+", "-", stem).strip("-").lower() or "image"
    return f"{stem}.jpg"


def optimize_one(src: Path, dest: Path) -> tuple[int, int]:
    dest.parent.mkdir(parents=True, exist_ok=True)
    before = src.stat().st_size
    if dest.exists() and dest.stat().st_mtime >= src.stat().st_mtime:
        return before, dest.stat().st_size

    with Image.open(src) as im:
        im = ImageOps.exif_transpose(im)
        im.load()
        if im.mode in ("RGBA", "P"):
            bg = Image.new("RGB", im.size, (255, 255, 255))
            rgba = im.convert("RGBA")
            bg.paste(rgba, mask=rgba.split()[3])
            im = bg
        elif im.mode != "RGB":
            im = im.convert("RGB")

        w, h = im.size
        longest = max(w, h)
        if longest > MAX_EDGE:
            scale = MAX_EDGE / longest
            im = im.resize(
                (max(1, round(w * scale)), max(1, round(h * scale))),
                Image.Resampling.LANCZOS,
            )

        im.save(dest, "JPEG", quality=JPEG_QUALITY, optimize=True, progressive=True)

    return before, dest.stat().st_size


def main() -> None:
    total_before = 0
    total_after = 0
    count = 0
    mapping: dict[str, str] = {}

    for src_dir, slug in FOLDERS:
        if not src_dir.is_dir():
            print(f"SKIP missing {src_dir}")
            continue
        out_dir = OUT_ROOT / slug
        for path in sorted(src_dir.iterdir()):
            if not path.is_file() or path.suffix.lower() not in EXTS:
                continue
            out_name = safe_name(path.name)
            dest = out_dir / out_name
            before, after = optimize_one(path, dest)
            total_before += before
            total_after += after
            count += 1
            # Map both encoded and plain relative paths used in HTML
            rel_src = path.relative_to(ROOT).as_posix()
            rel_out = dest.relative_to(ROOT).as_posix()
            mapping[rel_src] = rel_out
            mapping[rel_src.replace(" ", "%20")] = rel_out
            print(f"OK {path.name} -> {slug}/{out_name} ({before // 1024}KB -> {after // 1024}KB)")

    map_path = OUT_ROOT / "path-map.json"
    OUT_ROOT.mkdir(parents=True, exist_ok=True)
    map_path.write_text(
        __import__("json").dumps(mapping, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    print(
        f"\nDone {count} images: {total_before / 1e6:.1f}MB -> {total_after / 1e6:.1f}MB "
        f"({100 * total_after / max(total_before, 1):.0f}% of original)"
    )


if __name__ == "__main__":
    main()

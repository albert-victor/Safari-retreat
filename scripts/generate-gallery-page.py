#!/usr/bin/env python3
"""Build gallery.html from assets/life on safari, Birds, and wildlife folders."""
from __future__ import annotations

import importlib.util
import json
import re
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "gallery.html"
ABOUT = ROOT / "about.html"
CONFIG = ROOT / "data" / "site-config.json"
GALLERY_MAP = ROOT / "assets" / "gallery-web" / "path-map.json"

LIFE_DIR = ROOT / "assets" / "life on safari"
BIRDS_DIR = ROOT / "assets" / "Birds"
WILDLIFE_DIR = ROOT / "assets" / "wildlife"

IMG_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".JPG", ".JPEG", ".PNG", ".WEBP"}

_PATH_MAP: dict[str, str] = {}
if GALLERY_MAP.exists():
    _PATH_MAP = json.loads(GALLERY_MAP.read_text(encoding="utf-8"))

spec = importlib.util.spec_from_file_location("pt", ROOT / "scripts" / "page-templates.py")
pt = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pt)

MOMENTS_ITEM_RE = re.compile(
    r'<figure class="about-moments__item[^"]*">[\s\S]*?</figure>',
    re.I,
)

# Prefer opt WebP (~50–200KB) so Landscapes/Camps do not stall the gallery
LANDSCAPES = [
    ("assets/images/opt/tarangire-800.webp", "Sunset baobab savanna in Tarangire National Park", "Tarangire Savanna"),
    ("assets/images/opt/baobab-trees-ruaha-800.webp", "Ancient baobab trees in Ruaha National Park", "Ruaha · Baobabs"),
    ("assets/images/opt/cropmount-kilimanjaro-800.webp", "Mount Kilimanjaro above the savanna", "Mount Kilimanjaro"),
    ("assets/images/opt/baloon-safari-800.webp", "Hot air balloons at sunrise over Serengeti", "Balloon Safari"),
    ("assets/images/opt/beach2-800.webp", "Zanzibar beach and turquoise Indian Ocean", "Zanzibar Coast"),
    ("assets/images/opt/nature2-800.webp", "Serengeti plains at golden hour", "Serengeti Plains"),
    ("assets/images/opt/ngorongoro-800.webp", "Ngorongoro Crater rim and caldera floor", "Ngorongoro Crater"),
    ("assets/images/opt/serengeti3-800.webp", "Endless Serengeti grasslands", "Serengeti Grasslands"),
]

CAMPS = [
    ("assets/images/opt/baloon2-800.webp", "Luxury safari tents at golden hour", "Luxury Tents"),
    ("assets/images/honeymoonsafari.jpg", "Romantic bush camp in the Tanzanian wilderness", "Bush Experience"),
    ("assets/images/tanzania-safari-lodge-hotel-1170x500.webp", "Luxury lodge overlooking the savanna", "Safari Lodge"),
    ("assets/images/masai-jumping-1024x683.webp", "Maasai warriors performing a traditional adumu jump", "Maasai Culture"),
    ("assets/images/stone%20town1.jpg", "Historic Stone Town architecture in Zanzibar", "Stone Town"),
    ("assets/images/family%20adventures.png", "Family safari adventure in Tanzania", "Family Adventures"),
]


def web_path(path: Path) -> str:
    rel = path.relative_to(ROOT).as_posix()
    # Prefer compressed gallery-web copies when available (keeps originals untouched)
    mapped = _PATH_MAP.get(rel) or _PATH_MAP.get(rel.replace(" ", "%20"))
    if mapped and (ROOT / mapped).exists():
        return mapped
    return "/".join(quote(part) for part in rel.split("/"))


def title_from_name(name: str) -> str:
    stem = Path(name).stem
    stem = re.sub(r"\s*\(\d+\)\s*$", "", stem)
    stem = re.sub(r"\d+$", "", stem).strip()
    stem = stem.replace("_", " ").replace("-", " ").replace("~", " ")
    stem = re.sub(r"\s+", " ", stem).strip(" .")
    # Keep species-style casing from filename words
    return stem or "Safari photo"


def list_images(folder: Path) -> list[Path]:
    if not folder.is_dir():
        return []
    files = [p for p in folder.iterdir() if p.is_file() and p.suffix in IMG_EXTS]
    return sorted(files, key=lambda p: p.name.lower())


# Original Life on Safari entrance set (kept; new folder photos append after)
ORIGINAL_LIFE: list[tuple[str, str]] = [
    ("assets/about%20main%20pictures.jpg", "Safari team group photo in the field"),
    ("assets/about6.jpg", "Safari and Bush Retreats on the road"),
    ("assets/about7.jpg", "Team at a bush camp"),
    ("assets/about8.jpg", "Safari vehicle in the wilderness"),
    ("assets/about9.jpg", "Guide with guests in the bush"),
    ("assets/about10.jpg", "Campfire evening on safari"),
    ("assets/about11.jpg", "Wildlife encounter on game drive"),
    ("assets/about12.jpg", "Safari team and landscape"),
    ("assets/about13.jpg", "Bush retreat experience"),
    ("assets/images/about/about14.jpg", "Life on safari moment"),
    ("assets/images/about/about15.jpg", "Safari field team"),
    ("assets/images/about/about16.jpg", "Bush camp at sunset"),
    ("assets/images/about/about17.jpg", "Bush camp life"),
    ("assets/images/about/about18.jpg", "Guide and guests on safari"),
    ("assets/images/about/about21-main.jpg", "Guide team before a game drive"),
    ("assets/images/about/about22.jpg", "Safari vehicle and landscape"),
    ("assets/images/about/about23.jpg", "Team on the Tanzanian plains"),
    ("assets/images/about/about24-main.jpg", "Guests on safari with Safari and Bush Retreats"),
    ("assets/images/about/about25.jpg", "Safari and Bush Retreats in the bush"),
    ("assets/images/about/about26.jpg", "Safari and Bush Retreats team moment"),
    ("assets/images/about/about27.jpg", "Guide and guests on a Tanzania safari"),
    ("assets/images/about/about28.jpg", "Safari vehicle on the Tanzanian plains"),
    ("assets/images/about/about29.jpg", "Bush camp and safari life in Tanzania"),
    ("assets/images/about/about30.jpg", "Safari and Bush Retreats field team"),
    ("assets/images/about/about31.jpg", "Wildlife and landscape on safari"),
    ("assets/images/about/about32.jpg", "Guests enjoying a game drive"),
    ("assets/images/about/about33.jpg", "Safari experience with Safari and Bush Retreats"),
    ("assets/images/about/life-on-safari-1.jpg", "Life on safari with Safari and Bush Retreats"),
    ("assets/images/about/life-on-safari-2.jpg", "Life on safari – guides and guests in the bush"),
    ("assets/images/about/life-on-safari-3.jpg", "Life on safari – camp and wildlife moments"),
    ("assets/images/about/added-1.jpg", "Life on safari – team in the field"),
    ("assets/images/about/added-2.jpg", "Life on safari – bush camp moment"),
    ("assets/images/about/added-3.jpg", "Life on safari – guests on game drive"),
    ("assets/images/about/added-4.jpg", "Life on safari – wildlife encounter"),
    ("assets/images/about/added-5.jpg", "Life on safari – guide and landscape"),
    ("assets/images/about/added-6.jpg", "Life on safari – safari vehicle on the plains"),
    ("assets/images/about/added-7.jpg", "Life on safari – team and guests in Tanzania"),
]


ABOUT_MAIN_SRC = "assets/about%20main%20pictures.jpg"
ABOUT_MAIN_ALT = "Safari team group photo in the field"


def life_items() -> list[tuple[str, str]]:
    """about main pictures first, then main-01..03, then other originals, then new folder photos."""
    files = list_images(LIFE_DIR)
    mains: list[tuple[int, Path]] = []
    rest: list[Path] = []
    for p in files:
        key = p.stem.lower().replace(" ", "").replace("_", "-")
        if key in {"main-01", "main01"}:
            mains.append((0, p))
        elif key in {"main-02", "main02"}:
            mains.append((1, p))
        elif key in {"main-03", "main03"}:
            mains.append((2, p))
        else:
            rest.append(p)

    items: list[tuple[str, str]] = []
    seen: set[str] = set()

    def add(src: str, alt: str) -> None:
        key = src.lower()
        if key in seen:
            return
        seen.add(key)
        items.append((src, alt.replace("\u2014", "\u2013")))

    # Entrance / showcase lead
    add(ABOUT_MAIN_SRC, ABOUT_MAIN_ALT)

    for _, p in sorted(mains, key=lambda t: t[0]):
        add(web_path(p), f"Life on safari highlight {p.stem[-1]}")

    for src, alt in ORIGINAL_LIFE:
        add(src, alt)

    for p in rest:
        label = title_from_name(p.name)
        if label and not re.match(r"^(IMG|Messenger|20\d{6})", label, re.I):
            alt = f"Life on safari – {label}"
        else:
            alt = "Life on safari with Safari and Bush Retreats"
        add(web_path(p), alt)

    return items


def named_cards(
    folder: Path,
    fallback_prefix: str,
    *,
    unlabeled: bool = False,
) -> list[tuple[str, str, str]]:
    cards = []
    for p in list_images(folder):
        label = title_from_name(p.name)
        if re.match(r"^(IMG|Messenger|20\d{6})", label, re.I):
            label = "" if unlabeled else f"{fallback_prefix} {len(cards) + 1}"
            alt = ""
        else:
            alt = "" if unlabeled else label
            if unlabeled:
                label = ""
        cards.append((web_path(p), alt, label))
    return cards


LIFE_PER_PAGE = 16
BIRDS_PREVIEW = 8  # 2 rows x 4 on desktop showcase grid


def life_figure(src: str, alt: str, *, extra_class: str = "", defer_src: bool = False) -> str:
    item_class = "about-gallery__item"
    if extra_class:
        item_class = f"{item_class} {extra_class}"
    if defer_src:
        img = (
            f'<img data-src="{src}" alt="{alt}" loading="lazy" decoding="async" '
            f'width="900" height="600">'
        )
    else:
        img = (
            f'<img src="{src}" alt="{alt}" loading="lazy" decoding="async" '
            f'width="900" height="600">'
        )
    return f"""            <figure class="{item_class}">
              <div class="about-gallery__frame">
                {img}
                <span class="card-golden-overlay" aria-hidden="true"></span>
              </div>
            </figure>
"""


def card(
    src: str,
    alt: str,
    label: str = "",
    *,
    extra_class: str = "",
    hidden: bool = False,
    defer_src: bool = False,
) -> str:
    label_html = ""
    if label:
        label_html = f'\n                <span class="gallery-page__card-label">{label}</span>'
    classes = "gallery-page__card"
    if extra_class:
        classes = f"{classes} {extra_class}"
    hidden_attr = " hidden" if hidden else ""
    if defer_src:
        img = (
            f'<img data-src="{src}" alt="{alt}" loading="lazy" decoding="async" '
            f'width="900" height="600">'
        )
    else:
        img = (
            f'<img src="{src}" alt="{alt}" loading="lazy" decoding="async" '
            f'width="900" height="600">'
        )
    return f"""            <article class="{classes}"{hidden_attr}>
              <div class="gallery-page__card-frame">
                {img}
                <span class="card-golden-overlay" aria-hidden="true"></span>{label_html}
              </div>
            </article>
"""


def section_grid(items: list[tuple[str, str, str]]) -> str:
    return "".join(card(*item) for item in items)


def birds_section(items: list[tuple[str, str, str]]) -> str:
    if not items:
        return ""
    preview = items[:BIRDS_PREVIEW]
    extra = items[BIRDS_PREVIEW:]
    cards = "".join(card(*item) for item in preview)
    if extra:
        cards += "".join(
            card(*item, extra_class="gallery-page__card--birds-extra", hidden=True, defer_src=True)
            for item in extra
        )
    more = ""
    if extra:
        more = f"""
          <div class="gallery-page__birds-more">
            <button type="button" class="btn btn--outline gallery-page__birds-btn" data-birds-more>
              View all birds <span aria-hidden="true">({len(items)})</span>
            </button>
          </div>
"""
    return f"""
      <section class="gallery-page__section section gallery-page__section--alt" id="birds" aria-labelledby="birds-heading">
        <div class="container">
          <header class="gallery-page__section-head">
            <p class="section__eyebrow">Birdlife</p>
            <h2 class="about-page__values-title about-page__values-title--left" id="birds-heading">Birds</h2>
            <p class="gallery-page__section-lead">Species photographed in the field - names match each photo.</p>
          </header>
          <div class="gallery-page__grid gallery-page__grid--showcase" data-birds-grid>
{cards}
          </div>
{more}
        </div>
      </section>
"""


def highlight_section(
    section_id: str,
    eyebrow: str,
    heading_id: str,
    title: str,
    lead: str,
    items: list[tuple[str, str, str]],
    *,
    alt: bool = False,
    grid_class: str = "gallery-page__grid gallery-page__grid--large",
    defer_after: int = 0,
) -> str:
    if not items:
        return ""
    alt_class = " gallery-page__section--alt" if alt else ""
    cards = []
    for i, item in enumerate(items):
        defer = defer_after > 0 and i >= defer_after
        cards.append(card(*item, defer_src=defer))
    return f"""
      <section class="gallery-page__section section{alt_class}" id="{section_id}" aria-labelledby="{heading_id}">
        <div class="container">
          <header class="gallery-page__section-head">
            <p class="section__eyebrow">{eyebrow}</p>
            <h2 class="about-page__values-title about-page__values-title--left" id="{heading_id}">{title}</h2>
            <p class="gallery-page__section-lead">{lead}</p>
          </header>
          <div class="{grid_class}" data-lazy-grid>
{"".join(cards)}
          </div>
        </div>
      </section>
"""


def sync_about_life(life: list[tuple[str, str]]) -> None:
    """Replace About Life on Safari figures with the new folder set."""
    if not ABOUT.exists():
        return
    text = ABOUT.read_text(encoding="utf-8")
    item_re = re.compile(r'<figure class="about-gallery__item[^"]*">[\s\S]*?</figure>', re.I)
    items = item_re.findall(text)
    if not items:
        return
    figures = []
    for i, (src, alt) in enumerate(life):
        classes = ["about-gallery__item"]
        if "about%20main%20pictures" in src.lower() or "about main pictures" in src.lower():
            classes.append("about-gallery__item--focus-subjects")
        elif "main-02" in src.lower():
            classes.append("about-gallery__item--focus-top")
        cls = " ".join(classes)
        if i >= LIFE_PER_PAGE:
            img = (
                f'<img data-src="{src}" alt="{alt}" loading="lazy" decoding="async" '
                f'width="900" height="600">'
            )
        else:
            img = (
                f'<img src="{src}" alt="{alt}" loading="lazy" decoding="async" '
                f'width="900" height="600">'
            )
        figures.append(
            f'<figure class="{cls}">\n'
            f'              <div class="about-gallery__frame">\n'
            f'                {img}\n'
            f'                <span class="card-golden-overlay" aria-hidden="true"></span>\n'
            f"              </div>\n"
            f"            </figure>"
        )
    first = text.find(items[0])
    last = text.find(items[-1]) + len(items[-1])
    text = text[:first] + "\n            ".join(figures) + text[last:]
    # Match gallery Life on Safari layout on About
    text = re.sub(
        r'<section class="about-page__gallery section"[^>]*id="aboutGallery"[^>]*>',
        '<section class="about-page__gallery section gallery-page__life" id="aboutGallery" '
        f'data-per-page="{LIFE_PER_PAGE}" aria-labelledby="about-gallery-heading">',
        text,
        count=1,
    )
    text = re.sub(
        r'<div class="about-gallery__grid(?: about-gallery__grid--wide)?(?: gallery-page__life-grid)?">',
        '<div class="about-gallery__grid about-gallery__grid--wide gallery-page__life-grid">',
        text,
        count=1,
    )
    ABOUT.write_text(text, encoding="utf-8")


def main() -> None:
    life = life_items()
    birds = named_cards(BIRDS_DIR, "Bird")
    wildlife = named_cards(WILDLIFE_DIR, "Wildlife", unlabeled=True)
    if not life:
        raise SystemExit(f"No images found in {LIFE_DIR}")

    sync_about_life(life)

    moments_items: list[str] = []
    if ABOUT.exists():
        moments_items = MOMENTS_ITEM_RE.findall(ABOUT.read_text(encoding="utf-8"))

    cfg = json.loads(CONFIG.read_text(encoding="utf-8"))
    site = cfg.get("siteUrl", "https://safariandbushretreats.com").rstrip("/")
    gtm = (cfg.get("gtmContainerId") or "GTM-XXXXXXX").strip()

    life_bits = []
    for i, (src, alt) in enumerate(life):
        extra = ""
        if "about%20main%20pictures" in src.lower() or "about main pictures" in src.lower():
            extra = "about-gallery__item--focus-subjects"
        elif "main-02" in src.lower():
            extra = "about-gallery__item--focus-top"
        life_bits.append(
            life_figure(src, alt, extra_class=extra, defer_src=i >= LIFE_PER_PAGE)
        )
    life_html = "".join(life_bits)
    moments_html = "\n".join(f"            {item}" for item in moments_items)

    moments_block = ""
    if moments_items:
        moments_block = f"""
      <section class="about-page__moments section" id="moments" aria-labelledby="moments-heading">
        <div class="container">
          <div class="about-page__moments-head">
            <p class="section__eyebrow">Snapshots</p>
            <h2 class="about-page__values-title" id="moments-heading">Moments</h2>
            <p class="about-page__moments-lead">Sunsets, camps and smiles - a few favourites from the road.</p>
          </div>
          <div class="about-moments__grid about-moments__grid--collage">
{moments_html}
          </div>
        </div>
      </section>
"""

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <!-- Google Tag Manager -->
  <script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':
  new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],
  j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
  'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
  }})(window,document,'script','dataLayer','{gtm}');</script>
  <!-- End Google Tag Manager -->
  <script>
    (function () {{
      try {{
        var t = localStorage.getItem('sbr-theme');
        if (t === 'dark') document.documentElement.setAttribute('data-theme', 'dark');
        else document.documentElement.setAttribute('data-theme', 'light');
      }} catch (e) {{}}
    }})();
  </script>
  <script>document.documentElement.classList.add('sbr-loading');</script>
  <link rel="stylesheet" href="css/site-loader.css">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
  <title>Gallery | Safari and Bush Retreats</title>
  <meta name="description" content="Life on safari, wildlife and named bird species from Safari and Bush Retreats field trips across Tanzania.">
  <meta name="robots" content="index, follow">
  <link rel="canonical" href="{site}/gallery.html">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{site}/gallery.html">
  <meta property="og:title" content="Gallery | Safari and Bush Retreats">
  <meta property="og:description" content="Field photos, wildlife and birdlife from Safari and Bush Retreats.">
  <meta property="og:image" content="{site}/assets/about%20main%20pictures.jpg">
  <meta property="og:site_name" content="Safari and Bush Retreats">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="Gallery | Safari and Bush Retreats">
  <meta name="twitter:description" content="Life on safari, wildlife and birds from the field.">
  <meta name="twitter:image" content="{site}/assets/about%20main%20pictures.jpg">
  <link rel="icon" type="image/png" sizes="32x32" href="assets/images/favicon.png">
  <link rel="apple-touch-icon" sizes="180x180" href="assets/images/apple-touch-icon.png">
  <link rel="stylesheet" href="vendor/fonts/fonts.css">
  <link rel="stylesheet" href="vendor/font-awesome/css/all.min.css">
  <link rel="stylesheet" href="css/style.css">
  <link rel="stylesheet" href="css/responsive.css">
  <link rel="stylesheet" href="css/theme.css">
  <link rel="stylesheet" href="css/destination-page.css">
  <link rel="stylesheet" href="css/reveal.css">
  <link rel="stylesheet" href="css/performance.css">
</head>
<body>
  <!-- Google Tag Manager (noscript) -->
  <noscript><iframe src="https://www.googletagmanager.com/ns.html?id={gtm}"
  height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
  <!-- End Google Tag Manager (noscript) -->
{pt.nav_html('', active='gallery')}

  <main id="main-content">
    <article class="gallery-page">
      <section class="gallery-page__intro section">
        <div class="container gallery-page__intro-inner">
          <a href="index.html#home" class="about-page__back"><i class="fa-solid fa-arrow-left" aria-hidden="true"></i> Home</a>
          <p class="section__eyebrow">Visual Journey</p>
          <h1 class="gallery-page__title">Gallery</h1>
          <p class="gallery-page__lead">Photos from our own trips - life in camp and on the road, wildlife encounters, and bird species identified in the field.</p>
          <nav class="gallery-page__jump" aria-label="Gallery sections">
            <a href="#life-on-safari">Life on Safari</a>
            {'<a href="#moments">Moments</a>' if moments_items else ""}
            <a href="#wildlife">Wildlife</a>
            <a href="#birds">Birds</a>
            <a href="#landscapes">Landscapes</a>
            <a href="#camps-culture">Camps &amp; Culture</a>
          </nav>
        </div>
      </section>

      <section class="about-page__gallery section gallery-page__life" id="aboutGallery" data-per-page="16" aria-labelledby="life-on-safari">
        <div class="container">
          <div class="about-page__gallery-head">
            <div>
              <p class="section__eyebrow">Behind the Scenes</p>
              <h2 class="about-page__values-title about-page__values-title--left" id="life-on-safari">Life on Safari</h2>
              <p class="about-page__gallery-lead">Fresh field photos from our team - main highlights first, then more from camps, roads and guest days out.</p>
            </div>
            <p class="about-gallery__status" aria-live="polite">Page 1 of 1</p>
          </div>

          <div class="about-gallery__grid about-gallery__grid--wide gallery-page__life-grid">
{life_html}
          </div>

          <nav class="about-gallery__pagination" aria-label="Life on Safari pages">
            <button type="button" class="about-gallery__nav" data-about-gallery-prev aria-label="Previous page">
              <i class="fa-solid fa-arrow-left" aria-hidden="true"></i>
              <span>Prev</span>
            </button>
            <div class="about-gallery__pages" role="group" aria-label="Page numbers"></div>
            <button type="button" class="about-gallery__nav" data-about-gallery-next aria-label="Next page">
              <span>Next</span>
              <i class="fa-solid fa-arrow-right" aria-hidden="true"></i>
            </button>
          </nav>
        </div>
      </section>
{moments_block}
{highlight_section("wildlife", "Big Game", "wildlife-heading", "Wildlife", "Animals photographed on safari with Safari and Bush Retreats.", wildlife, defer_after=4)}
{birds_section(birds)}
{highlight_section("landscapes", "Open Country", "landscapes-heading", "Landscapes", "Crater floors, baobab plains, snow peaks and soft coastlines.", LANDSCAPES, defer_after=3)}
{highlight_section("camps-culture", "Stay &amp; Meet", "camps-heading", "Camps &amp; Culture", "Canvas suites, lodge decks, Stone Town lanes and Maasai gatherings after the drive.", CAMPS, alt=True, defer_after=3)}

      <section class="about-page__cta section">
        <div class="container about-page__cta-inner">
          <p>Seen something that belongs on your itinerary? Tell us where you want to go.</p>
          <a href="index.html#bookingForm" class="btn btn--primary btn--lg">Book Your Safari</a>
        </div>
      </section>
    </article>
  </main>

  <footer class="footer" role="contentinfo">
    <div class="container">
      <p class="footer__bottom">&copy; 2026 Safari and Bush Retreats · <a href="index.html#home">Home</a> · <a href="about.html">About</a> · <span data-footer-credit>Tanzania-wide safari experts - real guides, real bush, no middlemen.</span></p>
    </div>
  </footer>

  <script src="js/site-config.js" defer></script>
  <script src="js/site-loader.js"></script>
  <script src="js/main.js" defer></script>
</body>
</html>
"""
    # Prefer en dash over em dash
    html = html.replace("\u2014", "\u2013")
    OUT.write_text(html, encoding="utf-8")
    print(
        f"Wrote {OUT.name}: life={len(life)} wildlife={len(wildlife)} "
        f"birds={len(birds)} moments={len(moments_items)}"
    )


if __name__ == "__main__":
    main()

# evidence-card-generator

Generate consistent 1600x900 "evidence card" images for social posts
that cite verified facts: a category bar, a note number, a bold title,
up to three bullet points, and a source line.

## Why

Posts about free resources, tool tests, or experiments read better with
a visual summary, and the source line keeps the claim honest. Doing
that layout by hand for every post is slow; this script renders the
same card in one command so a series of posts keeps one visual system.

## Install

Requires Python 3 and Pillow:

```bash
pip install Pillow
```

Fonts are picked from common system locations (Noto Sans / DejaVu on
Linux, Helvetica / Menlo on macOS, Arial / Consolas on Windows), with
a built-in fallback.

## Usage

```bash
python3 make_card.py <out.jpg> <CATEGORY> <NOTE_NO> <title> \
    <bullet1> <bullet2> <bullet3> [source_line]
```

Example:

```bash
python3 make_card.py card.jpg "FREE FIND" 010 \
    "eSIM trial credit for new users" \
    "Activation bonus on signup" \
    "Works in 200+ destinations" \
    "30-day validity" \
    "Source: provider help center, verified 2026-12-18"
```

This writes `card.jpg` (1600x900), ready to attach to a post.

## Notes

- The script renders exactly the text you pass; verify your facts
  before publishing.
- Empty bullet strings are skipped, so one or two bullets work too.

## License

MIT

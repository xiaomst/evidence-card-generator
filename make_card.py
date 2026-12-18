#!/usr/bin/env python3
"""Evidence-card image generator for social posts.

Renders a clean 1600x900 card: category bar, note number, title,
up to three bullet points, and a source line. Built for posts that
cite verified facts — the caller supplies the text, the card keeps
the layout consistent.

Usage:
    make_card.py <out.jpg> <CATEGORY> <NOTE_NO> <title> \
        <bullet1> <bullet2> <bullet3> [source_line]

Example:
    make_card.py card.jpg "FREE FIND" 010 \
        "eSIM trial credit for new users" \
        "Activation bonus on signup" \
        "Works in 200+ destinations" \
        "30-day validity" \
        "Source: provider help center, verified 2026-12-18"
"""
import os
import sys
import textwrap

from PIL import Image, ImageDraw, ImageFont

BG = (238, 244, 250)       # light blue paper
NAVY = (16, 42, 84)
INK = (24, 32, 44)
ORANGE = (255, 90, 31)
GRAY = (100, 114, 130)

# Font candidates per style; first existing path wins.
FONT_CANDIDATES = {
    "bold": [
        "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
        "C:/Windows/Fonts/arialbd.ttf",
    ],
    "regular": [
        "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
        "C:/Windows/Fonts/arial.ttf",
    ],
    "mono": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
        "/usr/share/fonts/truetype/noto/NotoSansMono-Regular.ttf",
        "/System/Library/Fonts/Menlo.ttc",
        "C:/Windows/Fonts/consola.ttf",
    ],
}


def font(style, size):
    for path in FONT_CANDIDATES[style]:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def main(argv):
    if len(argv) < 5:
        print(__doc__)
        return 2
    out, category, note_no, title = argv[1], argv[2], argv[3], argv[4]
    bullets = argv[5:8]
    source = argv[8] if len(argv) > 8 else ""
    width, height = 1600, 900
    image = Image.new("RGB", (width, height), BG)
    draw = ImageDraw.Draw(image)
    # Top navy bar with category + note number.
    draw.rectangle([0, 0, width, 110], fill=NAVY)
    draw.text((70, 32), category, font=font("bold", 46), fill=(255, 255, 255))
    note = "FIELD NOTE " + note_no
    note_width = draw.textlength(note, font=font("mono", 36))
    draw.text((width - 70 - note_width, 38), note,
              font=font("mono", 36), fill=(170, 200, 235))
    # Accent line.
    draw.rectangle([70, 160, 190, 172], fill=ORANGE)
    # Title, wrapped to at most two lines.
    y = 205
    for line in textwrap.wrap(title, width=34)[:2]:
        draw.text((70, y), line, font=font("bold", 84), fill=NAVY)
        y += 102
    # Bullets.
    y += 36
    for bullet in bullets:
        if not bullet:
            continue
        draw.ellipse([78, y + 22, 98, y + 42], fill=ORANGE)
        lines = textwrap.wrap(bullet, width=52)[:2]
        for i, line in enumerate(lines):
            draw.text((130, y + i * 56), line,
                      font=font("regular", 46), fill=INK)
        y += 56 * len(lines) + 30
    # Source line.
    if source:
        draw.line([70, height - 105, width - 70, height - 105],
                  fill=(190, 205, 222), width=3)
        draw.text((70, height - 82), source, font=font("mono", 34), fill=GRAY)
    image.save(out, quality=92)
    print("saved", out)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

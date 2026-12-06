#!/usr/bin/env python3
"""Builds the favicons and Open Graph images in public/ with the Design repo utilities.

  ~/.venvs/zandome/bin/python -B scripts/build_images.py

Needs the Design venv (shapely fonttools uharfbuzz pillow) and rsvg-convert (brew install librsvg).
The Design repo is expected next to this one; override with DESIGN_DIR. Nothing is written there.
"""

import io
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"


def design_dir():
    if "DESIGN_DIR" in os.environ:
        return Path(os.environ["DESIGN_DIR"])
    # Resolved from the git common dir so it also works inside a worktree
    common = subprocess.check_output(
        ["git", "rev-parse", "--path-format=absolute", "--git-common-dir"], cwd=ROOT, text=True
    )
    return Path(common.strip()).parent.parent / "Design"


DESIGN = design_dir()
sys.dont_write_bytecode = True
sys.path.insert(0, str(DESIGN / "brand" / "source"))

import build_social  # noqa: E402
from build_brand import AQUA, INK, OCEAN, TEAL, WHITE  # noqa: E402
from build_social import THEMES, photo, strip, txt  # noqa: E402

# Same portrait as the site (the template default is a tighter face crop)
build_social.PHOTO = DESIGN / "brand/social/assets/profile-cool.jpg"

# The site keeps its original Z (not the Design masters)
LOGO = re.search(r'\sd="([^"]+)"', (ROOT / "src/components/shared/ZandomeLogo.astro").read_text())[1]
LOGO_W, LOGO_H = 641, 885


def logo(x, y, h, fill=WHITE, stroke=0):
    k = h / LOGO_H
    outline = f' stroke="{fill}" stroke-width="{stroke}"' if stroke else ""
    return f'<path transform="translate({x:.2f} {y:.2f}) scale({k:.5f})" fill="{fill}"{outline} d="{LOGO}"/>'


def icon(radius=0.22, scale=0.72, stroke=0):
    """White Z on the brand gradient. radius and scale are fractions of the canvas."""
    size = 512
    h = size * scale
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}">'
        f'<defs><linearGradient id="bg" x1="0" y1="{size}" x2="{size}" y2="0" gradientUnits="userSpaceOnUse">'
        f'<stop offset="0" stop-color="{OCEAN}"/><stop offset="1" stop-color="{TEAL}"/></linearGradient></defs>'
        f'<rect width="{size}" height="{size}" rx="{size * radius:.0f}" fill="url(#bg)"/>'
        f"{logo((size - LOGO_W * h / LOGO_H) / 2, (size - h) / 2, h, stroke=stroke)}</svg>\n"
    )


def render(svg, width, height=None):
    png = subprocess.run(
        ["rsvg-convert", "-w", str(width), "-h", str(height or width)],
        input=svg.encode(),
        capture_output=True,
        check=True,
    ).stdout
    return Image.open(io.BytesIO(png))


def favicons():
    (PUBLIC / "favicon.svg").write_text(icon())
    # Thicker lines so the facets survive at small sizes
    small = [render(icon(scale=0.8, stroke=s), n) for n, s in ((16, 24), (32, 12), (48, 6))]
    small[-1].save(PUBLIC / "favicon.ico", sizes=[i.size for i in small], append_images=small[:-1])
    # iOS and maskable icons are full bleed: the system applies its own mask
    render(icon(radius=0), 180).save(PUBLIC / "apple-touch-icon.png")
    render(icon(), 192).save(PUBLIC / "icon-192.png")
    render(icon(), 512).save(PUBLIC / "icon-512.png")
    render(icon(radius=0, scale=0.56), 512).save(PUBLIC / "maskable-512.png")
    shutil.copy(DESIGN / "brand/web/site.webmanifest", PUBLIC / "site.webmanifest")


# name: (eyebrow, headline lines, subtitle lines)
PAGES = {
    "home": ("Portfolio", ["Miguel Mendoza"], ["Software Engineering Manager", "Frontend Architecture & Design Systems"]),
    "projects": ("Selected work", ["Projects"], ["Frontend architecture, design", "systems and migration work."]),
    "certificates": ("Learning", ["Certifications"], ["Frontend, architecture and more."]),
    "cv": ("Curriculum vitae", ["Professional", "career"], ["Miguel Mendoza · Madrid, Spain"]),
    "cover-letter": ("Miguel Mendoza", ["Cover letter"], ["Software Engineering Manager"]),
    "cover-letter-es": ("Miguel Mendoza", ["Carta de", "presentación"], ["Software Engineering Manager"]),
}


def og(eyebrow, headline, subtitle):
    width, height, margin = 1200, 630, 80
    theme = THEMES["dark"]
    # Same strip colours as the site footer in dark mode
    body = [strip(margin, margin, 20, 8, (AQUA, "#2B5766", TEAL))]
    y = 210
    body.append(txt(eyebrow, margin, y, 22, "Medium", theme["accent"], "JetBrainsMono", 0.16, True)[0])
    y += 82
    for line in headline:
        body.append(txt(line, margin, y, 68, "SemiBold", theme["text"], track=-0.02)[0])
        y += 78
    y -= 18
    for line in subtitle:
        body.append(txt(line, margin, y, 28, "Regular", theme["muted"])[0])
        y += 42
    body.append(logo(margin, height - margin - 60, 60))
    body.append(txt("zandome.dev", margin + 66, height - margin - 20, 26, "Regular", theme["text"])[0])
    body.append(photo(width - margin - 190, height / 2, 190, theme))
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">'
        f'<rect width="{width}" height="{height}" fill="{INK}"/>{"".join(body)}</svg>'
    )


def open_graph():
    out = PUBLIC / "og"
    out.mkdir(exist_ok=True)
    for name, content in PAGES.items():
        render(og(*content), 1200, 630).convert("RGB").save(out / f"{name}.png", optimize=True)


if __name__ == "__main__":
    favicons()
    open_graph()
    print("ok")

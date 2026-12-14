"""
Convert a portrait photo into a CLEAN, monochrome ASCII-art SVG (Andrew6rant
style: one light-gray color, subject isolated on a dark background) that "types"
itself in like a terminal, then holds.

Monochrome is deliberate -- per-character rainbow color is what makes ASCII
portraits look noisy. One fill color + a good density ramp + high contrast (so a
busy background washes out to blank) reads as neat and legible.

GitHub renders SVGs embedded via <img> and runs their SMIL animations there (JS
does not run). Each row is revealed with a left-to-right clip wipe plus a small
block cursor riding the wipe edge, staggered top -> bottom, so the whole
portrait prints once and freezes.
"""
from PIL import Image, ImageEnhance, ImageOps, ImageFilter
import html
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
# defaults to the prepped grayscale image (see prep_photo.py), which already has
# the background removed + local contrast applied.
SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "source-prepped.png")
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "..", "portrait.svg")

COLS = 100
ROWS = 53
CELL_W = 8
CELL_H = 15
RAMP = " .`:-=+*cs#%@"  # bright(sparse) -> dark(dense); leading space clears bg

# the prepped image already has bg removed + CLAHE local contrast, so only
# light global tuning is needed here.
CONTRAST = 0.92
BRIGHTNESS = 1.0
GAMMA = 1.65          # >1 brightens mids -> face lands in sparser chars
SHARPEN = False
WHITE_FLOOR = 0.60    # luminance above this is forced to blank (space)

PAD = 20
TITLEBAR_H = 30
STATUS_H = 30
ART_W = COLS * CELL_W
ART_H = ROWS * CELL_H
CANVAS_W = ART_W + PAD * 2
CANVAS_H = TITLEBAR_H + ART_H + STATUS_H + PAD

BG = "#090d16"
BG2 = "#111827"
FRAME = "#334155"
TITLE_TEXT = "#94a3b8"
INK = "url(#asciiGrad)"   # sleek cyber-aurora gradient (unified, never noisy)
CURSOR = "#38bdf8"
ACCENT_GREEN = "#34d399"
ACCENT_CYAN = "#38bdf8"
ACCENT_VIOLET = "#c084fc"

# ---- reveal timing (one-shot; a cursor rasters top -> bottom) -------------
ROW_DUR = 0.11
STAGGER = 0.11       # == ROW_DUR -> a single cursor sweeping down

# ---- 1. sample the image into a COLS x ROWS grayscale grid ----------------
im = Image.open(SRC).convert("L")               # grayscale
if SHARPEN:
    im = im.filter(ImageFilter.UnsharpMask(radius=2, percent=140, threshold=2))
im = ImageEnhance.Brightness(im).enhance(BRIGHTNESS)
im = ImageEnhance.Contrast(im).enhance(CONTRAST)
im = im.resize((COLS, ROWS), Image.LANCZOS)
px = im.load()

STATIC = bool(os.environ.get("STATIC"))  # emit frozen state for previews

rows_txt = []
for y in range(ROWS):
    chars = []
    for x in range(COLS):
        lum = px[x, y] / 255.0
        lum = pow(lum, GAMMA)
        if lum >= WHITE_FLOOR:
            chars.append(" ")
            continue
        idx = int((1.0 - lum) * (len(RAMP) - 1) + 0.5)
        idx = max(0, min(len(RAMP) - 1, idx))
        chars.append(RAMP[idx])
    rows_txt.append("".join(chars))

art_top = TITLEBAR_H + PAD * 0.35

# ---- 2. assemble SVG ------------------------------------------------------
parts = []
parts.append(
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{CANVAS_W}" height="{CANVAS_H}" '
    f'viewBox="0 0 {CANVAS_W} {CANVAS_H}" font-family="ui-monospace, SFMono-Regular, '
    f'Menlo, Consolas, monospace">'
)
parts.append(
    '<defs>'
    f'<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">'
    f'<stop offset="0" stop-color="{BG2}"/><stop offset="1" stop-color="{BG}"/>'
    '</linearGradient>'
    '<linearGradient id="borderG" x1="0" y1="0" x2="1" y2="1">'
    '<stop offset="0" stop-color="#38bdf8">'
    '<animate attributeName="stop-color" values="#38bdf8;#a855f7;#34d399;#38bdf8" dur="8s" repeatCount="indefinite"/>'
    '</stop>'
    '<stop offset="1" stop-color="#c084fc">'
    '<animate attributeName="stop-color" values="#c084fc;#34d399;#38bdf8;#c084fc" dur="8s" repeatCount="indefinite"/>'
    '</stop>'
    '</linearGradient>'
    f'<linearGradient id="asciiGrad" gradientUnits="userSpaceOnUse" x1="0" y1="{TITLEBAR_H}" x2="{CANVAS_W}" y2="{CANVAS_H - STATUS_H}">'
    '<stop offset="0%" stop-color="#7dd3fc"/>'
    '<stop offset="50%" stop-color="#c4b5fd"/>'
    '<stop offset="100%" stop-color="#6ee7b7"/>'
    '</linearGradient>'
    '<radialGradient id="glowTop" cx="20%" cy="15%" r="60%">'
    '<stop offset="0%" stop-color="#38bdf8" stop-opacity="0.16"/>'
    '<stop offset="100%" stop-color="#38bdf8" stop-opacity="0"/>'
    '</radialGradient>'
    '<radialGradient id="glowBot" cx="85%" cy="85%" r="55%">'
    '<stop offset="0%" stop-color="#a855f7" stop-opacity="0.16"/>'
    '<stop offset="100%" stop-color="#a855f7" stop-opacity="0"/>'
    '</radialGradient>'
    '</defs>'
)

parts.append(f'<rect width="{CANVAS_W}" height="{CANVAS_H}" rx="14" fill="url(#bg)"/>')
parts.append(f'<rect width="{CANVAS_W}" height="{CANVAS_H}" rx="14" fill="url(#glowTop)"/>')
parts.append(f'<rect width="{CANVAS_W}" height="{CANVAS_H}" rx="14" fill="url(#glowBot)"/>')
parts.append(f'<rect x="0.75" y="0.75" width="{CANVAS_W-1.5}" height="{CANVAS_H-1.5}" rx="14" '
             f'fill="none" stroke="url(#borderG)" stroke-width="1.4" stroke-opacity="0.72"/>')

USER_HANDLE = os.environ.get("GH_PROFILE_USER", "soungvichka58-tech")
FULL_NAME = os.environ.get("PROFILE_FULL_NAME", "Soung Vichka")

parts.append(f'<line x1="0" y1="{TITLEBAR_H}" x2="{CANVAS_W}" y2="{TITLEBAR_H}" stroke="{FRAME}"/>')
for i, dotcol in enumerate(["#ff5f56", "#ffbd2e", "#27c93f"]):
    parts.append(f'<circle cx="{PAD + i*16}" cy="{TITLEBAR_H/2}" r="5" fill="{dotcol}"/>')
parts.append(f'<text x="{CANVAS_W/2}" y="{TITLEBAR_H/2 + 4}" fill="{TITLE_TEXT}" font-size="12" '
             f'text-anchor="middle">{USER_HANDLE}@github: ~$ ./portrait.sh</text>')

# one <text> per row (single color -> no per-char markup, tiny file)
font_size = CELL_H * 0.86
for ry, line in enumerate(rows_txt):
    y = art_top + ry * CELL_H + CELL_H * 0.74
    row_y = art_top + ry * CELL_H
    delay = ry * STAGGER
    safe = html.escape(line)
    text = (f'<text xml:space="preserve" x="{PAD}" y="{y:.1f}" fill="{INK}" '
            f'font-size="{font_size:.1f}" textLength="{ART_W}" lengthAdjust="spacing">{safe}</text>')

    if STATIC:
        parts.append(text)
        continue

    parts.append(
        f'<clipPath id="r{ry}"><rect x="{PAD}" y="{row_y:.1f}" height="{CELL_H}" width="0">'
        f'<animate attributeName="width" from="0" to="{ART_W}" begin="{delay:.3f}s" '
        f'dur="{ROW_DUR:.2f}s" fill="freeze"/></rect></clipPath>'
    )
    parts.append(f'<g clip-path="url(#r{ry})">{text}</g>')
    parts.append(
        f'<rect y="{row_y+1:.1f}" width="{CELL_W}" height="{CELL_H-2}" fill="{CURSOR}" opacity="0">'
        f'<animate attributeName="x" from="{PAD}" to="{PAD+ART_W}" begin="{delay:.3f}s" '
        f'dur="{ROW_DUR:.2f}s" fill="freeze"/>'
        f'<set attributeName="opacity" to="0.85" begin="{delay:.3f}s"/>'
        f'<set attributeName="opacity" to="0" begin="{delay+ROW_DUR:.3f}s"/></rect>'
    )

# status bar with a steady blinking cursor
status_line_y = TITLEBAR_H + ART_H + PAD * 0.35
status_y = status_line_y + 19
whoami_str = f"{USER_HANDLE}@github:~$ whoami {FULL_NAME}"
cursor_offset = PAD + int(len(whoami_str) * 8.05)
parts.append(f'<line x1="0" y1="{status_line_y:.1f}" x2="{CANVAS_W}" y2="{status_line_y:.1f}" stroke="{FRAME}" stroke-opacity="0.6"/>')
parts.append(f'<text x="{PAD}" y="{status_y:.1f}" fill="{TITLE_TEXT}" font-size="13">'
             f'<tspan fill="{ACCENT_GREEN}" font-weight="700">{USER_HANDLE}</tspan>'
             f'<tspan fill="{TITLE_TEXT}">@github:~$ whoami </tspan>'
             f'<tspan fill="{ACCENT_CYAN}" font-weight="700">{FULL_NAME}</tspan></text>')
parts.append(f'<rect x="{cursor_offset}" y="{status_y-12:.1f}" width="8" height="14" rx="1.5" fill="{ACCENT_CYAN}">'
             f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.51;1" '
             f'dur="1s" repeatCount="indefinite"/></rect>')

parts.append("</svg>")
svg = "".join(parts)
with open(OUT, "w", encoding="utf-8") as f:
    f.write(svg)
print("wrote", OUT, len(svg), "bytes;", CANVAS_W, "x", CANVAS_H)

#!/usr/bin/env python3
"""
Render data/contributions.json (produced by fetch_contributions.py) as a modern
Cyber-Aurora GitHub contribution heatmap SVG: rounded glowing cells in the
53-week x 7-day calendar with a diagonal pop-and-flash wave animation,
Less->More legend, and 4 sleek metric footer cards.

Run daily by .github/workflows/update-profile-art.yml after fetch_contributions.py.
"""
import datetime
import html
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
IN_PATH = os.path.join(HERE, "..", "data", "contributions.json")
OUT_PATH = os.path.join(HERE, "..", "contrib-heatmap.svg")

# Modern neon cyan-emerald contribution ramp (empty -> brightest glow)
PALETTE = ["#161e2e", "#0e4f5c", "#0891b2", "#22d3ee", "#34d399", "#a7f3d0"]

CELL = 12
GAP = 3
STEP = CELL + GAP
PAD = 22
LEFT_LABEL_W = 30
TOP_LABEL_H = 22
TITLEBAR_H = 34

MUTED = "#94a3b8"
TEXT = "#e2e8f0"
CYAN = "#38bdf8"
VIOLET = "#c084fc"
EMERALD = "#34d399"
GOLD = "#fbbf24"

# reveal timing (one-shot wave)
COL_T = 0.022
ROW_T = 0.048
CELL_DUR = 0.45


def level_for(count):
    if count == 0:
        return 0
    if count <= 2:
        return 1
    if count <= 5:
        return 2
    if count <= 10:
        return 3
    if count <= 20:
        return 4
    return 5


def build_grid(days):
    first = datetime.date.fromisoformat(days[0]["date"])
    lead_pad = (first.weekday() + 1) % 7  # sunday=0
    grid = []
    col = [None] * lead_pad
    for d in days:
        date = datetime.date.fromisoformat(d["date"])
        weekday = (date.weekday() + 1) % 7
        while len(col) < weekday:
            col.append(None)
        col.append((d["date"], d["count"], level_for(d["count"])))
        if len(col) == 7:
            grid.append(col)
            col = []
    if col:
        while len(col) < 7:
            col.append(None)
        grid.append(col)
    return grid


def render(data):
    days = data["days"]
    username = html.escape(data.get("username", "soungvichka58-tech"))
    grid = build_grid(days)
    n_cols = len(grid)
    art_w = n_cols * STEP
    art_h = 7 * STEP

    month_labels = []
    seen_months = set()
    for ci, column in enumerate(grid):
        for cell in column:
            if cell is None:
                continue
            date = datetime.date.fromisoformat(cell[0])
            key = (date.year, date.month)
            if key not in seen_months and date.day <= 7:
                seen_months.add(key)
                month_labels.append((ci, date.strftime("%b")))
            break

    canvas_w = max(860, PAD + LEFT_LABEL_W + art_w + PAD)
    grid_left = int((canvas_w - (LEFT_LABEL_W + art_w)) / 2) + LEFT_LABEL_W
    stats_h = 104
    canvas_h = TITLEBAR_H + TOP_LABEL_H + art_h + stats_h + PAD

    css = f"""
@keyframes pop {{
  0%   {{ opacity: 0; transform: scale(.35); }}
  65%  {{ opacity: 1; transform: scale(1.12); }}
  100% {{ opacity: 1; transform: scale(1); }}
}}
@keyframes flash {{
  0%, 45% {{ filter: brightness(2.1); }}
  100%    {{ filter: brightness(1); }}
}}
@keyframes fadeIn {{
  from {{ opacity: 0; transform: translateY(6px); }}
  to   {{ opacity: 1; transform: translateY(0); }}
}}
.c {{ transform-box: fill-box; transform-origin: center; opacity: 0; animation: pop {CELL_DUR:.2f}s cubic-bezier(.2,.8,.2,1) both; }}
.g {{ animation: pop {CELL_DUR:.2f}s cubic-bezier(.2,.8,.2,1) both, flash {CELL_DUR+0.2:.2f}s ease-out both; }}
.stat {{ opacity: 0; animation: fadeIn 0.6s cubic-bezier(.2,.8,.2,1) both; }}
@media (prefers-reduced-motion: reduce) {{
  .c, .g, .stat {{ opacity: 1 !important; animation: none !important; }}
}}
""".strip()

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{canvas_w}" height="{canvas_h}" '
        f'viewBox="0 0 {canvas_w} {canvas_h}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" '
        f'role="img" aria-label="{username} GitHub contributions heatmap">',
        f'<title>{username} — Contributions Graph</title>',
        f'<style>{css}</style>',
        '<defs>'
        '<linearGradient id="hbg" x1="0%" y1="0%" x2="100%" y2="100%">'
        '<stop offset="0%" stop-color="#0b1120"/>'
        '<stop offset="55%" stop-color="#0f172a"/>'
        '<stop offset="100%" stop-color="#131127"/>'
        '</linearGradient>'
        '<linearGradient id="hborder" x1="0%" y1="0%" x2="100%" y2="0%">'
        '<stop offset="0%" stop-color="#38bdf8">'
        '<animate attributeName="stop-color" values="#38bdf8;#a855f7;#34d399;#38bdf8" dur="8s" repeatCount="indefinite"/>'
        '</stop>'
        '<stop offset="100%" stop-color="#34d399">'
        '<animate attributeName="stop-color" values="#34d399;#38bdf8;#a855f7;#34d399" dur="8s" repeatCount="indefinite"/>'
        '</stop>'
        '</linearGradient>'
        '<radialGradient id="hglow" cx="80%" cy="20%" r="55%">'
        '<stop offset="0%" stop-color="#22d3ee" stop-opacity="0.12"/>'
        '<stop offset="100%" stop-color="#22d3ee" stop-opacity="0"/>'
        '</radialGradient>'
        '</defs>',
        f'<rect width="{canvas_w}" height="{canvas_h}" rx="15" fill="url(#hbg)"/>',
        f'<rect width="{canvas_w}" height="{canvas_h}" rx="15" fill="url(#hglow)"/>',
        f'<rect x="0.75" y="0.75" width="{canvas_w-1.5}" height="{canvas_h-1.5}" rx="14.5" '
        'fill="none" stroke="url(#hborder)" stroke-width="1.4" stroke-opacity="0.72"/>',
        f'<line x1="0" y1="{TITLEBAR_H}" x2="{canvas_w}" y2="{TITLEBAR_H}" stroke="#334155" stroke-opacity="0.65"/>',
    ]

    for i, dotcol in enumerate(["#ff5f56", "#ffbd2e", "#27c93f"]):
        parts.append(f'<circle cx="{PAD + i*16}" cy="{TITLEBAR_H/2}" r="5" fill="{dotcol}"/>')
    parts.append(
        f'<text x="{canvas_w/2}" y="{TITLEBAR_H/2 + 4}" fill="{MUTED}" font-size="12" '
        f'text-anchor="middle">{username}@github: ~/contributions --live</text>'
    )

    rng = data["range"]
    parts.append(
        f'<text x="{canvas_w - PAD}" y="{TITLEBAR_H/2 + 4}" fill="#64748b" font-size="10.5" text-anchor="end">'
        f'{rng["start"]} &#8594; {rng["end"]}</text>'
    )

    grid_top = TITLEBAR_H + TOP_LABEL_H + 4
    day_x = grid_left - LEFT_LABEL_W

    for ci, label in month_labels:
        x = grid_left + ci * STEP
        parts.append(f'<text x="{x}" y="{TITLEBAR_H + 17}" fill="{MUTED}" font-size="10" font-weight="600">{label}</text>')

    for wi, wname in [(1, "Mon"), (3, "Wed"), (5, "Fri")]:
        y = grid_top + wi * STEP + CELL * 0.78
        parts.append(f'<text x="{day_x}" y="{y:.1f}" fill="{MUTED}" font-size="9.5">{wname}</text>')

    # Calendar cells with diagonal pop-and-flash wave
    for ci, column in enumerate(grid):
        gx = grid_left + ci * STEP
        for ri, cell in enumerate(column):
            if cell is None:
                continue
            date_s, count, lvl = cell
            gy = grid_top + ri * STEP
            delay = ci * COL_T + ri * ROW_T
            plural = "s" if count != 1 else ""
            cls = "c g" if lvl >= 1 else "c"
            parts.append(
                f'<rect class="{cls}" x="{gx}" y="{gy}" width="{CELL}" height="{CELL}" rx="2.8" '
                f'fill="{PALETTE[lvl]}" style="animation-delay:{delay:.3f}s">'
                f'<title>{date_s}: {count} contribution{plural}</title></rect>'
            )

    # Legend: Less [][][][][][] More
    leg_y = grid_top + art_h + 8
    leg_x = grid_left + art_w - (len(PALETTE) * (CELL + 1) + 46)
    parts.append(f'<text x="{leg_x}" y="{leg_y + CELL*0.82:.1f}" fill="{MUTED}" font-size="10" text-anchor="end">Less</text>')
    lx = leg_x + 8
    for color in PALETTE:
        parts.append(f'<rect x="{lx}" y="{leg_y}" width="{CELL-1}" height="{CELL-1}" rx="2.4" fill="{color}"/>')
        lx += CELL + 1
    parts.append(f'<text x="{lx + 4}" y="{leg_y + CELL*0.82:.1f}" fill="{MUTED}" font-size="10">More</text>')

    # 4 sleek metric pill cards in the footer
    cs = data["current_streak"]["length"]
    ls = data["longest_streak"]["length"]
    total = data["total_contributions"]
    active = data.get("active_days", 0)
    best = data["best_day"]

    cards = [
        ("TOTAL CONTRIBUTIONS", f"{total:,}", f"{active} active days", EMERALD),
        ("CURRENT STREAK",      f"{cs}d",     "keep shipping!",        CYAN),
        ("LONGEST STREAK",      f"{ls}d",     "personal record",       VIOLET),
        ("BEST SINGLE DAY",     f"{best['count']}", best["date"],      GOLD),
    ]

    card_top = leg_y + CELL + 16
    card_h = 58
    gap_x = 14
    card_w = (canvas_w - PAD * 2 - gap_x * 3) / 4.0

    for i, (label, val, sub, accent) in enumerate(cards):
        cx = PAD + i * (card_w + gap_x)
        delay = 0.45 + i * 0.12
        parts.append(
            f'<g class="stat" style="animation-delay:{delay:.2f}s">'
            f'<rect x="{cx:.1f}" y="{card_top}" width="{card_w:.1f}" height="{card_h}" rx="10" '
            f'fill="#111827" fill-opacity="0.85" stroke="{accent}" stroke-opacity="0.35" stroke-width="1"/>'
            f'<rect x="{cx:.1f}" y="{card_top + 10}" width="3" height="{card_h - 20}" rx="1.5" fill="{accent}"/>'
            f'<text x="{cx + 14:.1f}" y="{card_top + 18}" fill="{MUTED}" font-size="9.5" font-weight="600" letter-spacing="0.6">{label}</text>'
            f'<text x="{cx + 14:.1f}" y="{card_top + 39}" fill="{accent}" font-size="18" font-weight="800">{val}</text>'
            f'<text x="{cx + card_w - 12:.1f}" y="{card_top + 39}" fill="#64748b" font-size="10" text-anchor="end">{sub}</text>'
            '</g>'
        )

    parts.append("</svg>")
    return "".join(parts)


if __name__ == "__main__":
    with open(IN_PATH, encoding="utf-8") as f:
        data = json.load(f)
    svg = render(data)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"wrote {OUT_PATH} ({len(svg)//1024} KB)")

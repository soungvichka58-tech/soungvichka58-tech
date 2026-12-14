#!/usr/bin/env python3
"""
Build a modern, animated Neofetch + Tech Stack SVG card sized (480x385)
to sit seamlessly beside the ASCII portrait (370x385) in the profile README.
Pure SVG + SMIL + CSS (100% GitHub-safe inside <img>, zero JS).
"""
import html
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "info-card.svg")
STATIC = bool(os.environ.get("STATIC"))

W, H = 480, 385
PAD = 20
TITLEBAR_H = 30

HOST = os.environ.get("GH_PROFILE_USER", "soungvichka58-tech")

PROFILE_ROWS = [
    ("Name",     "Soung Vichka",                           "#e2e8f0"),
    ("School",   "ITC · Institute of Technology Cambodia", "#cbd5e1"),
    ("Major",    "Computer Science Student",               "#cbd5e1"),
    # ("Focus",  "Full-Stack · Modern UI · Tools",         "#7dd3fc"),
    ("Status",   "Open to learn & collaborate",            "#6ee7b7"),
    ("Location", "Phnom Penh, Cambodia",                   "#cbd5e1"),
]

SKILLS = [
    ("Frontend & UI",  "HTML · CSS · JS · React", 0.88, "#38bdf8", "#818cf8"),
    ("Backend & APIs", "Python · Node.js · SQL",  0.82, "#818cf8", "#c084fc"),
    ("CS Foundations", "C/C++ · Java · DSA",      0.85, "#34d399", "#22d3ee"),
    ("Mobile & Apps",  "Flutter · Dart · UI",     0.76, "#c084fc", "#f472b6"),
    ("Dev Workflow",   "Git · GitHub Actions",    0.86, "#fbbf24", "#fb7185"),
]

SWATCHES = ["#38bdf8", "#818cf8", "#c084fc", "#f472b6", "#34d399", "#fbbf24"]


def esc(s):
    return html.escape(s)


def rise(inner, delay):
    if STATIC:
        return f"<g>{inner}</g>"
    return (
        f'<g opacity="0" transform="translate(0,5)">{inner}'
        f'<animate attributeName="opacity" from="0" to="1" begin="{delay:.2f}s" dur="0.42s" fill="freeze"/>'
        f'<animateTransform attributeName="transform" type="translate" from="0 5" to="0 0" '
        f'begin="{delay:.2f}s" dur="0.42s" fill="freeze" calcMode="spline" keySplines="0.2 0.8 0.2 1"/>'
        '</g>'
    )


def build_svg():
    bar_x = PAD
    bar_w = W - PAD * 2

    defs = [
        '<defs>',
        '<linearGradient id="ibg" x1="0%" y1="0%" x2="100%" y2="100%">',
        '<stop offset="0%" stop-color="#0b1120"/>',
        '<stop offset="55%" stop-color="#0f172a"/>',
        '<stop offset="100%" stop-color="#131127"/>',
        '</linearGradient>',
        '<linearGradient id="iborder" x1="0%" y1="0%" x2="100%" y2="100%">',
        '<stop offset="0%" stop-color="#38bdf8">'
        '<animate attributeName="stop-color" values="#38bdf8;#a855f7;#34d399;#38bdf8" dur="8s" repeatCount="indefinite"/>'
        '</stop>',
        '<stop offset="100%" stop-color="#c084fc">'
        '<animate attributeName="stop-color" values="#c084fc;#34d399;#38bdf8;#c084fc" dur="8s" repeatCount="indefinite"/>'
        '</stop>',
        '</linearGradient>',
        '<radialGradient id="iglow1" cx="15%" cy="18%" r="55%">',
        '<stop offset="0%" stop-color="#38bdf8" stop-opacity="0.14"/>',
        '<stop offset="100%" stop-color="#38bdf8" stop-opacity="0"/>',
        '</radialGradient>',
        '<radialGradient id="iglow2" cx="88%" cy="84%" r="55%">',
        '<stop offset="0%" stop-color="#a855f7" stop-opacity="0.16"/>',
        '<stop offset="100%" stop-color="#a855f7" stop-opacity="0"/>',
        '</radialGradient>',
    ]
    for idx, (_, _, _, c1, c2) in enumerate(SKILLS):
        defs.append(
            f'<linearGradient id="sk{idx}" x1="0%" y1="0%" x2="100%" y2="0%">'
            f'<stop offset="0%" stop-color="{c1}"/><stop offset="100%" stop-color="{c2}"/>'
            '</linearGradient>'
        )
    defs.append('</defs>')

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
        'font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" role="img" '
        f'aria-label="{esc(HOST)} developer profile and tech stack">',
        f'<title>{esc(HOST)} — Neofetch &amp; Tech Stack</title>',
        '<style>'
        '.pdot { animation: pdot 2s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }'
        '@keyframes pdot { 0%,100% { opacity: 1; transform: scale(1); } 50% { opacity: 0.45; transform: scale(1.3); } }'
        '@media (prefers-reduced-motion: reduce) { .pdot { animation: none !important; } }'
        '</style>',
        ''.join(defs),
        f'<rect width="{W}" height="{H}" rx="14" fill="url(#ibg)"/>',
        f'<rect width="{W}" height="{H}" rx="14" fill="url(#iglow1)"/>',
        f'<rect width="{W}" height="{H}" rx="14" fill="url(#iglow2)"/>',
        f'<rect x="0.75" y="0.75" width="{W-1.5}" height="{H-1.5}" rx="13.5" fill="none" stroke="url(#iborder)" stroke-width="1.4" stroke-opacity="0.72"/>',
        f'<line x1="0" y1="{TITLEBAR_H}" x2="{W}" y2="{TITLEBAR_H}" stroke="#334155" stroke-opacity="0.65"/>',
    ]

    # macOS traffic lights + terminal title + live dot
    for i, dotcol in enumerate(["#ff5f56", "#ffbd2e", "#27c93f"]):
        parts.append(f'<circle cx="{PAD + i*15}" cy="{TITLEBAR_H/2}" r="4.5" fill="{dotcol}"/>')
    parts.append(
        f'<text x="{W/2}" y="{TITLEBAR_H/2 + 4}" fill="#94a3b8" font-size="11.5" text-anchor="middle">'
        f'{esc(HOST)}@github: ~$ neofetch</text>'
    )
    parts.append(f'<circle class="pdot" cx="{W - PAD - 46}" cy="{TITLEBAR_H/2}" r="3.5" fill="#34d399"/>')
    parts.append(
        f'<text x="{W - PAD}" y="{TITLEBAR_H/2 + 3.5}" fill="#6ee7b7" font-size="10" font-weight="600" text-anchor="end">ACTIVE</text>'
    )

    # Host header + compact color palette swatches on the right
    y = TITLEBAR_H + 25
    swatches = []
    sw_start = W - PAD - len(SWATCHES) * 16 + 4
    for i, c in enumerate(SWATCHES):
        swatches.append(f'<rect x="{sw_start + i*16}" y="{y - 10}" width="12" height="10" rx="3" fill="{c}" fill-opacity="0.9"/>')
    host_inner = (
        f'<text x="{PAD}" y="{y}" font-size="13" font-weight="700">'
        f'<tspan fill="#34d399">{esc(HOST)}</tspan>'
        '<tspan fill="#64748b">@</tspan>'
        '<tspan fill="#38bdf8">github</tspan></text>'
        + "".join(swatches)
        + f'<line x1="{PAD}" y1="{y + 8}" x2="{W - PAD}" y2="{y + 8}" stroke="#334155" stroke-opacity="0.7"/>'
    )
    parts.append(rise(host_inner, 0.08))

    # Profile info rows
    y += 28
    for idx, (k, v, col) in enumerate(PROFILE_ROWS):
        row_inner = (
            f'<text x="{PAD}" y="{y}" fill="#c084fc" font-size="11.5" font-weight="700">{esc(k)}</text>'
            f'<text x="{PAD + 64}" y="{y}" fill="#475569" font-size="11.5">:</text>'
            f'<text x="{PAD + 76}" y="{y}" fill="{col}" font-size="11.5">{esc(v)}</text>'
        )
        parts.append(rise(row_inner, 0.14 + idx * 0.06))
        y += 20

    # Tech stack section header
    y += 10
    sec_inner = (
        f'<text x="{PAD}" y="{y}" fill="#38bdf8" font-size="12" font-weight="700" letter-spacing="0.5">'
        '&#9889; TECH STACK &amp; FOCUS</text>'
        f'<line x1="{PAD}" y1="{y + 8}" x2="{W - PAD}" y2="{y + 8}" stroke="#334155" stroke-opacity="0.7"/>'
    )
    parts.append(rise(sec_inner, 0.44))

    # Animated skill bars
    y += 26
    for idx, (label, tools, pct, _, _) in enumerate(SKILLS):
        fill_w = round(bar_w * pct, 1)
        delay = 0.50 + idx * 0.09
        if STATIC:
            bar_rect = f'<rect x="{bar_x}" y="{y + 6}" width="{fill_w}" height="7" rx="3.5" fill="url(#sk{idx})"/>'
        else:
            bar_rect = (
                f'<rect x="{bar_x}" y="{y + 6}" width="0" height="7" rx="3.5" fill="url(#sk{idx})">'
                f'<animate attributeName="width" from="0" to="{fill_w}" begin="{delay:.2f}s" dur="0.8s" '
                'fill="freeze" calcMode="spline" keySplines="0.2 0.8 0.2 1"/>'
                '</rect>'
            )
        block = (
            f'<text x="{bar_x}" y="{y}" fill="#e2e8f0" font-size="11.5" font-weight="700">{esc(label)}</text>'
            f'<text x="{W - PAD}" y="{y}" fill="#94a3b8" font-size="10.5" text-anchor="end">{esc(tools)}</text>'
            f'<rect x="{bar_x}" y="{y + 6}" width="{bar_w}" height="7" rx="3.5" fill="#1e293b"/>'
            f'{bar_rect}'
        )
        parts.append(rise(block, delay - 0.05))
        y += 32

    parts.append("</svg>")
    return "".join(parts)


if __name__ == "__main__":
    svg = build_svg()
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"wrote {OUT} ({len(svg)//1024} KB, {W}x{H})")

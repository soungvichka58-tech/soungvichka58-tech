#!/usr/bin/env python3
"""
Generate modern Cyber-Aurora animated header banner (hero-banner.svg)
and animated wave footer (footer-wave.svg) for GitHub Profile README.
Pure SVG + CSS + SMIL (100% GitHub-safe inside <img>, zero JS).
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")

USER_HANDLE = os.environ.get("GH_PROFILE_USER", "soungvichka58-tech")
DISPLAY_NAME = os.environ.get("PROFILE_FULL_NAME", "SOUNG VICHKA")
SUBTITLE = os.environ.get(
    "PROFILE_SUBTITLE",
    "Computer Science Student @ ITC  •  Building Modern Software",
)


def make_hero_banner(out_path):
    W, H = 860, 210
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{DISPLAY_NAME} — GitHub Profile Banner">
  <title>{DISPLAY_NAME} — GitHub Profile</title>
  <defs>
    <linearGradient id="cardBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#090d16"/>
      <stop offset="50%" stop-color="#0f172a"/>
      <stop offset="100%" stop-color="#131127"/>
    </linearGradient>

    <linearGradient id="borderGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#38bdf8">
        <animate attributeName="stop-color" values="#38bdf8;#a855f7;#34d399;#38bdf8" dur="8s" repeatCount="indefinite"/>
      </stop>
      <stop offset="50%" stop-color="#818cf8">
        <animate attributeName="stop-color" values="#818cf8;#34d399;#38bdf8;#818cf8" dur="8s" repeatCount="indefinite"/>
      </stop>
      <stop offset="100%" stop-color="#c084fc">
        <animate attributeName="stop-color" values="#c084fc;#38bdf8;#a855f7;#c084fc" dur="8s" repeatCount="indefinite"/>
      </stop>
    </linearGradient>

    <linearGradient id="titleGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#38bdf8">
        <animate attributeName="stop-color" values="#38bdf8;#818cf8;#34d399;#38bdf8" dur="6s" repeatCount="indefinite"/>
      </stop>
      <stop offset="50%" stop-color="#c084fc">
        <animate attributeName="stop-color" values="#c084fc;#34d399;#38bdf8;#c084fc" dur="6s" repeatCount="indefinite"/>
      </stop>
      <stop offset="100%" stop-color="#34d399">
        <animate attributeName="stop-color" values="#34d399;#38bdf8;#c084fc;#34d399" dur="6s" repeatCount="indefinite"/>
      </stop>
    </linearGradient>

    <radialGradient id="orbCyan" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#22d3ee" stop-opacity="0.32"/>
      <stop offset="100%" stop-color="#22d3ee" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="orbViolet" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#a855f7" stop-opacity="0.30"/>
      <stop offset="100%" stop-color="#a855f7" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="orbEmerald" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#34d399" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#34d399" stop-opacity="0"/>
    </radialGradient>

    <linearGradient id="shimmer" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0"/>
      <stop offset="50%" stop-color="#ffffff" stop-opacity="0.09"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
    </linearGradient>

    <pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse">
      <path d="M 28 0 L 0 0 0 28" fill="none" stroke="#94a3b8" stroke-opacity="0.06" stroke-width="1"/>
    </pattern>

    <filter id="softGlow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="4" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>

    <clipPath id="cardClip">
      <rect width="{W}" height="{H}" rx="16"/>
    </clipPath>
  </defs>

  <style>
    .fade-up {{ opacity: 0; animation: fadeUp 0.8s cubic-bezier(.2,.8,.2,1) forwards; }}
    .d1 {{ animation-delay: 0.10s; }}
    .d2 {{ animation-delay: 0.25s; }}
    .d3 {{ animation-delay: 0.42s; }}
    .d4 {{ animation-delay: 0.58s; }}
    .float-slow {{ animation: floatY 6s ease-in-out infinite; }}
    .float-med  {{ animation: floatY 4.8s ease-in-out 1.2s infinite; }}
    .pulse-dot  {{ animation: pulseDot 2s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
    .sweep      {{ animation: sweepX 7s ease-in-out 1s infinite; }}
    @keyframes fadeUp {{
      from {{ opacity: 0; transform: translateY(10px); }}
      to   {{ opacity: 1; transform: translateY(0); }}
    }}
    @keyframes floatY {{
      0%, 100% {{ transform: translateY(0px); }}
      50%      {{ transform: translateY(-7px); }}
    }}
    @keyframes pulseDot {{
      0%, 100% {{ opacity: 1; transform: scale(1); }}
      50%      {{ opacity: 0.45; transform: scale(1.35); }}
    }}
    @keyframes sweepX {{
      0%   {{ transform: translateX(-260px); }}
      55%, 100% {{ transform: translateX({W + 260}px); }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .fade-up, .float-slow, .float-med, .pulse-dot, .sweep {{ animation: none !important; opacity: 1 !important; }}
    }}
  </style>

  <g clip-path="url(#cardClip)">
    <!-- Base dark-glass surface + subtle cyber grid -->
    <rect width="{W}" height="{H}" fill="url(#cardBg)"/>
    <rect width="{W}" height="{H}" fill="url(#grid)"/>

    <!-- Drifting aurora orbs -->
    <circle cx="155" cy="48" r="175" fill="url(#orbCyan)">
      <animate attributeName="cx" values="140;210;140" dur="11s" repeatCount="indefinite"/>
      <animate attributeName="cy" values="42;78;42" dur="9s" repeatCount="indefinite"/>
    </circle>
    <circle cx="710" cy="160" r="195" fill="url(#orbViolet)">
      <animate attributeName="cx" values="720;650;720" dur="13s" repeatCount="indefinite"/>
      <animate attributeName="cy" values="165;120;165" dur="10s" repeatCount="indefinite"/>
    </circle>
    <circle cx="440" cy="195" r="145" fill="url(#orbEmerald)">
      <animate attributeName="cx" values="400;490;400" dur="12s" repeatCount="indefinite"/>
    </circle>

    <!-- Diagonal glass sheen sweep -->
    <rect class="sweep" x="0" y="-40" width="200" height="{H + 80}" fill="url(#shimmer)" transform="skewX(-22)"/>

    <!-- Floating minimal code glyphs -->
    <g class="float-slow" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="14" font-weight="700" opacity="0.28">
      <text x="58" y="64" fill="#38bdf8">&lt;/&gt;</text>
      <text x="772" y="68" fill="#c084fc">{{ }}</text>
    </g>
    <g class="float-med" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="13" font-weight="700" opacity="0.24">
      <text x="76" y="164" fill="#34d399">~/dev</text>
      <text x="752" y="164" fill="#38bdf8">0xFF</text>
    </g>

    <!-- Top status pill -->
    <g class="fade-up d1">
      <rect x="{W/2 - 132}" y="22" width="264" height="26" rx="13" fill="#0f172a" fill-opacity="0.78" stroke="#34d399" stroke-opacity="0.45" stroke-width="1"/>
      <circle class="pulse-dot" cx="{W/2 - 112}" cy="35" r="4" fill="#34d399"/>
      <text x="{W/2 + 8}" y="39" text-anchor="middle" fill="#a7f3d0" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="11" font-weight="600" letter-spacing="0.8">ONLINE · {USER_HANDLE}</text>
    </g>

    <!-- Hero Display Name -->
    <g class="fade-up d2" filter="url(#softGlow)">
      <text x="{W/2}" y="106" text-anchor="middle" fill="url(#titleGrad)" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif" font-size="44" font-weight="800" letter-spacing="5">{DISPLAY_NAME}</text>
    </g>

    <!-- Subtitle -->
    <g class="fade-up d3">
      <text x="{W/2}" y="138" text-anchor="middle" fill="#cbd5e1" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="13.5" letter-spacing="0.4">{SUBTITLE}</text>
    </g>

    <!-- Tech accent pills -->
    <g class="fade-up d4" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="11" font-weight="600">
      <rect x="208" y="158" width="102" height="24" rx="12" fill="#38bdf8" fill-opacity="0.12" stroke="#38bdf8" stroke-opacity="0.45"/>
      <text x="259" y="174" text-anchor="middle" fill="#7dd3fc">Full-Stack</text>

      <rect x="322" y="158" width="104" height="24" rx="12" fill="#818cf8" fill-opacity="0.12" stroke="#818cf8" stroke-opacity="0.45"/>
      <text x="374" y="174" text-anchor="middle" fill="#c7d2fe">CS @ ITC</text>

      <rect x="438" y="158" width="98" height="24" rx="12" fill="#c084fc" fill-opacity="0.12" stroke="#c084fc" stroke-opacity="0.45"/>
      <text x="487" y="174" text-anchor="middle" fill="#e9d5ff">UI Craft</text>

      <rect x="548" y="158" width="104" height="24" rx="12" fill="#34d399" fill-opacity="0.12" stroke="#34d399" stroke-opacity="0.45"/>
      <text x="600" y="174" text-anchor="middle" fill="#a7f3d0">Open Source</text>
    </g>
  </g>

  <!-- Animated neon gradient border -->
  <rect x="1" y="1" width="{W-2}" height="{H-2}" rx="15" fill="none" stroke="url(#borderGrad)" stroke-width="1.5" stroke-opacity="0.75"/>
</svg>
'''
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"wrote {out_path} ({len(svg)//1024} KB, {W}x{H})")


def make_footer_wave(out_path):
    W, H = 860, 96
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Animated aurora wave footer">
  <title>Footer Wave — {USER_HANDLE}</title>
  <defs>
    <linearGradient id="fbg" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#090d16"/>
      <stop offset="50%" stop-color="#0f172a"/>
      <stop offset="100%" stop-color="#131127"/>
    </linearGradient>
    <linearGradient id="wave1" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#38bdf8" stop-opacity="0.45"/>
      <stop offset="50%" stop-color="#818cf8" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="#c084fc" stop-opacity="0.45"/>
    </linearGradient>
    <linearGradient id="wave2" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#34d399" stop-opacity="0.35"/>
      <stop offset="50%" stop-color="#22d3ee" stop-opacity="0.35"/>
      <stop offset="100%" stop-color="#a855f7" stop-opacity="0.35"/>
    </linearGradient>
    <linearGradient id="fborder" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#38bdf8"/>
      <stop offset="50%" stop-color="#a855f7"/>
      <stop offset="100%" stop-color="#34d399"/>
    </linearGradient>
    <clipPath id="fclip">
      <rect width="{W}" height="{H}" rx="14"/>
    </clipPath>
  </defs>

  <style>
    .w1 {{ animation: drift1 9s linear infinite; }}
    .w2 {{ animation: drift2 13s linear infinite; }}
    @keyframes drift1 {{
      from {{ transform: translateX(0); }}
      to   {{ transform: translateX(-430px); }}
    }}
    @keyframes drift2 {{
      from {{ transform: translateX(-430px); }}
      to   {{ transform: translateX(0); }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .w1, .w2 {{ animation: none !important; }}
    }}
  </style>

  <g clip-path="url(#fclip)">
    <rect width="{W}" height="{H}" fill="url(#fbg)"/>

    <!-- Back wave -->
    <g class="w2">
      <path d="M 0 58 Q 107.5 30 215 58 T 430 58 T 645 58 T 860 58 T 1075 58 T 1290 58 L 1290 96 L 0 96 Z" fill="url(#wave2)"/>
    </g>

    <!-- Front wave -->
    <g class="w1">
      <path d="M 0 64 Q 107.5 40 215 64 T 430 64 T 645 64 T 860 64 T 1075 64 T 1290 64 L 1290 96 L 0 96 Z" fill="url(#wave1)"/>
    </g>

    <text x="{W/2}" y="38" text-anchor="middle" fill="#e2e8f0" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="12.5" font-weight="600" letter-spacing="0.6">
      Thanks for visiting &#8226; Let&#39;s build something great together
    </text>
    <text x="{W/2}" y="78" text-anchor="middle" fill="#cbd5e1" fill-opacity="0.88" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="11">
      {USER_HANDLE}@github  &#183;  auto-updated daily via GitHub Actions
    </text>
  </g>

  <rect x="0.75" y="0.75" width="{W-1.5}" height="{H-1.5}" rx="13.5" fill="none" stroke="url(#fborder)" stroke-width="1.2" stroke-opacity="0.55"/>
</svg>
'''
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"wrote {out_path} ({len(svg)//1024} KB, {W}x{H})")


if __name__ == "__main__":
    make_hero_banner(os.path.join(ROOT, "hero-banner.svg"))
    make_footer_wave(os.path.join(ROOT, "footer-wave.svg"))

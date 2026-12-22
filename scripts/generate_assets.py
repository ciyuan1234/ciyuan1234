#!/usr/bin/env python3
"""
Deterministic generator for ciyuan1234 (KITE) GitHub profile — Style C (1-Bit Pixel Cartridge).
Warm tactile Playdate / retro indie cartridge aesthetic in matched Dark & Light themes.
Zero neon glows, zero gradients, zero external dependencies.
"""

from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)

FONT_MONO = "'SF Mono', 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

THEMES = {
    "dark": {
        "outer_bg": "#0d1117",
        "bg": "#161513",
        "surface": "#1c1b18",
        "ink": "#f4efe6",
        "muted": "#a59e91",
        "dim": "#3c3832",
        "dither": "#2f2c27",
        "coral": "#e07a5f",
        "sage": "#81b29a",
        "ochre": "#e6c25a",
        "shadow": "#f4efe6",
        "shadow_soft": "#3c3832",
    },
    "light": {
        "outer_bg": "#ffffff",
        "bg": "#f4f1ea",
        "surface": "#faf7f0",
        "ink": "#1c1b18",
        "muted": "#6c675d",
        "dim": "#d5cfc2",
        "dither": "#ddd7ca",
        "coral": "#d64933",
        "sage": "#3a7d5c",
        "ochre": "#c48f1d",
        "shadow": "#1c1b18",
        "shadow_soft": "#c9c2b4",
    },
}

# Crisp 5x7 pixel bitmap font for K I T E
PIXEL_FONT = {
    "K": [
        "10001",
        "10010",
        "10100",
        "11000",
        "10100",
        "10010",
        "10001",
    ],
    "I": [
        "11111",
        "00100",
        "00100",
        "00100",
        "00100",
        "00100",
        "11111",
    ],
    "T": [
        "11111",
        "00100",
        "00100",
        "00100",
        "00100",
        "00100",
        "00100",
    ],
    "E": [
        "11111",
        "10000",
        "10000",
        "11110",
        "10000",
        "10000",
        "11111",
    ],
}

# 8x8 pixel icons for each repository card
CARD_ICONS = {
    "kb": [
        "...11...",
        "...11...",
        "..1..1..",
        ".1....1.",
        "11....11",
        "11111111",
        "11....11",
        "........",
    ],
    "skills": [
        "........",
        "11......",
        ".11.....",
        "..11....",
        ".11.....",
        "11......",
        "....1111",
        "........",
    ],
    "pde": [
        "1.......",
        "1....11.",
        "1...1..1",
        "1..1....",
        "1.1.....",
        "11......",
        "11111111",
        "........",
    ],
    "clip": [
        "..1111..",
        ".1....1.",
        ".111111.",
        ".1....1.",
        ".1.11.1.",
        ".1.1..1.",
        ".111111.",
        "........",
    ],
}


def px_rect(x: int, y: int, w: int, h: int, fill: str) -> str:
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"/>'


def build_cloud(cx: int, cy: int, w_blocks: int, s: int, color: str) -> str:
    parts = [
        px_rect(cx, cy + 2 * s, w_blocks * s, s, color),
        px_rect(cx + 2 * s, cy + s, (w_blocks - 4) * s, s, color),
        px_rect(cx + 4 * s, cy, max(2, w_blocks - 8) * s, s, color),
    ]
    return "".join(parts)


def build_wordmark_pixels(start_x: int, start_y: int, block: int, ink: str, shadow: str) -> str:
    """Render 'KITE' using exact bitmap pixel squares with crisp 1-block hard drop shadow."""
    rects = []
    ox = start_x
    for ch in "KITE":
        bmp = PIXEL_FONT[ch]
        for r, row in enumerate(bmp):
            for c, bit in enumerate(row):
                if bit == "1":
                    # Hard pixel drop shadow
                    rects.append(px_rect(ox + c * block + 4, start_y + r * block + 4, block, block, shadow))
        for r, row in enumerate(bmp):
            for c, bit in enumerate(row):
                if bit == "1":
                    rects.append(px_rect(ox + c * block, start_y + r * block, block, block, ink))
        ox += 6 * block + 10
    return "\n      ".join(rects)


def build_pixel_kite(kx: int, ky: int, s: int, t: dict) -> str:
    """Build a crisp hand-crafted 1-bit pixel kite diamond + bows."""
    rects = []
    # Diamond body: dy from -6 to +7
    for dy in range(-6, 8):
        half = (6 + dy) if dy <= 0 else max(0, int((7 - dy) * 0.86))
        for dx in range(-half, half + 1):
            is_border = abs(dx) == half or dy == -6 or dy == 7
            is_spine = dx == 0 or dy == 0
            if is_border:
                col = t["ink"]
            elif is_spine:
                col = t["bg"]
            else:
                col = t["coral"] if (dx < 0 and dy < 0) or (dx > 0 and dy > 0) else t["sage"]
            rects.append(px_rect(kx + dx * s, ky + dy * s, s, s, col))

    # Trailing pixel tail + 2 coral pixel bows
    tail_offsets = [
        (1, 8), (2, 9), (2, 10), (3, 11), (4, 12),
        (5, 13), (5, 14), (6, 15), (7, 16), (8, 17),
    ]
    for idx, (dx, dy) in enumerate(tail_offsets):
        rects.append(px_rect(kx + dx * s, ky + dy * s, s, s, t["ink"]))
        if idx in (3, 7):
            rects.append(px_rect(kx + (dx - 1) * s, ky + dy * s, s, s, t["coral"]))
            rects.append(px_rect(kx + (dx + 1) * s, ky + dy * s, s, s, t["coral"]))

    return "\n        ".join(rects)


def generate_hero(mode: str) -> str:
    t = THEMES[mode]
    uid = f"h_{mode[0]}"
    s = 6  # crisp 6px pixel grid

    # Build classic 1-bit dithered horizon strip along bottom of inner window (y=234..264)
    dither_rects = []
    # Solid ground top edge
    dither_rects.append(px_rect(8, 238, 876, 4, t["ink"]))
    # Subtle retro 2-row checkerboard dither band
    for gx in range(8, 884, 12):
        dither_rects.append(px_rect(gx, 244, 6, 6, t["dither"]))
        dither_rects.append(px_rect(gx + 6, 250, 6, 6, t["dither"]))
        dither_rects.append(px_rect(gx, 256, 6, 6, t["dither"]))
    # Tiny decorative pixel grass tufts on horizon
    for tx in (64, 188, 392, 540, 796):
        dither_rects.append(px_rect(tx, 232, 6, 6, t["sage"]))
        dither_rects.append(px_rect(tx + 6, 235, 6, 3, t["sage"]))

    # Kite string pixel staircase curving from ground up to kite
    string_rects = []
    for i in range(18):
        sx = 668 - i * 8
        sy = 160 + i * 5
        if sy < 236:
            string_rects.append(px_rect(sx, sy, 4, 4, t["dim"]))

    # Accent pixel bar under wordmark
    bar_rects = []
    for i in range(28):
        bx = 52 + i * 12
        col = t["coral"] if i < 9 else (t["sage"] if i < 16 else (t["ochre"] if i < 20 else t["dim"]))
        bar_rects.append(px_rect(bx, 184, 6, 6, col))

    # Twinkling retro pixel stars / sky crosses
    stars = [
        (46, 56, "2.2s"), (154, 48, "3.1s"), (286, 62, "2.7s"),
        (418, 52, "3.5s"), (504, 78, "2.4s"), (596, 54, "2.9s"),
        (788, 58, "3.2s"), (836, 108, "2.5s"), (452, 134, "3.0s"),
    ]
    stars_svg = []
    for sx, sy, dur in stars:
        stars_svg.append(
            f'<rect x="{sx}" y="{sy}" width="4" height="4" fill="{t["dim"]}">'
            f'<animate attributeName="opacity" values="1;0.2;1" dur="{dur}" calcMode="discrete" repeatCount="indefinite"/>'
            f'</rect>'
        )

    # Classic retro window titlebar pinstripes (Mac OS / Playdate feel)
    pinstripes = []
    for py in (14, 18, 22, 26):
        pinstripes.append(f'<line x1="16" y1="{py}" x2="366" y2="{py}" stroke="{t["dim"]}" stroke-width="2"/>')
        pinstripes.append(f'<line x1="534" y1="{py}" x2="852" y2="{py}" stroke="{t["dim"]}" stroke-width="2"/>')

    wordmark = build_wordmark_pixels(52, 84, 12, t["ink"], t["dim"])
    kite_art = build_pixel_kite(692, 118, s, t)

    cloud1 = build_cloud(0, 62, 14, s, t["dither"])
    cloud2 = build_cloud(0, 46, 18, s, t["dither"])
    cloud3 = build_cloud(0, 88, 12, s, t["dither"])

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="278" viewBox="0 0 900 278" fill="none" shape-rendering="crispEdges" role="img" aria-label="KITE — 1-Bit Pixel Profile Banner">
  <defs>
    <clipPath id="{uid}_sky">
      <rect x="8" y="36" width="876" height="228"/>
    </clipPath>
  </defs>

  <!-- Hard Pixel Offset Drop Shadow -->
  <rect x="12" y="12" width="880" height="260" fill="{t['shadow']}"/>

  <!-- Outer Pixel Window Frame -->
  <rect x="6" y="6" width="880" height="260" fill="{t['bg']}" stroke="{t['ink']}" stroke-width="2"/>

  <!-- Classic Retro Window Title Bar -->
  <g>
    <rect x="7" y="7" width="878" height="29" fill="{t['surface']}"/>
    {''.join(pinstripes)}
    <rect x="374" y="10" width="152" height="22" fill="{t['surface']}"/>
    <text x="450" y="25" text-anchor="middle" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" letter-spacing="2.2" fill="{t['ink']}">KITE.ROM</text>
    <!-- Right square window glyph -->
    <rect x="860" y="14" width="14" height="14" fill="{t['bg']}" stroke="{t['ink']}" stroke-width="2"/>
    <rect x="864" y="18" width="6" height="6" fill="{t['coral']}"/>
    <line x1="6" y1="36" x2="886" y2="36" stroke="{t['ink']}" stroke-width="2"/>
  </g>

  <!-- Clipped Pixel Sky Stage -->
  <g clip-path="url(#{uid}_sky)">
    <!-- Twinkling Pixel Stars -->
    {''.join(stars_svg)}

    <!-- Drifting Pixel Clouds (Seamless Horizontal Loops) -->
    <g>
      <animateTransform attributeName="transform" type="translate" from="-120 0" to="920 0" dur="38s" repeatCount="indefinite"/>
      {cloud1}
    </g>
    <g>
      <animateTransform attributeName="transform" type="translate" from="320 0" to="1360 0" dur="52s" repeatCount="indefinite"/>
      {cloud2}
    </g>
    <g>
      <animateTransform attributeName="transform" type="translate" from="-520 0" to="520 0" dur="52s" repeatCount="indefinite"/>
      {cloud2}
    </g>
    <g>
      <animateTransform attributeName="transform" type="translate" from="560 0" to="1600 0" dur="31s" repeatCount="indefinite"/>
      {cloud3}
    </g>
    <g>
      <animateTransform attributeName="transform" type="translate" from="-480 0" to="560 0" dur="31s" repeatCount="indefinite"/>
      {cloud3}
    </g>

    <!-- Kite Diagonal String -->
    {''.join(string_rects)}

    <!-- Pixel Wordmark KITE -->
    <g>
      {wordmark}
    </g>

    <!-- Accent Pixel Bar & Quiet Mono Caption -->
    <g>
      {''.join(bar_rects)}
      <text x="52" y="214" font-family="{FONT_MONO}" font-size="12" font-weight="600" letter-spacing="1.4" fill="{t['muted']}">@ciyuan1234  //  OPEN SOURCE  ·  LOCAL-FIRST</text>
    </g>

    <!-- Stepped-Motion Floating Pixel Kite -->
    <g>
      <animateTransform attributeName="transform" type="translate" values="0,-6; 0,0; 0,6; 0,0; 0,-6" dur="2.6s" calcMode="discrete" repeatCount="indefinite"/>
      {kite_art}
    </g>

    <!-- Bottom 1-Bit Dithered Horizon -->
    <g>
      {''.join(dither_rects)}
    </g>
  </g>
</svg>
'''


def generate_divider(mode: str, label: str, right_tag: str, accent_key: str) -> str:
    t = THEMES[mode]
    accent = t[accent_key]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="38" viewBox="0 0 900 38" fill="none" shape-rendering="crispEdges" role="img" aria-label="{escape(label)}">
  <!-- Pixel Triangle Bullet -->
  <rect x="8" y="10" width="4" height="12" fill="{accent}"/>
  <rect x="12" y="12" width="4" height="8" fill="{accent}"/>
  <rect x="16" y="14" width="4" height="4" fill="{accent}"/>

  <text x="28" y="20" font-family="{FONT_MONO}" font-size="12" font-weight="700" letter-spacing="1.8" fill="{t['ink']}">{escape(label)}</text>
  <text x="892" y="20" text-anchor="end" font-family="{FONT_MONO}" font-size="11" font-weight="700" letter-spacing="1.4" fill="{accent}">{escape(right_tag)}</text>

  <!-- Crisp 2px Dashed Pixel Rule -->
  <line x1="8" y1="32" x2="892" y2="32" stroke="{t['muted']}" stroke-width="2" stroke-dasharray="6 6"/>
</svg>
'''


def build_card_icon(kind: str, ox: int, oy: int, px_size: int, color: str) -> str:
    bmp = CARD_ICONS[kind]
    rects = []
    for r, row in enumerate(bmp):
        for c, bit in enumerate(row):
            if bit == "1":
                rects.append(px_rect(ox + c * px_size, oy + r * px_size, px_size, px_size, color))
    return "".join(rects)


def generate_card(
    mode: str,
    title: str,
    desc: str,
    lang: str,
    tags: list[str],
    accent_key: str,
    icon_kind: str,
    slot_num: str,
) -> str:
    t = THEMES[mode]
    accent = t[accent_key]

    lang_w = int(len(lang) * 7.2 + 18)
    lang_x = 418 - lang_w

    # Bottom crisp rectangular micro-tags
    tag_svg = []
    tx = 22
    for tag in tags:
        tw = int(len(tag) * 6.8 + 16)
        tag_svg.append(
            f'<rect x="{tx}" y="114" width="{tw}" height="20" fill="{t["bg"]}" stroke="{t["dim"]}" stroke-width="1.5"/>'
            f'<text x="{tx + tw / 2:.1f}" y="127.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="10" font-weight="600" fill="{t["muted"]}">{escape(tag)}</text>'
        )
        tx += tw + 8

    icon_pixels = build_card_icon(icon_kind, 27, 29, 3, accent)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="440" height="156" viewBox="0 0 440 156" fill="none" shape-rendering="crispEdges" role="img" aria-label="{escape(title)} — {escape(desc)}">
  <!-- Hard 1-Bit Pixel Offset Shadow -->
  <rect x="8" y="8" width="428" height="144" fill="{t['shadow']}"/>

  <!-- Sharp Cartridge Body -->
  <rect x="2" y="2" width="428" height="144" fill="{t['surface']}" stroke="{t['ink']}" stroke-width="2"/>

  <!-- Cartridge Top Accent Strip & Grip Notches -->
  <rect x="4" y="4" width="424" height="6" fill="{accent}"/>
  <rect x="380" y="4" width="4" height="6" fill="{t['surface']}"/>
  <rect x="388" y="4" width="4" height="6" fill="{t['surface']}"/>
  <rect x="396" y="4" width="4" height="6" fill="{t['surface']}"/>

  <!-- Pixel Icon Box -->
  <rect x="20" y="22" width="38" height="38" fill="{t['bg']}" stroke="{t['ink']}" stroke-width="1.5"/>
  {icon_pixels}

  <!-- Cartridge Slot Number + Repo Name -->
  <text x="70" y="35" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" letter-spacing="1.2" fill="{accent}">SLOT {escape(slot_num)}</text>
  <text x="70" y="55" font-family="{FONT_MONO}" font-size="16.5" font-weight="700" fill="{t['ink']}">▸ {escape(title)}</text>

  <!-- Language Pixel Stamp -->
  <rect x="{lang_x}" y="26" width="{lang_w}" height="22" fill="{t['bg']}" stroke="{t['ink']}" stroke-width="1.5"/>
  <text x="{lang_x + lang_w / 2:.1f}" y="40.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="{t['ink']}">{escape(lang)}</text>

  <!-- 1-Line Crisp Technical Summary -->
  <text x="20" y="92" font-family="{FONT_MONO}" font-size="11.2" font-weight="500" fill="{t['muted']}">{escape(desc)}</text>

  <!-- Bottom Micro Tags -->
  {''.join(tag_svg)}

  <!-- Blinking Retro Enter Prompt -->
  <text x="414" y="129" text-anchor="end" font-family="{FONT_MONO}" font-size="13" font-weight="700" fill="{accent}">↵
    <animate attributeName="opacity" values="1;0.25;1" dur="1.6s" calcMode="discrete" repeatCount="indefinite"/>
  </text>
</svg>
'''


def generate_footer(mode: str) -> str:
    t = THEMES[mode]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="46" viewBox="0 0 900 46" fill="none" shape-rendering="crispEdges" role="img" aria-label="Praise the great spirit of open source.">
  <line x1="8" y1="8" x2="892" y2="8" stroke="{t['muted']}" stroke-width="2" stroke-dasharray="6 6"/>

  <text x="10" y="32" font-family="{FONT_MONO}" font-size="11" font-weight="600" letter-spacing="1.6" fill="{t['muted']}">PRAISE THE GREAT SPIRIT OF OPEN SOURCE.</text>

  <!-- Tiny Pixel Kite Stamp on Right -->
  <g transform="translate(772, 18)">
    <rect x="6" y="0" width="3" height="3" fill="{t['ink']}"/>
    <rect x="3" y="3" width="3" height="3" fill="{t['coral']}"/>
    <rect x="6" y="3" width="3" height="3" fill="{t['sage']}"/>
    <rect x="9" y="3" width="3" height="3" fill="{t['sage']}"/>
    <rect x="0" y="6" width="3" height="3" fill="{t['coral']}"/>
    <rect x="3" y="6" width="6" height="3" fill="{t['ink']}"/>
    <rect x="9" y="6" width="3" height="3" fill="{t['coral']}"/>
    <rect x="3" y="9" width="3" height="3" fill="{t['sage']}"/>
    <rect x="6" y="9" width="3" height="3" fill="{t['coral']}"/>
    <rect x="6" y="12" width="3" height="3" fill="{t['ink']}"/>
    <rect x="9" y="15" width="3" height="3" fill="{t['coral']}"/>
  </g>
  <text x="890" y="32" text-anchor="end" font-family="{FONT_MONO}" font-size="11" font-weight="600" letter-spacing="1.2" fill="{t['muted']}">@ciyuan1234</text>
</svg>
'''


CARDS = [
    {
        "slug": "kb",
        "slot": "01",
        "title": "kite-agent-kb",
        "desc": "Multi-agent local knowledge architecture & skill protocol",
        "lang": "Shell",
        "tags": ["Markdown", "Local-First"],
        "accent": "sage",
        "icon": "kb",
    },
    {
        "slug": "skills",
        "slot": "02",
        "title": "MCM_skills",
        "desc": "Verifiable AI workflow pack · data contracts & PDE gates",
        "lang": "Python",
        "tags": ["Agent Skills", "Contracts"],
        "accent": "coral",
        "icon": "skills",
    },
    {
        "slug": "pde",
        "slot": "03",
        "title": "MCM_2026",
        "desc": "Reproducible 1D radial heat-moisture FVM PDE solver",
        "lang": "Python",
        "tags": ["FVM / PDE", "60 Tests"],
        "accent": "ochre",
        "icon": "pde",
    },
    {
        "slug": "clip",
        "slot": "04",
        "title": "KiteClipboard",
        "desc": "Local-first native macOS clipboard & quick-paste utility",
        "lang": "Swift",
        "tags": ["SwiftUI", "AppKit"],
        "accent": "sage",
        "icon": "clip",
    },
]


def main() -> None:
    for mode in ("dark", "light"):
        (ASSETS / f"hero-{mode}.svg").write_text(generate_hero(mode), encoding="utf-8")
        (ASSETS / f"section-works-{mode}.svg").write_text(
            generate_divider(mode, "SELECT CARTRIDGE [04]", "PRESS ↵ TO OPEN", "coral"),
            encoding="utf-8",
        )
        (ASSETS / f"section-activity-{mode}.svg").write_text(
            generate_divider(mode, "ACTIVITY LOG // PIXEL SNAKE", "AUTO-SYNCED", "sage"),
            encoding="utf-8",
        )
        (ASSETS / f"footer-{mode}.svg").write_text(generate_footer(mode), encoding="utf-8")
        for c in CARDS:
            svg = generate_card(
                mode=mode,
                title=c["title"],
                desc=c["desc"],
                lang=c["lang"],
                tags=c["tags"],
                accent_key=c["accent"],
                icon_kind=c["icon"],
                slot_num=c["slot"],
            )
            (ASSETS / f"card-{c['slug']}-{mode}.svg").write_text(svg, encoding="utf-8")

    print(f"Generated {len(list(ASSETS.glob('*.svg')))} Style C pixel SVG assets in {ASSETS}")


if __name__ == "__main__":
    main()

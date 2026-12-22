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


def hex_to_rgba(hex_color: str, alpha: int = 255) -> tuple[int, int, int, int]:
    h = hex_color.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), alpha)


def generate_artwork_hero_images() -> None:
    """Compose the restored HD komorebi artwork inside Style C's crisp 1-bit KITE.ROM pixel window."""
    src_path = ASSETS / "komorebi-hd.jpg"
    if not src_path.exists():
        print("Warning: komorebi-hd.jpg not found, skipping artwork hero banner generation.")
        return

    from PIL import Image, ImageDraw, ImageFilter, ImageFont

    src = Image.open(src_path).convert("RGBA")

    # Retina 1600px wide frame (exact 16:9 artwork inside, ~1600x1014 total)
    W = 1600
    pad = 10
    shadow = 12
    border = 4
    win_x0, win_y0 = pad, pad
    win_w = W - pad * 2 - shadow  # 1568
    inner_w = win_w - border * 2  # 1560

    title_h = 56
    art_w = inner_w               # 1560
    art_h = round(art_w * 9 / 16) # 878 (exact 16:9 full image, zero cropping!)
    status_h = 50

    win_h = border + title_h + border + art_h + border + status_h + border
    H = pad + win_h + shadow + pad

    art_resized = src.resize((art_w, art_h), Image.Resampling.LANCZOS)
    # Gentle clarity polish for crisp Retina presentation
    art_rgb = art_resized.convert("RGB").filter(ImageFilter.UnsharpMask(radius=0.8, percent=45, threshold=2))
    art_final = art_rgb.convert("RGBA")

    # Load crisp system monospace font
    font_bold = None
    font_reg = None
    for fpath in ("/System/Library/Fonts/Menlo.ttc", "/System/Library/Fonts/SFNSMono.ttf"):
        if Path(fpath).exists():
            try:
                font_bold = ImageFont.truetype(fpath, 22, index=1 if fpath.endswith(".ttc") else 0)
                font_reg = ImageFont.truetype(fpath, 19, index=0)
                break
            except Exception:
                pass
    if font_bold is None:
        font_bold = ImageFont.load_default()
        font_reg = ImageFont.load_default()

    for mode in ("dark", "light"):
        t = THEMES[mode]
        canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        draw = ImageDraw.Draw(canvas)

        ink = hex_to_rgba(t["ink"])
        surface = hex_to_rgba(t["surface"])
        bg = hex_to_rgba(t["bg"])
        dim = hex_to_rgba(t["dim"])
        muted = hex_to_rgba(t["muted"])
        coral = hex_to_rgba(t["coral"])
        sage = hex_to_rgba(t["sage"])
        ochre = hex_to_rgba(t["ochre"])

        # 1. Hard 1-bit pixel drop shadow
        draw.rectangle(
            [win_x0 + shadow, win_y0 + shadow, win_x0 + win_w + shadow - 1, win_y0 + win_h + shadow - 1],
            fill=ink,
        )

        # 2. Outer solid ink frame & inner fill
        draw.rectangle([win_x0, win_y0, win_x0 + win_w - 1, win_y0 + win_h - 1], fill=ink)
        ix0 = win_x0 + border
        iy0 = win_y0 + border
        ix1 = win_x0 + win_w - border - 1
        draw.rectangle([ix0, iy0, ix1, win_y0 + win_h - border - 1], fill=surface)

        # 3. Top Vintage Title Bar (pinstripes + centered KITE.ROM + coral pixel button)
        title_y1 = iy0 + title_h - 1
        # Pinstripes (4 crisp horizontal lines)
        label = "KITE.ROM"
        bbox = draw.textbbox((0, 0), label, font=font_bold)
        tw = bbox[2] - bbox[0]
        th = bbox[3] - bbox[1]
        cx = win_x0 + win_w // 2
        gap_half = tw // 2 + 34

        for py in (iy0 + 14, iy0 + 22, iy0 + 30, iy0 + 38):
            draw.rectangle([ix0 + 58, py, cx - gap_half, py + 3], fill=dim)
            draw.rectangle([cx + gap_half, py, ix1 - 58, py + 3], fill=dim)

        # Tiny pixel kite glyph on left of titlebar
        kx, ky = ix0 + 20, iy0 + 14
        for dx, dy, col in [
            (2, 0, ink),
            (1, 1, coral), (2, 1, sage), (3, 1, sage),
            (0, 2, coral), (1, 2, ink), (2, 2, ink), (3, 2, coral),
            (1, 3, sage), (2, 3, coral),
            (2, 4, ink), (3, 5, coral),
        ]:
            draw.rectangle([kx + dx * 4, ky + dy * 4, kx + dx * 4 + 3, ky + dy * 4 + 3], fill=col)

        # Centered KITE.ROM text
        draw.text((cx - tw // 2, iy0 + (title_h - th) // 2 - 2), label, font=font_bold, fill=ink)

        # Right classic square close box with coral pixel core
        bx0 = ix1 - 40
        by0 = iy0 + 14
        draw.rectangle([bx0, by0, bx0 + 27, by0 + 27], fill=ink)
        draw.rectangle([bx0 + 4, by0 + 4, bx0 + 23, by0 + 23], fill=bg)
        draw.rectangle([bx0 + 9, by0 + 9, bx0 + 18, by0 + 18], fill=coral)

        # Horizontal rule below title bar
        div1_y = title_y1 + 1
        draw.rectangle([win_x0, div1_y, win_x0 + win_w - 1, div1_y + border - 1], fill=ink)

        # 4. Paste full crystal-sharp 16:9 restored artwork (100% unobstructed!)
        art_y0 = div1_y + border
        canvas.paste(art_final, (ix0, art_y0))

        # Horizontal rule below artwork
        div2_y = art_y0 + art_h
        draw.rectangle([win_x0, div2_y, win_x0 + win_w - 1, div2_y + border - 1], fill=ink)

        # 5. Bottom 1-Bit Status Bar (Zero overlap on artwork!)
        st_y0 = div2_y + border
        draw.rectangle([ix0, st_y0, ix1, st_y0 + status_h - 1], fill=surface)

        # Left pixel accent dot + KITE // @ciyuan1234
        draw.rectangle([ix0 + 22, st_y0 + 19, ix0 + 33, st_y0 + 30], fill=sage)
        left_title = "KITE"
        lt_box = draw.textbbox((0, 0), left_title, font=font_bold)
        lt_w = lt_box[2] - lt_box[0]
        lt_h = lt_box[3] - lt_box[1]
        draw.text((ix0 + 48, st_y0 + (status_h - lt_h) // 2 - 2), left_title, font=font_bold, fill=ink)

        handle_txt = "//  @ciyuan1234"
        ht_box = draw.textbbox((0, 0), handle_txt, font=font_reg)
        ht_h = ht_box[3] - ht_box[1]
        draw.text((ix0 + 48 + lt_w + 18, st_y0 + (status_h - ht_h) // 2 - 2), handle_txt, font=font_reg, fill=muted)

        # Right side: harmonized 3-chip pixel palette (coral + sage + ochre) + OPEN SOURCE · LOCAL-FIRST
        right_txt = "OPEN SOURCE  ·  LOCAL-FIRST"
        rt_box = draw.textbbox((0, 0), right_txt, font=font_reg)
        rt_w = rt_box[2] - rt_box[0]
        rt_h = rt_box[3] - rt_box[1]
        rt_x = ix1 - 24 - rt_w
        draw.text((rt_x, st_y0 + (status_h - rt_h) // 2 - 2), right_txt, font=font_reg, fill=muted)

        # 3 crisp color swatches before right text
        chip_x = rt_x - 56
        for idx_c, col in enumerate((coral, sage, ochre)):
            cx0 = chip_x + idx_c * 14
            draw.rectangle([cx0, st_y0 + 20, cx0 + 9, st_y0 + 29], fill=col)

        out_webp = ASSETS / f"hero-{mode}.webp"
        canvas.save(out_webp, "WEBP", quality=93, method=6)
        print(f"Generated {out_webp.name}: {canvas.size}, {out_webp.stat().st_size // 1024} KB")


def main() -> None:
    generate_artwork_hero_images()
    for mode in ("dark", "light"):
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

    print(f"Generated Style C assets in {ASSETS}")


if __name__ == "__main__":
    main()

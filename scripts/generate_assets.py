#!/usr/bin/env python3
"""
Deterministic generator for ciyuan1234 (KITE) GitHub profile — Style C v2 (Komorebi 1-Bit Pixel Edition).
- Cinematic 2:1 Animated WebP hero banner: restored HD komorebi artwork inside a KITE.ROM 1-bit pixel window
  with gentle drifting golden pixel petals, twinkling sunlight glints, and animated pixel chrome.
- 4 painting-harmonized animated 1-bit game cartridge SVGs (Leaf Sage / Blossom Gold / Summer Sky / Sailor Teal).
- Matched Dark & Light editions with zero external dependencies.
"""

from pathlib import Path
from html import escape
import math

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)

FONT_MONO = "'SF Mono', 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

# Komorebi-harmonized 1-bit palettes (extracted directly from the sunlit leaves, yellow blossoms, summer sky & sailor teal)
THEMES = {
    "dark": {
        "bg": "#151816",
        "surface": "#1b201d",
        "ink": "#f2efe6",
        "text": "#c8c4b8",
        "muted": "#959a92",
        "dim": "#363e38",
        "sage": "#85b867",    # sunlit tree leaves
        "gold": "#e8c55a",    # yellow blossoms & dappled sunlight
        "sky": "#74b4e6",     # clear summer sky
        "teal": "#5aa88c",    # sailor uniform pine-teal
        "shadow": "#f2efe6",
    },
    "light": {
        "bg": "#f5f2ea",
        "surface": "#fbf9f3",
        "ink": "#1a211d",
        "text": "#464e48",
        "muted": "#677068",
        "dim": "#d3d0c4",
        "sage": "#3b7a46",
        "gold": "#b88918",
        "sky": "#2b72ad",
        "teal": "#2a6e58",
        "shadow": "#1a211d",
    },
}

# 8x8 pixel icons for each repository cartridge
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
        "....2222",
        "........",
    ],
    "pde": [
        "1.......",
        "1....22.",
        "1...2..2",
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
        ".1.22.1.",
        ".1.2..1.",
        ".111111.",
        "........",
    ],
}


def hex_to_rgba(hex_color: str, alpha: int = 255) -> tuple[int, int, int, int]:
    h = hex_color.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), alpha)


def draw_pixel_kite_pil(draw, kx: int, ky: int, s: int, ink, gold, sage, sky) -> None:
    for dx, dy, col in [
        (2, 0, ink),
        (1, 1, gold), (2, 1, sage), (3, 1, sage),
        (0, 2, gold), (1, 2, ink), (2, 2, ink), (3, 2, gold),
        (1, 3, sage), (2, 3, sky),
        (2, 4, ink), (3, 5, gold),
    ]:
        draw.rectangle([kx + dx * s, ky + dy * s, kx + dx * s + s - 1, ky + dy * s + s - 1], fill=col)


def generate_animated_hero_webps() -> None:
    """
    Generate cinematic 2:1 Animated WebP hero banners (Dark & Light):
    - Restored HD komorebi artwork framed inside KITE.ROM 1-bit pixel window (cropped cleanly to 1560x660 so
      the hero + top cartridges sit comfortably on the first screen without clipping her face, hair, or collar).
    - 24-frame seamless loop (3.0s) with gentle drifting golden pixel blossom petals, subtle twinkling komorebi
      sunlight cross-glints, bobbing pixel kite icon, and retro blinking status cursor.
    """
    src_path = ASSETS / "komorebi-hd.jpg"
    if not src_path.exists():
        print("Warning: komorebi-hd.jpg not found, skipping hero generation.")
        return

    from PIL import Image, ImageDraw, ImageFilter, ImageFont

    src = Image.open(src_path).convert("RGB")
    # Cinematic crop: keep top 0%..75.5% (preserves full canopy, blossoms, face, hair, sailor collar & bow!)
    crop_h = round(src.height * 0.755)
    src_crop = src.crop((0, 0, src.width, crop_h))

    W = 1600
    pad = 10
    shadow = 12
    border = 4
    win_x0, win_y0 = pad, pad
    win_w = W - pad * 2 - shadow  # 1568
    inner_w = win_w - border * 2  # 1560

    title_h = 54
    art_w = inner_w               # 1560
    art_h = round(art_w * crop_h / src.width)  # ~662 (crisp ~2.35:1 cinematic aspect!)
    status_h = 48

    win_h = border + title_h + border + art_h + border + status_h + border
    H = pad + win_h + shadow + pad

    art_resized = src_crop.resize((art_w, art_h), Image.Resampling.LANCZOS)
    art_sharp = art_resized.filter(ImageFilter.UnsharpMask(radius=0.8, percent=48, threshold=2)).convert("RGBA")

    font_bold = None
    font_reg = None
    for fpath in ("/System/Library/Fonts/Menlo.ttc", "/System/Library/Fonts/SFNSMono.ttf"):
        if Path(fpath).exists():
            try:
                font_bold = ImageFont.truetype(fpath, 21, index=1 if fpath.endswith(".ttc") else 0)
                font_reg = ImageFont.truetype(fpath, 18, index=0)
                break
            except Exception:
                pass
    if font_bold is None:
        font_bold = ImageFont.load_default()
        font_reg = ImageFont.load_default()

    # Drifting golden pixel blossom petals — positioned on left/right foliage & sky, NEVER crossing her face!
    # Each petal loops seamlessly over N_FRAMES by wrapping within its drift corridor with smooth alpha fade-in/out.
    N_FRAMES = 24
    FRAME_MS = 125  # 8 fps retro stepped feel, 3.0s seamless loop

    # (start_x, start_y, dx_total, dy_total, phase_offset, size, variant)
    PETALS = [
        (190, 42, -52, 190, 0.00, 6, 0),
        (345, 18, -44, 175, 0.42, 5, 1),
        (125, 290, -38, 165, 0.72, 6, 1),
        (420, 420, -40, 150, 0.25, 5, 0),
        (1170, 58, -56, 200, 0.15, 6, 0),
        (1360, 140, -48, 185, 0.58, 6, 1),
        (1460, 320, -42, 170, 0.85, 5, 0),
        (1245, 390, -50, 165, 0.33, 5, 1),
    ]

    # Subtle komorebi sunlight pixel sparkle crosses (+) near bright backlit branches/blossoms
    GLINTS = [
        (1062, 128, 0.00, 4),  # right next to the painted sun-flare!
        (1148, 86, 0.35, 3),
        (292, 92, 0.62, 3),
        (1312, 232, 0.18, 3),
        (510, 74, 0.78, 3),
    ]

    ix0 = win_x0 + border
    iy0 = win_y0 + border
    ix1 = win_x0 + win_w - border - 1
    div1_y = iy0 + title_h
    art_y0 = div1_y + border
    div2_y = art_y0 + art_h
    st_y0 = div2_y + border

    for mode in ("dark", "light"):
        t = THEMES[mode]
        ink = hex_to_rgba(t["ink"])
        surface = hex_to_rgba(t["surface"])
        bg = hex_to_rgba(t["bg"])
        dim = hex_to_rgba(t["dim"])
        muted = hex_to_rgba(t["muted"])
        sage = hex_to_rgba(t["sage"])
        gold = hex_to_rgba(t["gold"])
        sky = hex_to_rgba(t["sky"])
        teal = hex_to_rgba(t["teal"])

        # Pre-render static base canvas once per theme
        base = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        bd = ImageDraw.Draw(base)

        # Hard pixel offset drop shadow
        bd.rectangle(
            [win_x0 + shadow, win_y0 + shadow, win_x0 + win_w + shadow - 1, win_y0 + win_h + shadow - 1],
            fill=ink,
        )
        # Window border + surface
        bd.rectangle([win_x0, win_y0, win_x0 + win_w - 1, win_y0 + win_h - 1], fill=ink)
        bd.rectangle([ix0, iy0, ix1, win_y0 + win_h - border - 1], fill=surface)

        # Top titlebar pinstripes + centered KITE.ROM
        label = "KITE.ROM"
        bbox = bd.textbbox((0, 0), label, font=font_bold)
        tw = bbox[2] - bbox[0]
        th = bbox[3] - bbox[1]
        cx = win_x0 + win_w // 2
        gap_half = tw // 2 + 34

        for py in (iy0 + 13, iy0 + 21, iy0 + 29, iy0 + 37):
            bd.rectangle([ix0 + 56, py, cx - gap_half, py + 3], fill=dim)
            bd.rectangle([cx + gap_half, py, ix1 - 56, py + 3], fill=dim)

        bd.text((cx - tw // 2, iy0 + (title_h - th) // 2 - 2), label, font=font_bold, fill=ink)

        # Right classic square button (gold pixel core matching blossoms)
        bx0 = ix1 - 38
        by0 = iy0 + 13
        bd.rectangle([bx0, by0, bx0 + 27, by0 + 27], fill=ink)
        bd.rectangle([bx0 + 4, by0 + 4, bx0 + 23, by0 + 23], fill=bg)
        bd.rectangle([bx0 + 9, by0 + 9, bx0 + 18, by0 + 18], fill=gold)

        # Horizontal rules & artwork
        bd.rectangle([win_x0, div1_y, win_x0 + win_w - 1, div1_y + border - 1], fill=ink)
        base.paste(art_sharp, (ix0, art_y0))
        bd.rectangle([win_x0, div2_y, win_x0 + win_w - 1, div2_y + border - 1], fill=ink)

        # Bottom status bar static text
        bd.rectangle([ix0, st_y0, ix1, st_y0 + status_h - 1], fill=surface)
        left_title = "KITE"
        lt_box = bd.textbbox((0, 0), left_title, font=font_bold)
        lt_w = lt_box[2] - lt_box[0]
        lt_h = lt_box[3] - lt_box[1]
        bd.text((ix0 + 46, st_y0 + (status_h - lt_h) // 2 - 2), left_title, font=font_bold, fill=ink)

        handle_txt = "//  @ciyuan1234"
        ht_box = bd.textbbox((0, 0), handle_txt, font=font_reg)
        ht_h = ht_box[3] - ht_box[1]
        bd.text((ix0 + 46 + lt_w + 18, st_y0 + (status_h - ht_h) // 2 - 2), handle_txt, font=font_reg, fill=muted)

        right_txt = "OPEN SOURCE · LOCAL-FIRST"
        rt_box = bd.textbbox((0, 0), right_txt, font=font_reg)
        rt_w = rt_box[2] - rt_box[0]
        rt_h = rt_box[3] - rt_box[1]
        rt_x = ix1 - 44 - rt_w
        bd.text((rt_x, st_y0 + (status_h - rt_h) // 2 - 2), right_txt, font=font_reg, fill=muted)

        # 4 painting-harmonized color swatches (leaf sage, blossom gold, summer sky, sailor teal)
        chip_x = rt_x - 70
        for idx_c, col in enumerate((sage, gold, sky, teal)):
            cx0 = chip_x + idx_c * 14
            bd.rectangle([cx0, st_y0 + 19, cx0 + 9, st_y0 + 28], fill=col)

        # Generate 24 crisp animation frames
        frames = []
        for f in range(N_FRAMES):
            u = f / N_FRAMES  # [0, 1)
            frame = base.copy()
            overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            od = ImageDraw.Draw(overlay)

            # A. Titlebar mini pixel kite gently bobbing 1 step up/down
            bob = -2 if (f % 12) < 6 else 2
            draw_pixel_kite_pil(od, ix0 + 18, iy0 + 14 + bob, 4, ink, gold, sage, sky)

            # B. Bottom-left pulsing leaf-sage LED + bottom-right blinking retro cursor
            led_col = sage if (f % 8) < 5 else gold
            od.rectangle([ix0 + 22, st_y0 + 18, ix0 + 32, st_y0 + 28], fill=led_col)
            if (f % 8) < 4:
                od.rectangle([ix1 - 30, st_y0 + 15, ix1 - 19, st_y0 + 32], fill=gold)

            # C. Drifting golden pixel petals inside artwork bounds
            for sx, sy, dx_tot, dy_tot, phase, ps, var in PETALS:
                p = (u + phase) % 1.0
                # Smooth fade in/out at start & end of drift corridor so loop is 100% invisible!
                alpha_f = math.sin(p * math.pi)
                alpha = int(min(1.0, alpha_f * 1.45) * 230)
                if alpha < 25:
                    continue
                sway = math.sin(p * math.tau * 1.0 + phase * 6.0) * 14
                px = int(ix0 + sx + dx_tot * p + sway)
                py = int(art_y0 + sy + dy_tot * p)
                # Clamp strictly inside artwork box
                if not (ix0 + 8 <= px <= ix1 - 16 and art_y0 + 8 <= py <= div2_y - 16):
                    continue
                # Crisp 2-tone pixel blossom petal (warm gold core + soft cream highlight)
                petal_core = (246, 214, 102, alpha)
                petal_hi = (255, 248, 206, alpha)
                petal_sh = (212, 168, 56, int(alpha * 0.85))
                # Snap to 2px grid for authentic pixel crispness
                px -= px % 2
                py -= py % 2
                if (f // 3 + var) % 2 == 0:
                    # Tilted right petal
                    od.rectangle([px, py, px + ps - 1, py + ps - 1], fill=petal_hi)
                    od.rectangle([px + ps, py + ps // 2, px + ps * 2 - 1, py + ps + ps // 2 - 1], fill=petal_core)
                    od.rectangle([px + ps // 2, py + ps, px + ps + ps // 2 - 1, py + ps * 2 - 1], fill=petal_sh)
                else:
                    # Tilted left petal
                    od.rectangle([px + ps, py, px + ps * 2 - 1, py + ps - 1], fill=petal_hi)
                    od.rectangle([px, py + ps // 2, px + ps - 1, py + ps + ps // 2 - 1], fill=petal_core)
                    od.rectangle([px + ps // 2, py + ps, px + ps + ps // 2 - 1, py + ps * 2 - 1], fill=petal_sh)

            # D. Subtle twinkling komorebi sunlight pixel crosses (+)
            for gx, gy, phase, gs in GLINTS:
                p = (u + phase) % 1.0
                pulse = max(0.0, math.sin(p * math.pi))
                if pulse < 0.32:
                    continue
                a_hi = int(pulse * 225)
                a_lo = int(pulse * 125)
                cx_g = ix0 + gx
                cy_g = art_y0 + gy
                od.rectangle([cx_g, cy_g, cx_g + gs - 1, cy_g + gs - 1], fill=(255, 253, 232, a_hi))
                if pulse > 0.62:
                    od.rectangle([cx_g - gs, cy_g, cx_g - 1, cy_g + gs - 1], fill=(255, 245, 190, a_lo))
                    od.rectangle([cx_g + gs, cy_g, cx_g + gs * 2 - 1, cy_g + gs - 1], fill=(255, 245, 190, a_lo))
                    od.rectangle([cx_g, cy_g - gs, cx_g + gs - 1, cy_g - 1], fill=(255, 245, 190, a_lo))
                    od.rectangle([cx_g, cy_g + gs, cx_g + gs - 1, cy_g + gs * 2 - 1], fill=(255, 245, 190, a_lo))

            frame = Image.alpha_composite(frame, overlay)
            frames.append(frame)

        out_webp = ASSETS / f"hero-{mode}.webp"
        frames[0].save(
            out_webp,
            format="WEBP",
            save_all=True,
            append_images=frames[1:],
            duration=FRAME_MS,
            loop=0,
            quality=86,
            method=4,
            minimize_size=True,
        )
        print(f"Generated animated {out_webp.name}: {frames[0].size}, {len(frames)} frames, {out_webp.stat().st_size // 1024} KB")


def px_rect(x: int, y: int, w: int, h: int, fill: str) -> str:
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"/>'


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
  <line x1="8" y1="32" x2="892" y2="32" stroke="{t['dim']}" stroke-width="2" stroke-dasharray="6 6"/>
</svg>
'''


def build_card_icon(kind: str, ox: int, oy: int, px_size: int, color: str, hi_color: str) -> str:
    bmp = CARD_ICONS[kind]
    rects = []
    for r, row in enumerate(bmp):
        for c, bit in enumerate(row):
            if bit == "1":
                rects.append(px_rect(ox + c * px_size, oy + r * px_size, px_size, px_size, color))
            elif bit == "2":
                # Animated accent pixels inside each 8x8 cartridge icon!
                rects.append(
                    f'<rect x="{ox + c * px_size}" y="{oy + r * px_size}" width="{px_size}" height="{px_size}" fill="{hi_color}">'
                    f'<animate attributeName="opacity" values="1;0.25;1" dur="1.8s" calcMode="discrete" repeatCount="indefinite"/>'
                    f'</rect>'
                )
    return "".join(rects)


def generate_card(
    mode: str,
    title: str,
    desc: str,
    lang: str,
    stamp: str,
    tags: list[str],
    accent_key: str,
    icon_kind: str,
    slot_num: str,
) -> str:
    t = THEMES[mode]
    accent = t[accent_key]
    hi = t["gold"] if accent_key != "gold" else t["ink"]

    lang_w = int(len(lang) * 7.2 + 18)
    lang_x = 416 - lang_w

    tag_svg = []
    tx = 20
    for tag in tags:
        tw = int(len(tag) * 6.8 + 16)
        tag_svg.append(
            f'<rect x="{tx}" y="114" width="{tw}" height="20" fill="{t["bg"]}" stroke="{t["dim"]}" stroke-width="1.5"/>'
            f'<text x="{tx + tw / 2:.1f}" y="127.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="10" font-weight="600" fill="{t["muted"]}">{escape(tag)}</text>'
        )
        tx += tw + 8

    icon_pixels = build_card_icon(icon_kind, 27, 29, 3, accent, hi)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="440" height="158" viewBox="0 0 440 158" fill="none" shape-rendering="crispEdges" role="img" aria-label="{escape(title)} — {escape(desc)}">
  <!-- Hard 1-Bit Pixel Offset Shadow -->
  <rect x="8" y="8" width="428" height="146" fill="{t['shadow']}"/>

  <!-- Sharp Cartridge Body -->
  <rect x="2" y="2" width="428" height="146" fill="{t['surface']}" stroke="{t['ink']}" stroke-width="2"/>

  <!-- Cartridge Top Accent Strip & Authentic Grip Notches -->
  <rect x="4" y="4" width="424" height="6" fill="{accent}"/>
  <rect x="378" y="4" width="4" height="6" fill="{t['surface']}"/>
  <rect x="386" y="4" width="4" height="6" fill="{t['surface']}"/>
  <rect x="394" y="4" width="4" height="6" fill="{t['surface']}"/>

  <!-- Pixel Icon Box -->
  <rect x="20" y="22" width="38" height="38" fill="{t['bg']}" stroke="{t['ink']}" stroke-width="1.5"/>
  {icon_pixels}

  <!-- Cartridge Slot + Micro Stamp + Repo Name -->
  <text x="70" y="34" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" letter-spacing="1.2" fill="{accent}">SLOT {escape(slot_num)} · {escape(stamp)}</text>
  <text x="70" y="55" font-family="{FONT_MONO}" font-size="16.5" font-weight="700" fill="{t['ink']}">▸ {escape(title)}</text>

  <!-- Language Pixel Stamp -->
  <rect x="{lang_x}" y="25" width="{lang_w}" height="22" fill="{t['bg']}" stroke="{t['ink']}" stroke-width="1.5"/>
  <text x="{lang_x + lang_w / 2:.1f}" y="39.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="{t['ink']}">{escape(lang)}</text>

  <!-- Crisp Technical Summary -->
  <text x="20" y="88" font-family="{FONT_MONO}" font-size="11.2" font-weight="500" fill="{t['text']}">{escape(desc)}</text>

  <!-- Subtle Inner Dashed Divider -->
  <line x1="20" y1="103" x2="416" y2="103" stroke="{t['dim']}" stroke-width="1.5" stroke-dasharray="4 4"/>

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
  <line x1="8" y1="8" x2="892" y2="8" stroke="{t['dim']}" stroke-width="2" stroke-dasharray="6 6"/>

  <text x="10" y="32" font-family="{FONT_MONO}" font-size="11" font-weight="600" letter-spacing="1.6" fill="{t['muted']}">PRAISE THE GREAT SPIRIT OF OPEN SOURCE.</text>

  <!-- Harmonized Komorebi Pixel Kite Stamp -->
  <g transform="translate(772, 18)">
    <rect x="6" y="0" width="3" height="3" fill="{t['ink']}"/>
    <rect x="3" y="3" width="3" height="3" fill="{t['gold']}"/>
    <rect x="6" y="3" width="3" height="3" fill="{t['sage']}"/>
    <rect x="9" y="3" width="3" height="3" fill="{t['sage']}"/>
    <rect x="0" y="6" width="3" height="3" fill="{t['gold']}"/>
    <rect x="3" y="6" width="6" height="3" fill="{t['ink']}"/>
    <rect x="9" y="6" width="3" height="3" fill="{t['gold']}"/>
    <rect x="3" y="9" width="3" height="3" fill="{t['sage']}"/>
    <rect x="6" y="9" width="3" height="3" fill="{t['sky']}"/>
    <rect x="6" y="12" width="3" height="3" fill="{t['ink']}"/>
    <rect x="9" y="15" width="3" height="3" fill="{t['gold']}"/>
  </g>
  <text x="890" y="32" text-anchor="end" font-family="{FONT_MONO}" font-size="11" font-weight="600" letter-spacing="1.2" fill="{t['muted']}">@ciyuan1234</text>
</svg>
'''


CARDS = [
    {
        "slug": "kb",
        "slot": "01",
        "stamp": "LOCAL KB",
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
        "stamp": "WORKFLOW",
        "title": "MCM_skills",
        "desc": "Verifiable AI workflow pack · data contracts & PDE gates",
        "lang": "Python",
        "tags": ["Agent Skills", "Contracts"],
        "accent": "gold",
        "icon": "skills",
    },
    {
        "slug": "pde",
        "slot": "03",
        "stamp": "60 TESTS",
        "title": "MCM_2026",
        "desc": "Reproducible 1D radial heat-moisture FVM PDE solver",
        "lang": "Python",
        "tags": ["FVM / PDE", "Reproducible"],
        "accent": "sky",
        "icon": "pde",
    },
    {
        "slug": "clip",
        "slot": "04",
        "stamp": "MACOS 14+",
        "title": "KiteClipboard",
        "desc": "Local-first native macOS clipboard & quick-paste utility",
        "lang": "Swift",
        "tags": ["SwiftUI", "AppKit"],
        "accent": "teal",
        "icon": "clip",
    },
]


def main() -> None:
    generate_animated_hero_webps()
    for mode in ("dark", "light"):
        (ASSETS / f"section-works-{mode}.svg").write_text(
            generate_divider(mode, "SELECT CARTRIDGE [04]", "PRESS ↵ TO OPEN", "gold"),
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
                stamp=c["stamp"],
                tags=c["tags"],
                accent_key=c["accent"],
                icon_kind=c["icon"],
                slot_num=c["slot"],
            )
            (ASSETS / f"card-{c['slug']}-{mode}.svg").write_text(svg, encoding="utf-8")

    print(f"Generated Style C v2 Komorebi assets in {ASSETS}")


if __name__ == "__main__":
    main()

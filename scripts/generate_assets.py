#!/usr/bin/env python3
"""
Deterministic generator for ciyuan1234 (kite) GitHub profile — v6 (P3 Signed Postcard Komorebi Edition).
- P3 Hero: Borderless feathered Animated WebP (30-frame silky painterly drifting golden blossom petals
  & sunlit dust motes) paired with a calligraphic pressure-tapered fountain-pen 'Kite' signature,
  refined Songti motto, and tilted double-ring circular ink postmark ('KITE / 2026 / OPEN SRC').
- Selected work: Box-free transparent hairline rows blending natively into GitHub Dark and Light modes.
- Paired with continuous eat-and-regrow Komorebi contribution snake via .github/workflows/snake.yml.
"""

from pathlib import Path
from html import escape
import argparse
import math

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)

FONT_SERIF = "'New York', 'Iowan Old Style', Georgia, 'Songti SC', serif"
FONT_SANS = "-apple-system, BlinkMacSystemFont, 'PingFang SC', 'Hiragino Sans GB', 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_MONO = "'SF Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

THEMES = {
    "dark": {
        "bg_rgb": (13, 17, 23, 255),
        "ink": "#eceae3",             # warm archival off-white fountain-pen ink
        "text": "#aeb6b0",            # calm secondary copy
        "muted": "#838e87",           # delicate handle, motto & labels
        "gold_accent": "#e6c665",     # signature flourish & postmark warm gold ink
        "postmark_alpha": 168,        # refined stamped ink translucency on dark
        "hairline": "#212724",
        "dot_sage": "#85b867",
        "dot_gold": "#e5c158",
        "dot_sky": "#74b4e6",
        "dot_teal": "#62a88e",
        "dot_rust": "#d98a5f",
    },
    "light": {
        "bg_rgb": (255, 255, 255, 255),
        "ink": "#1a211d",             # deep charcoal fountain-pen ink
        "text": "#4c5750",
        "muted": "#66716a",
        "gold_accent": "#b8871c",     # warm ochre signature underline
        "postmark_color": "#386646",  # classic botanical pine-green postmark ink on paper
        "postmark_alpha": 162,
        "hairline": "#e6e8e5",
        "dot_sage": "#4a8452",
        "dot_gold": "#c2921c",
        "dot_sky": "#3a7cb4",
        "dot_teal": "#347862",
        "dot_rust": "#b85d38",
    },
}


def hex_to_rgba(hex_color: str, alpha: int = 255) -> tuple[int, int, int, int]:
    h = hex_color.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), alpha)


def smoothstep(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return t * t * (3.0 - 2.0 * t)


def cubic_bezier(p0, p1, p2, p3, steps=80):
    pts = []
    for i in range(steps + 1):
        t = i / steps
        mt = 1.0 - t
        x = mt**3 * p0[0] + 3 * mt**2 * t * p1[0] + 3 * mt * t**2 * p2[0] + t**3 * p3[0]
        y = mt**3 * p0[1] + 3 * mt**2 * t * p1[1] + 3 * mt * t**2 * p2[1] + t**3 * p3[1]
        pts.append((x, y))
    return pts


def draw_calligraphic_curve(draw, pts, scale: float, base_r: float, color, taper_start=True, taper_end=True) -> None:
    """Render a smooth pressure-sensitive fountain-pen stroke (thicker on downstrokes, crisp tapered ends)."""
    n = len(pts)
    for i in range(n):
        x, y = pts[i]
        # Compute local stroke direction so downstrokes carry richer ink weight like a real nib
        p_prev = pts[max(0, i - 1)]
        p_next = pts[min(n - 1, i + 1)]
        dx = p_next[0] - p_prev[0]
        dy = p_next[1] - p_prev[1]
        seg_len = math.hypot(dx, dy) + 1e-6
        down_factor = max(0.0, dy / seg_len)  # 0 on upstrokes, 1 on pure downstrokes

        u = i / max(1, n - 1)
        taper = 1.0
        if taper_start and u < 0.14:
            taper *= 0.45 + 0.55 * smoothstep(u / 0.14)
        if taper_end and u > 0.82:
            taper *= 0.35 + 0.65 * smoothstep((1.0 - u) / 0.18)

        r = base_r * (0.78 + 0.42 * down_factor) * taper * scale
        cx, cy = x * scale, y * scale
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)


def render_signature_tile(target_w: int, target_h: int, ink_rgba, gold_rgba):
    """Render the calligraphic 'Kite' fountain-pen signature at 4x supersampling -> crisp LANCZOS downscale."""
    from PIL import Image, ImageDraw

    ss = 4
    # Virtual coordinate box matches 165 x 60
    sw, sh = target_w * ss, target_h * ss
    sx = sw / 165.0
    sy = sh / 60.0
    s = min(sx, sy)

    tile = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
    d = ImageDraw.Draw(tile)

    # 1. 'K' vertical calligraphic stem
    stem = cubic_bezier((24, 11), (21, 23), (17, 37), (13, 49), steps=90)
    draw_calligraphic_curve(d, stem, s, 1.35, ink_rgba, taper_start=True, taper_end=True)

    # 2. 'K' upper arm + expressive lower kick
    k_upper = cubic_bezier((45, 13), (36, 21), (26, 27), (19, 31), steps=70)
    k_lower = cubic_bezier((19, 31), (27, 33), (35, 40), (45, 45), steps=70)
    draw_calligraphic_curve(d, k_upper, s, 1.15, ink_rgba, taper_start=True, taper_end=False)
    draw_calligraphic_curve(d, k_lower, s, 1.25, ink_rgba, taper_start=False, taper_end=True)

    # 3. Flowing cursive 'i - t - e' ribbon with trailing flourish
    ribbon = []
    segs = [
        ((48, 38), (52, 33), (56, 28), (58, 25)),
        ((58, 25), (56, 32), (55, 39), (60, 41)),
        ((60, 41), (65, 42), (72, 34), (78, 23)),
        ((78, 23), (81, 17), (84, 12), (85, 10)),
        ((85, 10), (82, 21), (78, 34), (81, 40)),
        ((81, 40), (84, 44), (92, 40), (98, 34)),
        ((98, 34), (103, 29), (108, 26), (109, 29)),
        ((109, 29), (110, 32), (103, 36), (98, 35)),
        ((98, 35), (96, 39), (101, 43), (112, 41)),
        ((112, 41), (123, 39), (135, 34), (150, 31)),
    ]
    for p0, p1, p2, p3 in segs:
        pts = cubic_bezier(p0, p1, p2, p3, steps=45)
        ribbon.extend(pts if not ribbon else pts[1:])
    draw_calligraphic_curve(d, ribbon, s, 1.12, ink_rgba, taper_start=True, taper_end=True)

    # 4. Crisp 't' crossbar + 'i' dot
    t_bar = cubic_bezier((71, 21), (80, 19.8), (89, 19), (98, 19.6), steps=50)
    draw_calligraphic_curve(d, t_bar, s, 0.88, ink_rgba, taper_start=True, taper_end=True)

    dot_r = 1.95 * s
    d.ellipse([60.5 * s - dot_r, 17.8 * s - dot_r, 60.5 * s + dot_r, 17.8 * s + dot_r], fill=ink_rgba)

    # 5. Delicate warm-gold fountain-pen flourish underline
    swoosh = cubic_bezier((16, 53), (52, 48), (96, 47), (138, 49.5), steps=90)
    gold_soft = (gold_rgba[0], gold_rgba[1], gold_rgba[2], 185)
    draw_calligraphic_curve(d, swoosh, s, 0.68, gold_soft, taper_start=True, taper_end=True)

    return tile.resize((target_w, target_h), Image.Resampling.LANCZOS)


def render_postmark_tile(size: int, color_rgba):
    """Render an authentic tilted (-12 deg) double-ring circular ink postmark stamp at 4x supersampling."""
    from PIL import Image, ImageDraw, ImageFont

    ss = 4
    S = size * ss
    tile = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(tile)
    cx, cy = S / 2.0, S / 2.0

    # Outer crisp circular ink ring
    r_out = S * 0.415
    w_out = max(2, int(round(S * 0.022)))
    d.ellipse([cx - r_out, cy - r_out, cx + r_out, cy + r_out], outline=color_rgba, width=w_out)

    # Inner dashed ring (32 fine ink ticks around circumference)
    r_in = S * 0.335
    w_in = max(1, int(round(S * 0.012)))
    n_dashes = 34
    for i in range(n_dashes):
        a0 = (i / n_dashes) * math.tau
        a1 = ((i + 0.52) / n_dashes) * math.tau
        x0, y0 = cx + r_in * math.cos(a0), cy + r_in * math.sin(a0)
        x1, y1 = cx + r_in * math.cos(a1), cy + r_in * math.sin(a1)
        d.line([(x0, y0), (x1, y1)], fill=color_rgba, width=w_in)

    # Two fine horizontal date-band lines across center
    band_half_y = S * 0.108
    chord_half_x = math.sqrt(max(1.0, r_in**2 - band_half_y**2)) * 0.96
    for sign in (-1, 1):
        ly = cy + sign * band_half_y
        d.line([(cx - chord_half_x, ly), (cx + chord_half_x, ly)], fill=color_rgba, width=w_in)

    # Load crisp Menlo Bold / Regular for postmark stamp lettering
    mono_path = "/System/Library/Fonts/Menlo.ttc"
    if Path(mono_path).exists():
        f_top = ImageFont.truetype(mono_path, int(S * 0.102), index=1)
        f_mid = ImageFont.truetype(mono_path, int(S * 0.125), index=1)
        f_bot = ImageFont.truetype(mono_path, int(S * 0.088), index=0)
    else:
        f_top = f_mid = f_bot = ImageFont.load_default()

    def draw_centered(txt: str, y_center: float, font):
        bb = d.textbbox((0, 0), txt, font=font)
        tw, th = bb[2] - bb[0], bb[3] - bb[1]
        d.text((cx - tw / 2.0 - bb[0], y_center - th / 2.0 - bb[1]), txt, font=font, fill=color_rgba)

    draw_centered("K I T E", cy - S * 0.205, f_top)
    draw_centered("2026", cy, f_mid)
    draw_centered("OPEN SRC", cy + S * 0.205, f_bot)

    # Tilt naturally like a hand-pressed ink postmark (-12 deg)
    tile = tile.rotate(12, resample=Image.Resampling.BICUBIC, expand=False)
    return tile.resize((size, size), Image.Resampling.LANCZOS)


def build_feather_alpha_mask(w: int, h: int):
    """Silky 4-edge + deep poetic bottom RGBA feather mask."""
    from PIL import Image

    edge_x = w * 0.095
    x_vals = [
        smoothstep(x / edge_x) if x < edge_x else (smoothstep((w - 1 - x) / edge_x) if x > w - 1 - edge_x else 1.0)
        for x in range(w)
    ]

    top_fade = h * 0.07
    bot_start = h * 0.50
    bot_end = h * 0.985
    y_vals = []
    for y in range(h):
        if y < top_fade:
            fy = smoothstep(y / top_fade)
        elif y > bot_start:
            t = (y - bot_start) / max(1.0, (bot_end - bot_start))
            fy = (1.0 - smoothstep(t)) ** 1.15
        else:
            fy = 1.0
        y_vals.append(fy)

    buf = bytearray(w * h)
    for y in range(h):
        fy = y_vals[y]
        if fy <= 0.0:
            continue
        row_off = y * w
        for x in range(w):
            fx = x_vals[x]
            if fx > 0.0:
                buf[row_off + x] = int(round(255.0 * fx * fy))

    return Image.frombytes("L", (w, h), bytes(buf))


def draw_soft_petal(layer, cx: float, cy: float, rx: float, ry: float, angle_deg: float, alpha: int) -> None:
    from PIL import Image, ImageDraw, ImageFilter

    box = int(max(rx, ry) * 4 + 12)
    tile = Image.new("RGBA", (box, box), (0, 0, 0, 0))
    td = ImageDraw.Draw(tile)
    mid = box / 2
    td.ellipse([mid - rx, mid - ry, mid + rx, mid + ry], fill=(247, 218, 114, alpha))
    td.ellipse(
        [mid - rx * 0.65, mid - ry * 0.65, mid + rx * 0.45, mid + ry * 0.45],
        fill=(255, 248, 214, int(alpha * 0.85)),
    )
    tile = tile.rotate(angle_deg, resample=Image.Resampling.BICUBIC, expand=False)
    tile = tile.filter(ImageFilter.GaussianBlur(radius=0.55))
    layer.alpha_composite(tile, (int(cx - mid), int(cy - mid)))


def draw_soft_mote(layer, cx: float, cy: float, r: float, alpha: int) -> None:
    from PIL import Image, ImageDraw, ImageFilter

    box = int(r * 6 + 12)
    tile = Image.new("RGBA", (box, box), (0, 0, 0, 0))
    td = ImageDraw.Draw(tile)
    mid = box / 2
    td.ellipse([mid - r, mid - r, mid + r, mid + r], fill=(255, 250, 224, alpha))
    tile = tile.filter(ImageFilter.GaussianBlur(radius=1.2))
    layer.alpha_composite(tile, (int(cx - mid), int(cy - mid)))


def generate_p3_postcard_hero_webps() -> None:
    """
    Generate P3 Feathered Signed Postcard Animated WebP hero banners (Dark & Light):
    - 1600 x 744 pre-composited onto GitHub Dark (#0d1117) and Light (#ffffff) for compact ~410 KB Animated WebP.
    - Borderless feathered komorebi artwork + 30-frame painterly drifting golden petals & warm sun motes.
    - Bottom-left: calligraphic fountain-pen 'Kite' signature + '@ciyuan1234'.
    - Bottom-right: literary Songti '赞美伟大的开源精神' + tilted circular ink postmark ('KITE / 2026 / OPEN SRC').
    """
    src_path = ASSETS / "komorebi-hd.jpg"
    if not src_path.exists():
        print("Warning: komorebi-hd.jpg not found, skipping hero generation.")
        return

    from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

    src = Image.open(src_path).convert("RGB")
    crop_h = round(src.height * 0.76)
    src_crop = src.crop((0, 0, src.width, crop_h))

    W = 1600
    art_h = round(W * crop_h / src.width)  # ~684
    H = art_h + 60                         # ~744 (breathing room for signature + circular postmark)

    art_sharp = (
        src_crop.resize((W, art_h), Image.Resampling.LANCZOS)
        .filter(ImageFilter.UnsharpMask(radius=0.75, percent=45, threshold=2))
        .convert("RGBA")
    )
    feather_mask = build_feather_alpha_mask(W, art_h)

    font_mono = (
        ImageFont.truetype("/System/Library/Fonts/Menlo.ttc", 20, index=0)
        if Path("/System/Library/Fonts/Menlo.ttc").exists()
        else ImageFont.load_default()
    )
    font_song = (
        ImageFont.truetype("/System/Library/Fonts/Supplemental/Songti.ttc", 24, index=0)
        if Path("/System/Library/Fonts/Supplemental/Songti.ttc").exists()
        else font_mono
    )

    N_FRAMES = 30
    FRAME_MS = 100

    PETALS = [
        (215, 40, -56, 190, 0.00, 6.2, 3.1, 28, 22),
        (385, 26, -46, 175, 0.44, 5.4, 2.7, -18, 26),
        (165, 250, -40, 165, 0.72, 6.0, 3.0, 40, 18),
        (435, 340, -36, 145, 0.22, 5.0, 2.5, -30, 20),
        (1195, 50, -54, 195, 0.14, 6.4, 3.2, 24, 24),
        (1375, 130, -48, 185, 0.58, 5.8, 2.9, -22, 22),
        (1450, 270, -44, 170, 0.86, 5.2, 2.6, 35, 20),
        (1255, 345, -48, 160, 0.34, 5.5, 2.8, -14, 18),
    ]
    MOTES = [
        (1085, 128, 0.00, 4.2),
        (1145, 96, 0.36, 3.0),
        (1010, 78, 0.68, 2.8),
        (315, 92, 0.25, 3.0),
        (1320, 218, 0.52, 3.2),
    ]

    # Pre-render the 30 feathered artwork frames once
    feathered_frames = []
    for f in range(N_FRAMES):
        u = f / N_FRAMES
        art_frame = art_sharp.copy()
        fx_layer = Image.new("RGBA", (W, art_h), (0, 0, 0, 0))

        for sx, sy, dx, dy, phase, rx, ry, ang0, spin in PETALS:
            p = (u + phase) % 1.0
            fade = math.sin(p * math.pi)
            alpha = int(min(1.0, fade * 1.35) * 215)
            if alpha < 18:
                continue
            sway = math.sin(p * math.tau + phase * 5.0) * 16.0
            px = sx + dx * p + sway
            py = sy + dy * p
            ang = ang0 + math.sin(p * math.tau + phase * 3.0) * spin
            if 10 < px < W - 10 and 10 < py < art_h - 10:
                draw_soft_petal(fx_layer, px, py, rx, ry, ang, alpha)

        for mx, my, phase, mr in MOTES:
            p = (u + phase) % 1.0
            pulse = math.sin(p * math.pi)
            alpha = int(pulse * 165)
            if alpha < 20:
                continue
            draw_soft_mote(fx_layer, mx + math.sin(p * math.tau) * 5.0, my - p * 18.0, mr, alpha)

        art_frame.alpha_composite(fx_layer)
        r_ch, g_ch, b_ch, a_ch = art_frame.split()
        a_out = ImageChops.multiply(a_ch, feather_mask)
        feathered_frames.append(Image.merge("RGBA", (r_ch, g_ch, b_ch, a_out)))

    for mode in ("dark", "light"):
        t = THEMES[mode]
        ink = hex_to_rgba(t["ink"])
        muted = hex_to_rgba(t["muted"])
        gold = hex_to_rgba(t["gold_accent"])
        pm_hex = t.get("postmark_color", t["gold_accent"])
        pm_col = hex_to_rgba(pm_hex, t["postmark_alpha"])

        # Pre-render transparent postcard signature + postmark colophon layer
        colophon = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        cd = ImageDraw.Draw(colophon)

        # Left: calligraphic fountain-pen 'Kite' signature (256 x 93) + quiet '@ciyuan1234'
        sig_w, sig_h = 256, 93
        sig_tile = render_signature_tile(sig_w, sig_h, ink, gold)
        sig_x = 0
        sig_y = H - sig_h - 8
        colophon.alpha_composite(sig_tile, (sig_x, sig_y))

        handle_txt = "@ciyuan1234"
        hb = cd.textbbox((0, 0), handle_txt, font=font_mono)
        hh = hb[3] - hb[1]
        cd.text((sig_x + sig_w + 6, H - 30 - hh - hb[1]), handle_txt, font=font_mono, fill=muted)

        # Right: tilted circular ink postmark (114 x 114) + Songti '赞美伟大的开源精神' cleanly beside it
        pm_size = 114
        pm_tile = render_postmark_tile(pm_size, pm_col)
        pm_x = W - pm_size - 4
        pm_y = H - pm_size - 6
        colophon.alpha_composite(pm_tile, (pm_x, pm_y))

        motto_txt = "赞美伟大的开源精神"
        mb = cd.textbbox((0, 0), motto_txt, font=font_song)
        mw, mh = mb[2] - mb[0], mb[3] - mb[1]
        cd.text((pm_x - 24 - mw, pm_y + pm_size // 2 - mh // 2 - mb[1] + 8), motto_txt, font=font_song, fill=muted)

        out_frames = []
        for art_f in feathered_frames:
            canvas = Image.new("RGBA", (W, H), t["bg_rgb"])
            canvas.alpha_composite(art_f, (0, 0))
            canvas.alpha_composite(colophon)
            out_frames.append(canvas.convert("RGB"))

        out_webp = ASSETS / f"hero-{mode}.webp"
        out_frames[0].save(
            out_webp,
            format="WEBP",
            save_all=True,
            append_images=out_frames[1:],
            duration=FRAME_MS,
            loop=0,
            quality=87,
            method=4,
            minimize_size=True,
        )
        print(f"Generated P3 postcard {out_webp.name}: {out_frames[0].size}, {len(out_frames)} frames, {out_webp.stat().st_size // 1024} KB")


def generate_section_header(mode: str, title: str) -> str:
    t = THEMES[mode]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="40" viewBox="0 0 900 40" fill="none" role="img" aria-label="{escape(title)}">
  <text x="2" y="25" font-family="{FONT_SERIF}" font-size="16" font-weight="500" fill="{t['muted']}">{escape(title)}</text>
  <line x1="0" y1="39.5" x2="900" y2="39.5" stroke="{t['hairline']}" stroke-width="1"/>
</svg>
'''


def generate_repo_row(mode: str, idx: str, name: str, desc: str, lang: str, dot_key: str) -> str:
    t = THEMES[mode]
    dot = t[dot_key]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="60" viewBox="0 0 900 60" fill="none" role="img" aria-label="{escape(name)} — {escape(desc)}">
  <text x="2" y="34" font-family="{FONT_SERIF}" font-size="13" font-style="italic" fill="{t['muted']}">{escape(idx)}</text>
  <text x="48" y="34" font-family="{FONT_SANS}" font-size="15.5" font-weight="600" letter-spacing="-0.2" fill="{t['ink']}">{escape(name)}</text>
  <text x="232" y="34" font-family="{FONT_SANS}" font-size="13.5" font-weight="400" fill="{t['text']}">{escape(desc)}</text>
  <circle cx="836" cy="30" r="3.2" fill="{dot}"/>
  <text x="848" y="34" font-family="{FONT_MONO}" font-size="12" font-weight="400" fill="{t['muted']}">{escape(lang)}</text>
  <line x1="0" y1="59.5" x2="900" y2="59.5" stroke="{t['hairline']}" stroke-width="1"/>
</svg>
'''


REPOS = [
    {
        "slug": "ssh",
        "idx": "01",
        "name": "KiteSSH",
        "desc": "本地优先、安全透明的跨平台 Rust + Tauri SSH 远程工作台",
        "lang": "Rust",
        "dot": "dot_rust",
    },
    {
        "slug": "kb",
        "idx": "02",
        "name": "kite-agent-kb",
        "desc": "面向多 Agent 的本地 Markdown 知识库与 Skill 协同协议",
        "lang": "Shell",
        "dot": "dot_sage",
    },
    {
        "slug": "skills",
        "idx": "03",
        "name": "MCM_skills",
        "desc": "数学建模国赛全流程 AI Skill 包，含数据契约与 PDE 校验",
        "lang": "Python",
        "dot": "dot_gold",
    },
    {
        "slug": "pde",
        "idx": "04",
        "name": "MCM_2026",
        "desc": "2026 国赛 A 题一维径向传热与水分扩散有限体积求解器",
        "lang": "Python",
        "dot": "dot_sky",
    },
    {
        "slug": "clip",
        "idx": "05",
        "name": "KiteClipboard",
        "desc": "macOS 14+ 原生剪贴板历史与光标旁快速粘贴工具",
        "lang": "Swift",
        "dot": "dot_teal",
    },
]


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate ciyuan1234 GitHub profile assets")
    parser.add_argument(
        "--rows-only",
        action="store_true",
        help="Only regenerate SVG section header and repo rows without re-encoding hero WebPs",
    )
    args = parser.parse_args()

    if not args.rows_only:
        generate_p3_postcard_hero_webps()
    for mode in ("dark", "light"):
        (ASSETS / f"section-works-{mode}.svg").write_text(
            generate_section_header(mode, "Selected work"),
            encoding="utf-8",
        )
        for r in REPOS:
            svg = generate_repo_row(mode, r["idx"], r["name"], r["desc"], r["lang"], r["dot"])
            (ASSETS / f"row-{r['slug']}-{mode}.svg").write_text(svg, encoding="utf-8")

    print(f"Generated v6 (P3 Signed Postcard) assets in {ASSETS}")


if __name__ == "__main__":
    main()

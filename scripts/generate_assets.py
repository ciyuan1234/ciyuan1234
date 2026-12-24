#!/usr/bin/env python3
"""
Deterministic generator for ciyuan1234 (kite) GitHub profile — v5 (H1 + B1 Komorebi Edition).
- H1 Hero: Borderless atmospheric feathered Animated WebP (true RGBA alpha melt into any GitHub background),
  30-frame painterly drifting golden blossom petals & komorebi light motes, and refined serif/Songti caption.
- Selected work: Box-free transparent hairline rows blending natively into GitHub Dark and Light modes.
- Paired with B1 subtle Komorebi golden-petal contribution snake via .github/workflows/snake.yml.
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
        "ink": "#eceae3",          # warm archival off-white
        "text": "#aeb6b0",         # calm secondary copy
        "muted": "#7d8780",        # delicate handle, index & language labels
        "hairline": "#212724",     # native GitHub-harmonized row divider
        "dot_sage": "#85b867",
        "dot_gold": "#e5c158",
        "dot_sky": "#74b4e6",
        "dot_teal": "#62a88e",
        "dot_rust": "#d98a5f",
    },
    "light": {
        "ink": "#1a211d",          # deep warm charcoal ink
        "text": "#4c5750",         # calm readable copy
        "muted": "#6e7871",        # delicate handle, index & language labels
        "hairline": "#e6e8e5",     # native GitHub-harmonized row divider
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


def build_feather_alpha_mask(w: int, h: int):
    """
    Create a silky 2D cosine/smoothstep RGBA alpha mask (L mode, 0..255) so the artwork melts
    borderlessly into GitHub's background:
    - Top edge: gentle 7% fade-in
    - Left & Right edges: gentle 9% fade-in/out
    - Bottom edge: deep atmospheric 48% -> 98% fade to 0 alpha for floating typography below
    """
    from PIL import Image

    x_vals = []
    edge_x = w * 0.095
    for x in range(w):
        if x < edge_x:
            fx = smoothstep(x / edge_x)
        elif x > w - 1 - edge_x:
            fx = smoothstep((w - 1 - x) / edge_x)
        else:
            fx = 1.0
        x_vals.append(fx)

    y_vals = []
    top_fade = h * 0.07
    bot_start = h * 0.50
    bot_end = h * 0.985
    for y in range(h):
        if y < top_fade:
            fy = smoothstep(y / top_fade)
        elif y > bot_start:
            # Slightly softer gamma curve for cinema-grade atmospheric dissolve
            t = (y - bot_start) / max(1.0, (bot_end - bot_start))
            fy = (1.0 - smoothstep(t)) ** 1.15
        else:
            fy = 1.0
        y_vals.append(fy)

    buf = bytearray(w * h)
    for y in range(h):
        fy = y_vals[y]
        row_off = y * w
        if fy <= 0.0:
            continue
        for x in range(w):
            buf[row_off + x] = int(round(255.0 * fx_val * fy)) if (fx_val := x_vals[x]) > 0.0 else 0

    return Image.frombytes("L", (w, h), bytes(buf))


def draw_soft_petal(layer, cx: float, cy: float, rx: float, ry: float, angle_deg: float, alpha: int) -> None:
    """Paint an organic, soft-edged sunlit golden blossom petal matching the artwork's brushwork."""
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
    """Paint a delicate sunlit komorebi dust mote / warm bokeh speck."""
    from PIL import Image, ImageDraw, ImageFilter

    box = int(r * 6 + 12)
    tile = Image.new("RGBA", (box, box), (0, 0, 0, 0))
    td = ImageDraw.Draw(tile)
    mid = box / 2
    td.ellipse([mid - r, mid - r, mid + r, mid + r], fill=(255, 250, 224, alpha))
    tile = tile.filter(ImageFilter.GaussianBlur(radius=1.2))
    layer.alpha_composite(tile, (int(cx - mid), int(cy - mid)))


def generate_h1_feathered_hero_webps() -> None:
    """
    Generate H1 Borderless Feathered Animated WebP hero banners (Dark & Light):
    - 1600 x 736 transparent RGBA canvas (blends seamlessly into GitHub Dark, Dark Dimmed & Light).
    - Restored HD komorebi illustration feathered softly on all 4 edges, dissolving poetically at the bottom.
    - 30-frame silky painterly drifting golden petals & warm sunlit dust motes (3.0s seamless loop).
    - Floating New York serif 'kite' + '@ciyuan1234' on bottom-left, Chinese Songti '赞美伟大的开源精神' on bottom-right.
    """
    src_path = ASSETS / "komorebi-hd.jpg"
    if not src_path.exists():
        print("Warning: komorebi-hd.jpg not found, skipping hero generation.")
        return

    from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

    src = Image.open(src_path).convert("RGB")
    # Crop 0%..76% height so eyes, glowing hair, collar, blossoms & sky sit in the crisp upper 60% before bottom fade
    crop_h = round(src.height * 0.76)
    src_crop = src.crop((0, 0, src.width, crop_h))

    W = 1600
    art_h = round(W * crop_h / src.width)  # ~684
    H = art_h + 44                         # ~728 total height; text sits cleanly in the bottom dissolved veil

    art_sharp = (
        src_crop.resize((W, art_h), Image.Resampling.LANCZOS)
        .filter(ImageFilter.UnsharpMask(radius=0.75, percent=45, threshold=2))
        .convert("RGBA")
    )

    feather_mask = build_feather_alpha_mask(W, art_h)

    font_serif = (
        ImageFont.truetype("/System/Library/Fonts/NewYork.ttf", 54)
        if Path("/System/Library/Fonts/NewYork.ttf").exists()
        else ImageFont.load_default()
    )
    font_mono = (
        ImageFont.truetype("/System/Library/Fonts/Menlo.ttc", 20, index=0)
        if Path("/System/Library/Fonts/Menlo.ttc").exists()
        else ImageFont.load_default()
    )
    font_song = (
        ImageFont.truetype("/System/Library/Fonts/Supplemental/Songti.ttc", 24, index=0)
        if Path("/System/Library/Fonts/Supplemental/Songti.ttc").exists()
        else font_serif
    )

    N_FRAMES = 30
    FRAME_MS = 100

    # Painterly golden petals — carefully placed in left/right canopy & sky, never obscuring face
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

    # Pre-render the 30 feathered artwork frames ONCE (identical for dark & light because alpha is true transparency!)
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
        # Apply smooth 4-edge + deep bottom feather mask cleanly
        r_ch, g_ch, b_ch, a_ch = art_frame.split()
        a_out = ImageChops.multiply(a_ch, feather_mask)
        art_frame = Image.merge("RGBA", (r_ch, g_ch, b_ch, a_out))
        feathered_frames.append(art_frame)

    for mode, bg_rgb in (("dark", (13, 17, 23, 255)), ("light", (255, 255, 255, 255))):
        t = THEMES[mode]
        ink = hex_to_rgba(t["ink"])
        muted = hex_to_rgba(t["muted"])

        # Pre-render transparent typography overlay layer sitting cleanly in the dissolved bottom zone
        typo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        td = ImageDraw.Draw(typo)

        baseline_y = H - 22  # crisp bottom baseline inside dissolved mist

        name_txt = "kite"
        nb = td.textbbox((0, 0), name_txt, font=font_serif)
        nw, nh = nb[2] - nb[0], nb[3] - nb[1]
        td.text((6, baseline_y - nh - nb[1]), name_txt, font=font_serif, fill=ink)

        handle_txt = "@ciyuan1234"
        hb = td.textbbox((0, 0), handle_txt, font=font_mono)
        hh = hb[3] - hb[1]
        td.text((6 + nw + 26, baseline_y - hh - hb[1] - 3), handle_txt, font=font_mono, fill=muted)

        motto_txt = "赞美伟大的开源精神"
        mb = td.textbbox((0, 0), motto_txt, font=font_song)
        mw, mh = mb[2] - mb[0], mb[3] - mb[1]
        td.text((W - 6 - mw, baseline_y - mh - mb[1] - 2), motto_txt, font=font_song, fill=muted)

        # Pre-composite onto exact GitHub Dark (#0d1117) / Light (#ffffff) opaque RGB for ~7x smaller Animated WebP!
        out_frames = []
        for art_f in feathered_frames:
            canvas = Image.new("RGBA", (W, H), bg_rgb)
            canvas.alpha_composite(art_f, (0, 0))
            canvas.alpha_composite(typo)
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
        print(f"Generated H1 feathered {out_webp.name}: {out_frames[0].size}, {len(out_frames)} frames, {out_webp.stat().st_size // 1024} KB")


def generate_section_header(mode: str, title: str) -> str:
    t = THEMES[mode]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="40" viewBox="0 0 900 40" fill="none" role="img" aria-label="{escape(title)}">
  <text x="2" y="25" font-family="{FONT_SERIF}" font-size="16" font-weight="500" fill="{t['muted']}">{escape(title)}</text>
  <line x1="0" y1="39.5" x2="900" y2="39.5" stroke="{t['hairline']}" stroke-width="1"/>
</svg>
'''


def generate_repo_row(mode: str, idx: str, name: str, desc: str, lang: str, dot_key: str) -> str:
    """Box-free, transparent hairline row blending natively into GitHub Dark and Light modes."""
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
        generate_h1_feathered_hero_webps()
    for mode in ("dark", "light"):
        (ASSETS / f"section-works-{mode}.svg").write_text(
            generate_section_header(mode, "Selected work"),
            encoding="utf-8",
        )
        for r in REPOS:
            svg = generate_repo_row(mode, r["idx"], r["name"], r["desc"], r["lang"], r["dot"])
            (ASSETS / f"row-{r['slug']}-{mode}.svg").write_text(svg, encoding="utf-8")

    print(f"Generated v5 (H1 + B1) assets in {ASSETS}")


if __name__ == "__main__":
    main()

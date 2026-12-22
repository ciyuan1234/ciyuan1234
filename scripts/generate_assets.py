#!/usr/bin/env python3
"""
Deterministic generator for ciyuan1234 (kite) GitHub profile — v4 Atelier Komorebi Edition.
Inspired by Hallmark's Atelier (matted fine-art gallery print) and Ink (box-free hairline index):
- Zero fake OS windows, zero nested boxes, zero card shadows, zero glowing widgets.
- Matted archival print frame around the restored HD komorebi artwork with silky painterly drifting blossom petals.
- Box-free, transparent hairline repository rows that blend natively into GitHub Dark and Light modes.
"""

from pathlib import Path
from html import escape
import math

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)

FONT_SERIF = "'New York', 'Iowan Old Style', Georgia, 'Songti SC', serif"
FONT_SANS = "-apple-system, BlinkMacSystemFont, 'PingFang SC', 'Hiragino Sans GB', 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_MONO = "'SF Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

THEMES = {
    "dark": {
        "mat_bg": "#131815",       # quiet matte charcoal-pine lifted gently from GitHub #0d1117
        "mat_border": "#252e29",   # whisper-thin gallery frame hairline
        "inner_line": "#2d3731",
        "ink": "#eceae3",          # warm archival off-white
        "text": "#aeb6b0",         # calm secondary copy
        "muted": "#727c75",        # delicate index & language labels
        "hairline": "#212724",     # native GitHub-harmonized row divider
        "dot_sage": "#85b867",
        "dot_gold": "#e5c158",
        "dot_sky": "#74b4e6",
        "dot_teal": "#62a88e",
    },
    "light": {
        "mat_bg": "#f7f5ef",       # warm cotton archival mat (Atelier paper)
        "mat_border": "#e2dfd6",   # whisper-thin paper edge
        "inner_line": "#dcd8cd",
        "ink": "#1a211d",          # deep warm charcoal ink
        "text": "#4c5750",         # calm readable copy
        "muted": "#7c867f",        # delicate index & language labels
        "hairline": "#e6e8e5",     # native GitHub-harmonized row divider
        "dot_sage": "#4a8452",
        "dot_gold": "#c2921c",
        "dot_sky": "#3a7cb4",
        "dot_teal": "#347862",
    },
}


def hex_to_rgba(hex_color: str, alpha: int = 255) -> tuple[int, int, int, int]:
    h = hex_color.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), alpha)


def draw_soft_petal(layer, cx: float, cy: float, rx: float, ry: float, angle_deg: float, alpha: int) -> None:
    """Paint an organic, soft-edged sunlit golden blossom petal matching the illustration's brushwork."""
    from PIL import Image, ImageDraw, ImageFilter

    box = int(max(rx, ry) * 4 + 12)
    tile = Image.new("RGBA", (box, box), (0, 0, 0, 0))
    td = ImageDraw.Draw(tile)
    mid = box / 2
    # Warm sunlit yellow blossom petal with subtle luminous rim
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


def generate_atelier_hero_webps() -> None:
    """
    Generate museum-grade Matted Fine-Art Print Animated WebP banners (Dark & Light):
    - Generous archival mat (24px top/sides, 70px bottom caption plate), whisper-thin 1px edge, zero fake chrome.
    - Full unobstructed 1552x718 cinematic crop of the restored HD komorebi illustration.
    - 30-frame silky-smooth loop (3.0s) of painterly drifting golden blossom petals & warm backlit sun motes.
    """
    src_path = ASSETS / "komorebi-hd.jpg"
    if not src_path.exists():
        print("Warning: komorebi-hd.jpg not found, skipping hero generation.")
        return

    from PIL import Image, ImageDraw, ImageFilter, ImageFont

    src = Image.open(src_path).convert("RGB")
    # Clean cinematic 2.16:1 crop preserving canopy, blossoms, sky, face, hair & sailor bow
    crop_h = round(src.height * 0.745)
    src_crop = src.crop((0, 0, src.width, crop_h))

    W = 1600
    mat_side = 24
    mat_top = 24
    mat_bottom = 72
    art_w = W - mat_side * 2               # 1552
    art_h = round(art_w * crop_h / src.width)  # ~650
    H = mat_top + art_h + mat_bottom       # ~746

    art_sharp = (
        src_crop.resize((art_w, art_h), Image.Resampling.LANCZOS)
        .filter(ImageFilter.UnsharpMask(radius=0.75, percent=45, threshold=2))
        .convert("RGBA")
    )

    # Load museum-grade system serif & CJK Songti fonts
    font_serif = ImageFont.truetype("/System/Library/Fonts/NewYork.ttf", 28) if Path("/System/Library/Fonts/NewYork.ttf").exists() else ImageFont.load_default()
    font_mono = ImageFont.truetype("/System/Library/Fonts/Menlo.ttc", 17, index=0) if Path("/System/Library/Fonts/Menlo.ttc").exists() else ImageFont.load_default()
    font_song = (
        ImageFont.truetype("/System/Library/Fonts/Supplemental/Songti.ttc", 20, index=0)
        if Path("/System/Library/Fonts/Supplemental/Songti.ttc").exists()
        else font_serif
    )

    N_FRAMES = 30
    FRAME_MS = 100  # 10 fps silky painterly drift, 3.0s seamless loop

    # Painterly golden petals — positioned gracefully in the left/right sunlit foliage & sky, never over her face
    # (start_x, start_y, dx, dy, phase, rx, ry, base_angle, spin_amp)
    PETALS = [
        (185, 34, -56, 185, 0.00, 6.2, 3.1, 28, 22),
        (355, 22, -46, 170, 0.44, 5.4, 2.7, -18, 26),
        (115, 265, -42, 165, 0.72, 6.0, 3.0, 40, 18),
        (415, 385, -38, 145, 0.22, 5.0, 2.5, -30, 20),
        (1165, 48, -54, 195, 0.14, 6.4, 3.2, 24, 24),
        (1355, 130, -48, 180, 0.58, 5.8, 2.9, -22, 22),
        (1455, 305, -44, 170, 0.86, 5.2, 2.6, 35, 20),
        (1240, 375, -48, 160, 0.34, 5.5, 2.8, -14, 18),
    ]

    # Delicate backlit sunlit dust motes near upper bright sun flare & leaves
    MOTES = [
        (1058, 124, 0.00, 4.2),
        (1118, 92, 0.36, 3.0),
        (985, 76, 0.68, 2.8),
        (285, 88, 0.25, 3.0),
        (1295, 215, 0.52, 3.2),
    ]

    for mode in ("dark", "light"):
        t = THEMES[mode]
        mat_bg = hex_to_rgba(t["mat_bg"])
        mat_border = hex_to_rgba(t["mat_border"])
        inner_line = hex_to_rgba(t["inner_line"])
        ink = hex_to_rgba(t["ink"])
        muted = hex_to_rgba(t["muted"])

        # Pre-render archival gallery mat
        base = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        bd = ImageDraw.Draw(base)

        # Clean crisp rounded archival card (radius 10px at 2x = 5px visual radius, refined & timeless)
        bd.rounded_rectangle([0, 0, W - 1, H - 1], radius=12, fill=mat_bg, outline=mat_border, width=2)

        # Artwork recessed with whisper-thin 1px hairline around image edge
        bd.rectangle([mat_side - 1, mat_top - 1, mat_side + art_w, mat_top + art_h], outline=inner_line, width=1)
        base.paste(art_sharp, (mat_side, mat_top))

        # Quiet gallery plate caption in the deep bottom mat margin
        cap_cy = mat_top + art_h + mat_bottom // 2

        name_txt = "kite"
        nb = bd.textbbox((0, 0), name_txt, font=font_serif)
        nw, nh = nb[2] - nb[0], nb[3] - nb[1]
        bd.text((mat_side + 2, cap_cy - nh // 2 - 4), name_txt, font=font_serif, fill=ink)

        handle_txt = "@ciyuan1234"
        hb = bd.textbbox((0, 0), handle_txt, font=font_mono)
        hh = hb[3] - hb[1]
        bd.text((mat_side + 2 + nw + 18, cap_cy - hh // 2 - 1), handle_txt, font=font_mono, fill=muted)

        motto_txt = "赞美伟大的开源精神"
        mb = bd.textbbox((0, 0), motto_txt, font=font_song)
        mw, mh = mb[2] - mb[0], mb[3] - mb[1]
        bd.text((W - mat_side - 2 - mw, cap_cy - mh // 2 - 2), motto_txt, font=font_song, fill=muted)

        # Render 30 smooth frames with painterly petals clipped strictly inside artwork frame
        frames = []
        for f in range(N_FRAMES):
            u = f / N_FRAMES
            art_fx = Image.new("RGBA", (art_w, art_h), (0, 0, 0, 0))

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
                if 10 < px < art_w - 10 and 10 < py < art_h - 10:
                    draw_soft_petal(art_fx, px, py, rx, ry, ang, alpha)

            for mx, my, phase, mr in MOTES:
                p = (u + phase) % 1.0
                pulse = math.sin(p * math.pi)
                alpha = int(pulse * 165)
                if alpha < 20:
                    continue
                drift_y = my - p * 18.0
                drift_x = mx + math.sin(p * math.tau) * 5.0
                draw_soft_mote(art_fx, drift_x, drift_y, mr, alpha)

            frame = base.copy()
            frame.alpha_composite(art_fx, (mat_side, mat_top))
            frames.append(frame)

        out_webp = ASSETS / f"hero-{mode}.webp"
        frames[0].save(
            out_webp,
            format="WEBP",
            save_all=True,
            append_images=frames[1:],
            duration=FRAME_MS,
            loop=0,
            quality=88,
            method=4,
            minimize_size=True,
        )
        print(f"Generated Atelier {out_webp.name}: {frames[0].size}, {len(frames)} frames, {out_webp.stat().st_size // 1024} KB")


def generate_section_header(mode: str, title: str) -> str:
    t = THEMES[mode]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="40" viewBox="0 0 900 40" fill="none" role="img" aria-label="{escape(title)}">
  <text x="2" y="25" font-family="{FONT_SERIF}" font-size="16" font-weight="500" fill="{t['muted']}">{escape(title)}</text>
  <line x1="0" y1="39.5" x2="900" y2="39.5" stroke="{t['hairline']}" stroke-width="1"/>
</svg>
'''


def generate_repo_row(mode: str, idx: str, name: str, desc: str, lang: str, dot_key: str) -> str:
    """Box-free, transparent hairline row inspired by Hallmark's Ink & Atelier — zero card-inside-card."""
    t = THEMES[mode]
    dot = t[dot_key]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="60" viewBox="0 0 900 60" fill="none" role="img" aria-label="{escape(name)} — {escape(desc)}">
  <!-- Delicate Italic Serif Index -->
  <text x="2" y="34" font-family="{FONT_SERIF}" font-size="13" font-style="italic" fill="{t['muted']}">{escape(idx)}</text>

  <!-- Crisp Repository Name -->
  <text x="48" y="34" font-family="{FONT_SANS}" font-size="15.5" font-weight="600" letter-spacing="-0.2" fill="{t['ink']}">{escape(name)}</text>

  <!-- Quiet, Authentic Description -->
  <text x="232" y="34" font-family="{FONT_SANS}" font-size="13.5" font-weight="400" fill="{t['text']}">{escape(desc)}</text>

  <!-- Vertically Aligned Minimal Language Axis (No Box, No Pill) -->
  <circle cx="836" cy="30" r="3.2" fill="{dot}"/>
  <text x="848" y="34" font-family="{FONT_MONO}" font-size="12" font-weight="400" fill="{t['muted']}">{escape(lang)}</text>

  <!-- Single Whisper-Thin Hairline Divider -->
  <line x1="0" y1="59.5" x2="900" y2="59.5" stroke="{t['hairline']}" stroke-width="1"/>
</svg>
'''


REPOS = [
    {
        "slug": "kb",
        "idx": "01",
        "name": "kite-agent-kb",
        "desc": "面向多 Agent 的本地 Markdown 知识库与 Skill 协同协议",
        "lang": "Shell",
        "dot": "dot_sage",
    },
    {
        "slug": "skills",
        "idx": "02",
        "name": "MCM_skills",
        "desc": "数学建模国赛全流程 AI Skill 包，含数据契约与 PDE 校验",
        "lang": "Python",
        "dot": "dot_gold",
    },
    {
        "slug": "pde",
        "idx": "03",
        "name": "MCM_2026",
        "desc": "2026 国赛 A 题一维径向传热与水分扩散有限体积求解器",
        "lang": "Python",
        "dot": "dot_sky",
    },
    {
        "slug": "clip",
        "idx": "04",
        "name": "KiteClipboard",
        "desc": "macOS 14+ 原生剪贴板历史与光标旁快速粘贴工具",
        "lang": "Swift",
        "dot": "dot_teal",
    },
]


def main() -> None:
    # Remove stale v3 card/activity SVGs cleanly
    for old_pattern in ("card-*.svg", "section-activity-*.svg", "footer-*.svg"):
        for p in ASSETS.glob(old_pattern):
            p.unlink()

    generate_atelier_hero_webps()
    for mode in ("dark", "light"):
        (ASSETS / f"section-works-{mode}.svg").write_text(
            generate_section_header(mode, "Selected work"),
            encoding="utf-8",
        )
        for r in REPOS:
            svg = generate_repo_row(mode, r["idx"], r["name"], r["desc"], r["lang"], r["dot"])
            (ASSETS / f"row-{r['slug']}-{mode}.svg").write_text(svg, encoding="utf-8")

    print(f"Generated v4 Atelier Komorebi assets in {ASSETS}")


if __name__ == "__main__":
    main()

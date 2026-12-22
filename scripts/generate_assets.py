#!/usr/bin/env python3
"""
Deterministic generator for ciyuan1234 (KITE) GitHub profile — Style C v3 (Hallmark Anti-Slop Refined).
Applies Hallmark v2 design discipline while preserving the user's restored komorebi artwork & 1-bit pixel craft:
- Strict 2-ink accent discipline (Leaf Sage lead + Blossom Gold answer) extracted from the illustration.
- Zero eyebrows, zero tracked-caps labels, zero middle-dot/slash template punctuation, zero copy echoes.
- Proper font pairing: bold tight-tracked sans for headings & body prose, mono reserved for code/handles.
- Refined non-glaring hard offset shadows (sage-tinted charcoal on dark, crisp ink on light).
- prefers-reduced-motion fallback on every SVG.
"""

from pathlib import Path
from html import escape
import math

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)

FONT_SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_MONO = "'SF Mono', 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

# Two-ink komorebi palette (Leaf Sage lead + Blossom Gold answer; zero pure #000/#fff)
THEMES = {
    "dark": {
        "bg": "#121714",
        "surface": "#181f1b",
        "ink": "#f0ede4",
        "text": "#cbc8be",
        "muted": "#8e9990",
        "rule": "#2d3931",
        "shadow": "#384d3e",   # refined sage-tinted hard offset shadow (never glaring white)
        "border": "#c9d4c8",   # crisp muted cream-sage border
        "lead": "#85b867",     # Ink 1: sunlit tree leaf sage
        "answer": "#e8c55a",   # Ink 2: golden blossom highlight
    },
    "light": {
        "bg": "#f4f2ea",
        "surface": "#faf8f2",
        "ink": "#19211c",
        "text": "#3f4a42",
        "muted": "#626e65",
        "rule": "#d2d5cb",
        "shadow": "#19211c",   # classic zine ink offset shadow
        "border": "#19211c",
        "lead": "#357342",     # Ink 1: deep sunlit leaf green
        "answer": "#b58312",   # Ink 2: warm blossom ochre
    },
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


def draw_pixel_kite_pil(draw, kx: int, ky: int, s: int, ink, answer, lead) -> None:
    for dx, dy, col in [
        (2, 0, ink),
        (1, 1, answer), (2, 1, lead), (3, 1, lead),
        (0, 2, answer), (1, 2, ink), (2, 2, ink), (3, 2, answer),
        (1, 3, lead), (2, 3, answer),
        (2, 4, ink), (3, 5, answer),
    ]:
        draw.rectangle([kx + dx * s, ky + dy * s, kx + dx * s + s - 1, ky + dy * s + s - 1], fill=col)


def generate_animated_hero_webps() -> None:
    """
    Generate cinematic 2:1 Animated WebP hero banners (Dark & Light):
    - Restored HD komorebi artwork framed in a clean 1-bit pixel window (waived 47a by user's Style C preference).
    - Zero middle-dots, zero '//' punctuation, zero tracked-caps noise; carries handle + motto cleanly once.
    - 24-frame seamless loop (3.0s) with gentle drifting golden pixel petals & komorebi sunlight glints.
    """
    src_path = ASSETS / "komorebi-hd.jpg"
    if not src_path.exists():
        print("Warning: komorebi-hd.jpg not found, skipping hero generation.")
        return

    from PIL import Image, ImageDraw, ImageFilter, ImageFont

    src = Image.open(src_path).convert("RGB")
    crop_h = round(src.height * 0.755)
    src_crop = src.crop((0, 0, src.width, crop_h))

    W = 1600
    pad = 10
    shadow = 12
    border = 4
    win_x0, win_y0 = pad, pad
    win_w = W - pad * 2 - shadow  # 1568
    inner_w = win_w - border * 2  # 1560

    title_h = 52
    art_w = inner_w               # 1560
    art_h = round(art_w * crop_h / src.width)  # ~662
    status_h = 52

    win_h = border + title_h + border + art_h + border + status_h + border
    H = pad + win_h + shadow + pad

    art_resized = src_crop.resize((art_w, art_h), Image.Resampling.LANCZOS)
    art_sharp = art_resized.filter(ImageFilter.UnsharpMask(radius=0.8, percent=48, threshold=2)).convert("RGBA")

    # Crisp sans for human copy + mono strictly for filename/handle (Hallmark Gate 64)
    font_mono_bold = font_mono_reg = font_sans_bold = font_sans_reg = None
    for fpath in ("/System/Library/Fonts/Menlo.ttc", "/System/Library/Fonts/SFNSMono.ttf"):
        if Path(fpath).exists():
            try:
                font_mono_bold = ImageFont.truetype(fpath, 20, index=1 if fpath.endswith(".ttc") else 0)
                font_mono_reg = ImageFont.truetype(fpath, 18, index=0)
                break
            except Exception:
                pass
    for fpath in ("/System/Library/Fonts/HelveticaNeue.ttc", "/System/Library/Fonts/Helvetica.ttc"):
        if Path(fpath).exists():
            try:
                font_sans_bold = ImageFont.truetype(fpath, 23, index=1)
                font_sans_reg = ImageFont.truetype(fpath, 19, index=0)
                break
            except Exception:
                pass

    font_mono_bold = font_mono_bold or ImageFont.load_default()
    font_mono_reg = font_mono_reg or ImageFont.load_default()
    font_sans_bold = font_sans_bold or font_mono_bold
    font_sans_reg = font_sans_reg or font_mono_reg

    N_FRAMES = 24
    FRAME_MS = 125  # 8 fps retro cadence, 3.0s seamless loop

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
    GLINTS = [
        (1062, 128, 0.00, 4),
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
        rule = hex_to_rgba(t["rule"])
        muted = hex_to_rgba(t["muted"])
        border_c = hex_to_rgba(t["border"])
        shadow_c = hex_to_rgba(t["shadow"])
        lead = hex_to_rgba(t["lead"])
        answer = hex_to_rgba(t["answer"])

        base = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        bd = ImageDraw.Draw(base)

        # Hard 1-bit pixel drop shadow (refined sage-tinted on dark, crisp ink on light)
        bd.rectangle(
            [win_x0 + shadow, win_y0 + shadow, win_x0 + win_w + shadow - 1, win_y0 + win_h + shadow - 1],
            fill=shadow_c,
        )
        # Window border + surface
        bd.rectangle([win_x0, win_y0, win_x0 + win_w - 1, win_y0 + win_h - 1], fill=border_c)
        bd.rectangle([ix0, iy0, ix1, win_y0 + win_h - border - 1], fill=surface)

        # Top titlebar pinstripes + honest lowercase filename kite.rom (Gate 67: no tracked caps)
        label = "kite.rom"
        bbox = bd.textbbox((0, 0), label, font=font_mono_bold)
        tw = bbox[2] - bbox[0]
        th = bbox[3] - bbox[1]
        cx = win_x0 + win_w // 2
        gap_half = tw // 2 + 30

        for py in (iy0 + 12, iy0 + 20, iy0 + 28, iy0 + 36):
            bd.rectangle([ix0 + 56, py, cx - gap_half, py + 3], fill=rule)
            bd.rectangle([cx + gap_half, py, ix1 - 56, py + 3], fill=rule)

        bd.text((cx - tw // 2, iy0 + (title_h - th) // 2 - 2), label, font=font_mono_bold, fill=ink)

        # Right classic square close box with answer gold pixel
        bx0 = ix1 - 38
        by0 = iy0 + 12
        bd.rectangle([bx0, by0, bx0 + 27, by0 + 27], fill=border_c)
        bd.rectangle([bx0 + 4, by0 + 4, bx0 + 23, by0 + 23], fill=bg)
        bd.rectangle([bx0 + 9, by0 + 9, bx0 + 18, by0 + 18], fill=answer)

        # Horizontal rules & artwork
        bd.rectangle([win_x0, div1_y, win_x0 + win_w - 1, div1_y + border - 1], fill=border_c)
        base.paste(art_sharp, (ix0, art_y0))
        bd.rectangle([win_x0, div2_y, win_x0 + win_w - 1, div2_y + border - 1], fill=border_c)

        # Bottom status bar: clean identity + motto stated ONCE (no '//', no middle-dots, no decorative dot)
        bd.rectangle([ix0, st_y0, ix1, st_y0 + status_h - 1], fill=surface)

        name_txt = "kite"
        nt_box = bd.textbbox((0, 0), name_txt, font=font_sans_bold)
        nt_w = nt_box[2] - nt_box[0]
        nt_h = nt_box[3] - nt_box[1]
        bd.text((ix0 + 26, st_y0 + (status_h - nt_h) // 2 - 2), name_txt, font=font_sans_bold, fill=ink)

        handle_txt = "@ciyuan1234"
        ht_box = bd.textbbox((0, 0), handle_txt, font=font_mono_reg)
        ht_h = ht_box[3] - ht_box[1]
        bd.text((ix0 + 26 + nt_w + 18, st_y0 + (status_h - ht_h) // 2 - 1), handle_txt, font=font_mono_reg, fill=muted)

        motto_txt = "Praise the great spirit of open source."
        mt_box = bd.textbbox((0, 0), motto_txt, font=font_sans_reg)
        mt_w = mt_box[2] - mt_box[0]
        mt_h = mt_box[3] - mt_box[1]
        bd.text((ix1 - 26 - mt_w, st_y0 + (status_h - mt_h) // 2 - 2), motto_txt, font=font_sans_reg, fill=muted)

        frames = []
        for f in range(N_FRAMES):
            u = f / N_FRAMES
            frame = base.copy()
            overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            od = ImageDraw.Draw(overlay)

            # Titlebar mini pixel kite gently bobbing
            bob = -2 if (f % 12) < 6 else 2
            draw_pixel_kite_pil(od, ix0 + 18, iy0 + 13 + bob, 4, ink, answer, lead)

            # Drifting golden pixel petals
            for sx, sy, dx_tot, dy_tot, phase, ps, var in PETALS:
                p = (u + phase) % 1.0
                alpha_f = math.sin(p * math.pi)
                alpha = int(min(1.0, alpha_f * 1.45) * 230)
                if alpha < 25:
                    continue
                sway = math.sin(p * math.tau + phase * 6.0) * 14
                px = int(ix0 + sx + dx_tot * p + sway)
                py = int(art_y0 + sy + dy_tot * p)
                if not (ix0 + 8 <= px <= ix1 - 16 and art_y0 + 8 <= py <= div2_y - 16):
                    continue
                petal_core = (246, 214, 102, alpha)
                petal_hi = (255, 248, 206, alpha)
                petal_sh = (212, 168, 56, int(alpha * 0.85))
                px -= px % 2
                py -= py % 2
                if (f // 3 + var) % 2 == 0:
                    od.rectangle([px, py, px + ps - 1, py + ps - 1], fill=petal_hi)
                    od.rectangle([px + ps, py + ps // 2, px + ps * 2 - 1, py + ps + ps // 2 - 1], fill=petal_core)
                    od.rectangle([px + ps // 2, py + ps, px + ps + ps // 2 - 1, py + ps * 2 - 1], fill=petal_sh)
                else:
                    od.rectangle([px + ps, py, px + ps * 2 - 1, py + ps - 1], fill=petal_hi)
                    od.rectangle([px, py + ps // 2, px + ps - 1, py + ps + ps // 2 - 1], fill=petal_core)
                    od.rectangle([px + ps // 2, py + ps, px + ps + ps // 2 - 1, py + ps * 2 - 1], fill=petal_sh)

            # Subtle komorebi sunlight pixel sparkles (+)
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


def generate_divider(mode: str, label: str, accent_key: str) -> str:
    """Sentence-case, untracked section header with crisp 1-bit pixel rule (Hallmark Gates 66 & 67)."""
    t = THEMES[mode]
    accent = t[accent_key]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="40" viewBox="0 0 900 40" fill="none" shape-rendering="crispEdges" role="img" aria-label="{escape(label)}">
  <rect x="4" y="10" width="6" height="16" fill="{accent}"/>
  <text x="18" y="24" font-family="{FONT_SANS}" font-size="17" font-weight="700" letter-spacing="-0.3" fill="{t['ink']}">{escape(label)}</text>
  <line x1="4" y1="36" x2="896" y2="36" stroke="{t['rule']}" stroke-width="2" stroke-dasharray="6 6"/>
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
                rects.append(
                    f'<rect class="px-blink" x="{ox + c * px_size}" y="{oy + r * px_size}" width="{px_size}" height="{px_size}" fill="{hi_color}"/>'
                )
    return "".join(rects)


def generate_card(
    mode: str,
    title: str,
    desc: str,
    lang: str,
    tags: list[str],
    accent_key: str,
    icon_kind: str,
) -> str:
    """
    Hallmark-refined 1-bit cartridge card:
    - Zero eyebrows (no 'SLOT 01'), zero glued arrows (no '▸' or '↵'), zero middle-dots.
    - Bold tight-tracked sans-serif title + crisp readable sans description; mono strictly for code tags.
    - Strict 2-ink accent discipline (Leaf Sage lead + Blossom Gold answer).
    - Respects prefers-reduced-motion: reduce (Gate 27).
    """
    t = THEMES[mode]
    accent = t[accent_key]
    other = t["answer"] if accent_key == "lead" else t["lead"]

    lang_w = int(len(lang) * 7.6 + 20)
    lang_x = 414 - lang_w

    # Bottom crisp square code tags (sentence/exact tech names, untracked)
    tag_svg = []
    tx = 20
    for tag in tags:
        tw = int(len(tag) * 7.0 + 18)
        tag_svg.append(
            f'<rect x="{tx}" y="108" width="{tw}" height="22" fill="{t["bg"]}" stroke="{t["rule"]}" stroke-width="1.5"/>'
            f'<text x="{tx + tw / 2:.1f}" y="122.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.5" font-weight="500" fill="{t["muted"]}">{escape(tag)}</text>'
        )
        tx += tw + 8

    icon_pixels = build_card_icon(icon_kind, 27, 29, 3, accent, other)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="440" height="154" viewBox="0 0 440 154" fill="none" shape-rendering="crispEdges" role="img" aria-label="{escape(title)} — {escape(desc)}">
  <style><![CDATA[
    .px-blink {{ animation: pxStep 2.2s steps(1, end) infinite; }}
    @keyframes pxStep {{ 0%, 62% {{ opacity: 1; }} 63%, 100% {{ opacity: 0.35; }} }}
    @media (prefers-reduced-motion: reduce) {{
      .px-blink {{ animation: none; opacity: 1; }}
    }}
  ]]></style>

  <!-- Refined 1-Bit Hard Offset Shadow -->
  <rect x="8" y="8" width="428" height="142" fill="{t['shadow']}"/>

  <!-- Sharp Cartridge Body -->
  <rect x="2" y="2" width="428" height="142" fill="{t['surface']}" stroke="{t['border']}" stroke-width="2"/>

  <!-- Two-Ink Top Cartridge Rail + Grip Notches -->
  <rect x="4" y="4" width="424" height="5" fill="{accent}"/>
  <rect x="380" y="4" width="4" height="5" fill="{t['surface']}"/>
  <rect x="388" y="4" width="4" height="5" fill="{t['surface']}"/>
  <rect x="396" y="4" width="4" height="5" fill="{t['surface']}"/>

  <!-- 8x8 Pixel Icon Box -->
  <rect x="20" y="22" width="38" height="38" fill="{t['bg']}" stroke="{t['rule']}" stroke-width="1.5"/>
  {icon_pixels}

  <!-- Clean Bold Repo Name (No Eyebrow, No Glued Arrow) -->
  <text x="72" y="47" font-family="{FONT_SANS}" font-size="18.5" font-weight="700" letter-spacing="-0.3" fill="{t['ink']}">{escape(title)}</text>

  <!-- Language Mono Tag -->
  <rect x="{lang_x}" y="29" width="{lang_w}" height="22" fill="{t['bg']}" stroke="{t['rule']}" stroke-width="1.5"/>
  <text x="{lang_x + lang_w / 2:.1f}" y="43.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" fill="{t['ink']}">{escape(lang)}</text>

  <!-- Concrete Factual 1-Line Summary (Crisp Sans Prose, High Contrast) -->
  <text x="20" y="84" font-family="{FONT_SANS}" font-size="13" font-weight="400" fill="{t['text']}">{escape(desc)}</text>

  <!-- Subtle Inner Dashed Divider -->
  <line x1="20" y1="97" x2="414" y2="97" stroke="{t['rule']}" stroke-width="1.5" stroke-dasharray="4 4"/>

  <!-- Bottom Tech Tags -->
  {''.join(tag_svg)}
</svg>
'''


CARDS = [
    {
        "slug": "kb",
        "title": "kite-agent-kb",
        "desc": "Multi-agent local Markdown knowledge base and skill protocol",
        "lang": "Shell",
        "tags": ["Markdown", "Agents"],
        "accent": "lead",
        "icon": "kb",
    },
    {
        "slug": "skills",
        "title": "MCM_skills",
        "desc": "CUMCM modeling skills with data contracts and PDE checks",
        "lang": "Python",
        "tags": ["CUMCM", "Skills"],
        "accent": "answer",
        "icon": "skills",
    },
    {
        "slug": "pde",
        "title": "MCM_2026",
        "desc": "1D radial heat and moisture FVM solver with 60 unit tests",
        "lang": "Python",
        "tags": ["FVM", "PDE"],
        "accent": "lead",
        "icon": "pde",
    },
    {
        "slug": "clip",
        "title": "KiteClipboard",
        "desc": "Native macOS 14+ clipboard history with cursor-anchored paste",
        "lang": "Swift",
        "tags": ["SwiftUI", "AppKit"],
        "accent": "answer",
        "icon": "clip",
    },
]


def main() -> None:
    generate_animated_hero_webps()
    for mode in ("dark", "light"):
        (ASSETS / f"section-works-{mode}.svg").write_text(
            generate_divider(mode, "Selected work", "lead"),
            encoding="utf-8",
        )
        (ASSETS / f"section-activity-{mode}.svg").write_text(
            generate_divider(mode, "Contributions", "answer"),
            encoding="utf-8",
        )
        for c in CARDS:
            svg = generate_card(
                mode=mode,
                title=c["title"],
                desc=c["desc"],
                lang=c["lang"],
                tags=c["tags"],
                accent_key=c["accent"],
                icon_kind=c["icon"],
            )
            (ASSETS / f"card-{c['slug']}-{mode}.svg").write_text(svg, encoding="utf-8")

    # Clean up redundant footer SVGs (motto lives once inside the hero status bar per Gate 69)
    for stale in ("footer-dark.svg", "footer-light.svg"):
        p = ASSETS / stale
        if p.exists():
            p.unlink()

    print(f"Generated Style C v3 (Hallmark refined) assets in {ASSETS}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Deterministic generator for ciyuan1234 (KITE) GitHub profile animated SVGs.
Produces matched Dark and Light theme variants with zero external dependencies.
"""

from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)

FONT_SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_MONO = "'SF Mono', 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

THEMES = {
    "dark": {
        "bg0": "#080c14",
        "bg1": "#0d1321",
        "bg2": "#11192b",
        "card_bg0": "#0b101b",
        "card_bg1": "#0f1726",
        "border": "#1e293b",
        "border_soft": "#162033",
        "dot": "#24344d",
        "text_primary": "#f1f5f9",
        "text_secondary": "#94a3b8",
        "text_muted": "#64748b",
        "text_faint": "#475569",
        "pill_bg": "#111b2e",
        "pill_border": "#22324d",
        "pill_text": "#cbd5e1",
        "terminal_bg": "#060a12",
        "terminal_border": "#1e2e47",
        "cyan": "#22d3ee",
        "emerald": "#34d399",
        "violet": "#a78bfa",
        "sky": "#38bdf8",
        "title_grad_0": "#ffffff",
        "title_grad_1": "#67e8f9",
        "title_grad_2": "#34d399",
        "kite_fill_top": "#22d3ee",
        "kite_fill_mid": "#34d399",
        "kite_fill_bot": "#818cf8",
        "kite_facet_op": "0.20",
        "kite_facet_op2": "0.12",
        "orbit_stroke": "#38bdf8",
        "orbit_op": "0.30",
        "glow_op": "0.24",
        "rule_mid": "#1e293b",
    },
    "light": {
        "bg0": "#ffffff",
        "bg1": "#f6f9fc",
        "bg2": "#eef4fa",
        "card_bg0": "#ffffff",
        "card_bg1": "#f8fafc",
        "border": "#d0d7de",
        "border_soft": "#e2e8f0",
        "dot": "#cbd5e1",
        "text_primary": "#0f172a",
        "text_secondary": "#475569",
        "text_muted": "#64748b",
        "text_faint": "#94a3b8",
        "pill_bg": "#f1f5f9",
        "pill_border": "#cbd5e1",
        "pill_text": "#334155",
        "terminal_bg": "#f1f5f9",
        "terminal_border": "#cbd5e1",
        "cyan": "#0284c7",
        "emerald": "#059669",
        "violet": "#7c3aed",
        "sky": "#0369a1",
        "title_grad_0": "#0f172a",
        "title_grad_1": "#0284c7",
        "title_grad_2": "#059669",
        "kite_fill_top": "#0284c7",
        "kite_fill_mid": "#059669",
        "kite_fill_bot": "#6366f1",
        "kite_facet_op": "0.16",
        "kite_facet_op2": "0.10",
        "orbit_stroke": "#0284c7",
        "orbit_op": "0.26",
        "glow_op": "0.14",
        "rule_mid": "#cbd5e1",
    },
}


def generate_hero(mode: str) -> str:
    t = THEMES[mode]
    uid = f"h_{mode[0]}"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="300" viewBox="0 0 900 300" fill="none" role="img" aria-label="KITE — Open Source Engineering">
  <defs>
    <linearGradient id="{uid}_bg" x1="0" y1="0" x2="900" y2="300" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['bg0']}"/>
      <stop offset="55%" stop-color="{t['bg1']}"/>
      <stop offset="100%" stop-color="{t['bg2']}"/>
    </linearGradient>

    <linearGradient id="{uid}_border" x1="0" y1="0" x2="900" y2="300" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['cyan']}" stop-opacity="0.48"/>
      <stop offset="35%" stop-color="{t['border']}"/>
      <stop offset="70%" stop-color="{t['border']}"/>
      <stop offset="100%" stop-color="{t['emerald']}" stop-opacity="0.48"/>
    </linearGradient>

    <linearGradient id="{uid}_title" x1="56" y1="92" x2="410" y2="156" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['title_grad_0']}"/>
      <stop offset="58%" stop-color="{t['title_grad_1']}"/>
      <stop offset="100%" stop-color="{t['title_grad_2']}"/>
    </linearGradient>

    <linearGradient id="{uid}_pulse" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{t['cyan']}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{t['cyan']}" stop-opacity="1"/>
      <stop offset="100%" stop-color="{t['emerald']}" stop-opacity="0"/>
    </linearGradient>

    <linearGradient id="{uid}_kite_l" x1="0" y1="-72" x2="-50" y2="74" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['kite_fill_top']}"/>
      <stop offset="100%" stop-color="{t['kite_fill_bot']}"/>
    </linearGradient>

    <linearGradient id="{uid}_kite_r" x1="0" y1="-72" x2="50" y2="74" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['kite_fill_mid']}"/>
      <stop offset="100%" stop-color="{t['kite_fill_top']}"/>
    </linearGradient>

    <radialGradient id="{uid}_aura1" cx="720" cy="150" r="195" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['cyan']}" stop-opacity="{t['glow_op']}"/>
      <stop offset="55%" stop-color="{t['violet']}" stop-opacity="0.07"/>
      <stop offset="100%" stop-color="{t['bg0']}" stop-opacity="0"/>
    </radialGradient>

    <radialGradient id="{uid}_aura2" cx="150" cy="135" r="220" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['emerald']}" stop-opacity="0.11"/>
      <stop offset="100%" stop-color="{t['bg0']}" stop-opacity="0"/>
    </radialGradient>

    <pattern id="{uid}_dots" width="22" height="22" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1" fill="{t['dot']}" fill-opacity="0.55"/>
    </pattern>

    <clipPath id="{uid}_clip">
      <rect x="1" y="1" width="898" height="298" rx="16"/>
    </clipPath>

    <filter id="{uid}_glow" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="3.2" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>

    <path id="{uid}_orbit_path1" d="M -112,0 A 112,38 0 1,0 112,0 A 112,38 0 1,0 -112,0"/>
    <path id="{uid}_orbit_path2" d="M 94,0 A 94,31 0 1,1 -94,0 A 94,31 0 1,1 94,0"/>
  </defs>

  <style><![CDATA[
    .blink {{
      animation: blinkAnim 1.15s steps(1, end) infinite;
    }}
    @keyframes blinkAnim {{
      0%, 54% {{ opacity: 1; }}
      55%, 100% {{ opacity: 0; }}
    }}
    .trace-flow {{
      stroke-dasharray: 56 420;
      animation: traceRun 4.6s linear infinite;
    }}
    .trace-flow-2 {{
      stroke-dasharray: 38 440;
      animation: traceRun 6.2s linear infinite reverse;
    }}
    @keyframes traceRun {{
      0% {{ stroke-dashoffset: 476; }}
      100% {{ stroke-dashoffset: 0; }}
    }}
    .scan-line {{
      animation: scanSweep 7.5s ease-in-out infinite;
    }}
    @keyframes scanSweep {{
      0%, 100% {{ opacity: 0; transform: translateY(0px); }}
      15% {{ opacity: 0.24; }}
      50% {{ opacity: 0.10; transform: translateY(270px); }}
      85% {{ opacity: 0; transform: translateY(270px); }}
    }}
  ]]></style>

  <!-- Main Card Surface -->
  <g clip-path="url(#{uid}_clip)">
    <rect x="1" y="1" width="898" height="298" rx="16" fill="url(#{uid}_bg)"/>
    <rect x="1" y="1" width="898" height="298" fill="url(#{uid}_dots)"/>
    <rect x="1" y="1" width="898" height="298" fill="url(#{uid}_aura1)"/>
    <rect x="1" y="1" width="898" height="298" fill="url(#{uid}_aura2)"/>

    <!-- Subtle Ambient Scan Line -->
    <rect class="scan-line" x="0" y="12" width="900" height="1.5" fill="url(#{uid}_pulse)"/>

    <!-- Background Technical Crosshairs -->
    <g stroke="{t['border_soft']}" stroke-width="1">
      <line x1="546" y1="24" x2="546" y2="276" stroke-dasharray="3 6"/>
      <line x1="24" y1="54" x2="876" y2="54" stroke-opacity="0.72"/>
      <line x1="24" y1="252" x2="876" y2="252" stroke-opacity="0.72"/>
    </g>

    <!-- Aerospace Corner Brackets -->
    <g stroke="{t['cyan']}" stroke-width="1.6" stroke-linecap="square" opacity="0.75">
      <path d="M 18 32 L 18 18 L 32 18"/>
      <path d="M 868 18 L 882 18 L 882 32"/>
      <path d="M 18 268 L 18 282 L 32 282"/>
      <path d="M 868 282 L 882 282 L 882 268"/>
    </g>

    <!-- Top HUD Telemetry Strip -->
    <g>
      <circle cx="46" cy="36" r="4" fill="{t['emerald']}"/>
      <circle cx="46" cy="36" r="4" stroke="{t['emerald']}" stroke-width="1.4" fill="none">
        <animate attributeName="r" values="4;11;4" dur="2.8s" repeatCount="indefinite"/>
        <animate attributeName="opacity" values="0.85;0;0.85" dur="2.8s" repeatCount="indefinite"/>
      </circle>
      <text x="62" y="40" font-family="{FONT_MONO}" font-size="11" font-weight="600" letter-spacing="2.2" fill="{t['text_secondary']}">SYS // ONLINE</text>

      <!-- Subtle decorative signal bars -->
      <g opacity="0.55">
        <rect x="492" y="34" width="3" height="6" rx="1" fill="{t['cyan']}"/>
        <rect x="498" y="31" width="3" height="9" rx="1" fill="{t['cyan']}"/>
        <rect x="504" y="28" width="3" height="12" rx="1" fill="{t['emerald']}"/>
        <rect x="510" y="32" width="3" height="8" rx="1" fill="{t['emerald']}"/>
      </g>

      <text x="854" y="40" text-anchor="end" font-family="{FONT_MONO}" font-size="11" font-weight="500" letter-spacing="1.8" fill="{t['text_muted']}">@ciyuan1234</text>
    </g>

    <!-- Left Centerpiece: Brand Wordmark & Terminal Strip -->
    <g>
      <!-- Subtle Holographic Offset Echo -->
      <text x="58" y="146" font-family="{FONT_SANS}" font-size="76" font-weight="800" letter-spacing="16" fill="{t['cyan']}" opacity="0.14">KITE</text>
      <!-- Primary Wordmark -->
      <text x="54" y="143" font-family="{FONT_SANS}" font-size="76" font-weight="800" letter-spacing="16" fill="url(#{uid}_title)">KITE</text>

      <!-- Domain Tagline -->
      <text x="56" y="175" font-family="{FONT_MONO}" font-size="11.2" font-weight="600" letter-spacing="2.5" fill="{t['text_secondary']}">AGENTS  ·  SYSTEMS  ·  SCIENTIFIC COMPUTING  ·  OSS</text>

      <!-- Sleek Command Pill (generous padding so cursor never collides across OS fonts) -->
      <rect x="54" y="196" width="464" height="36" rx="9" fill="{t['terminal_bg']}" stroke="{t['terminal_border']}" stroke-width="1"/>
      <text x="72" y="218" font-family="{FONT_MONO}" font-size="12.5" font-weight="700" fill="{t['cyan']}">❯</text>
      <text x="92" y="218" font-family="{FONT_MONO}" font-size="11.6" font-weight="500" fill="{t['text_primary']}">build --deterministic --verifiable --local-first</text>
      <rect class="blink" x="454" y="206.5" width="7.5" height="14.5" rx="1.5" fill="{t['emerald']}"/>
    </g>

    <!-- Animated Bottom Telemetry Rail -->
    <g>
      <path d="M 46 271 L 210 271 L 222 263 L 348 263 L 360 271 L 522 271" stroke="{t['border']}" stroke-width="1.2"/>
      <path class="trace-flow" d="M 46 271 L 210 271 L 222 263 L 348 263 L 360 271 L 522 271" stroke="{t['cyan']}" stroke-width="1.8" stroke-linecap="round"/>

      <path d="M 564 271 L 656 271 L 668 264 L 754 264 L 766 271 L 854 271" stroke="{t['border']}" stroke-width="1.2"/>
      <path class="trace-flow-2" d="M 564 271 L 656 271 L 668 264 L 754 264 L 766 271 L 854 271" stroke="{t['emerald']}" stroke-width="1.8" stroke-linecap="round"/>

      <circle cx="46" cy="271" r="2.2" fill="{t['cyan']}"/>
      <circle cx="522" cy="271" r="2.2" fill="{t['emerald']}"/>
      <circle cx="564" cy="271" r="2.2" fill="{t['violet']}"/>
      <circle cx="854" cy="271" r="2.2" fill="{t['cyan']}"/>
    </g>

    <!-- Right Centerpiece: Kinetic Wireframe Origami KITE & Orbital Telemetry -->
    <g transform="translate(720, 150)">
      <!-- Slowly Rotating Outer Radar Ring -->
      <g>
        <animateTransform attributeName="transform" type="rotate" from="0 0 0" to="360 0 0" dur="42s" repeatCount="indefinite"/>
        <circle cx="0" cy="0" r="95" stroke="{t['border']}" stroke-width="1" stroke-dasharray="3 7" opacity="0.85"/>
        <circle cx="95" cy="0" r="2" fill="{t['cyan']}" opacity="0.7"/>
        <circle cx="-95" cy="0" r="2" fill="{t['violet']}" opacity="0.7"/>
      </g>
      <circle cx="0" cy="0" r="64" stroke="{t['border']}" stroke-width="0.8" opacity="0.6"/>

      <!-- Ambient Sparkle Dust -->
      <circle cx="-116" cy="-58" r="1.4" fill="{t['cyan']}">
        <animate attributeName="opacity" values="0.2;0.85;0.2" dur="3.1s" repeatCount="indefinite"/>
      </circle>
      <circle cx="108" cy="-64" r="1.5" fill="{t['emerald']}">
        <animate attributeName="opacity" values="0.8;0.15;0.8" dur="2.7s" repeatCount="indefinite"/>
      </circle>
      <circle cx="114" cy="54" r="1.4" fill="{t['violet']}">
        <animate attributeName="opacity" values="0.25;0.9;0.25" dur="3.8s" repeatCount="indefinite"/>
      </circle>

      <!-- Orbit Ring 1 (Tilted -24 deg) -->
      <g transform="rotate(-24)">
        <ellipse cx="0" cy="0" rx="112" ry="38" stroke="{t['orbit_stroke']}" stroke-width="1.15" stroke-dasharray="6 4" opacity="{t['orbit_op']}"/>
        <circle r="3.4" fill="{t['cyan']}" filter="url(#{uid}_glow)">
          <animateMotion dur="7.5s" repeatCount="indefinite" rotate="auto">
            <mpath href="#{uid}_orbit_path1"/>
          </animateMotion>
        </circle>
      </g>

      <!-- Orbit Ring 2 (Tilted +26 deg) -->
      <g transform="rotate(26)">
        <ellipse cx="0" cy="0" rx="94" ry="31" stroke="{t['emerald']}" stroke-width="1.05" opacity="{t['orbit_op']}"/>
        <circle r="2.8" fill="{t['emerald']}" filter="url(#{uid}_glow)">
          <animateMotion dur="5.8s" repeatCount="indefinite" rotate="auto">
            <mpath href="#{uid}_orbit_path2"/>
          </animateMotion>
        </circle>
      </g>

      <!-- Levitating Origami KITE Crystal -->
      <g>
        <animateTransform attributeName="transform" type="translate" values="0,-5; 0,5; 0,-5" dur="4.8s" repeatCount="indefinite" calcMode="spline" keySplines="0.45 0 0.55 1; 0.45 0 0.55 1"/>

        <!-- Kite Translucent Facets -->
        <polygon points="0,-72 -50,-10 0,-10" fill="{t['kite_fill_top']}" fill-opacity="{t['kite_facet_op']}"/>
        <polygon points="0,-72 50,-10 0,-10" fill="{t['kite_fill_mid']}" fill-opacity="{t['kite_facet_op2']}"/>
        <polygon points="-50,-10 0,74 0,-10" fill="url(#{uid}_kite_l)" fill-opacity="{t['kite_facet_op2']}"/>
        <polygon points="50,-10 0,74 0,-10" fill="url(#{uid}_kite_r)" fill-opacity="{t['kite_facet_op']}"/>

        <!-- Kite Wireframe Edges -->
        <polygon points="0,-72 50,-10 0,74 -50,-10" stroke="{t['cyan']}" stroke-width="1.7" stroke-linejoin="round" fill="none"/>
        <!-- Internal Facet Ribs -->
        <line x1="0" y1="-72" x2="0" y2="74" stroke="{t['emerald']}" stroke-width="1.15" opacity="0.85"/>
        <line x1="-50" y1="-10" x2="50" y2="-10" stroke="{t['cyan']}" stroke-width="1.15" opacity="0.8"/>
        <line x1="0" y1="-72" x2="0" y2="-10" stroke="{t['text_primary']}" stroke-width="1.2" opacity="0.5"/>
        <!-- Inner Diamond Accent -->
        <polygon points="0,-32 18,-10 0,18 -18,-10" stroke="{t['violet']}" stroke-width="1" stroke-dasharray="2 2" fill="none" opacity="0.78"/>

        <!-- Breathing Core Crystal -->
        <polygon points="0,-17 7,-10 0,-3 -7,-10" fill="{t['cyan']}" filter="url(#{uid}_glow)">
          <animate attributeName="opacity" values="0.65;1;0.65" dur="2.6s" repeatCount="indefinite"/>
        </polygon>

        <!-- Glowing Vertex Nodes -->
        <circle cx="0" cy="-72" r="3" fill="{t['cyan']}"/>
        <circle cx="50" cy="-10" r="2.8" fill="{t['emerald']}"/>
        <circle cx="-50" cy="-10" r="2.8" fill="{t['cyan']}"/>
        <circle cx="0" cy="74" r="3" fill="{t['violet']}"/>

        <!-- Trailing Kinetic Tail Filament -->
        <path d="M 0,74 Q 8,86 0,98" stroke="{t['violet']}" stroke-width="1.2" stroke-linecap="round" opacity="0.72" fill="none">
          <animate attributeName="d" values="M 0,74 Q 8,86 0,98; M 0,74 Q -8,86 0,98; M 0,74 Q 8,86 0,98" dur="3.6s" repeatCount="indefinite"/>
        </path>
      </g>
    </g>
  </g>

  <!-- Crisp Outer Border -->
  <rect x="1" y="1" width="898" height="298" rx="16" stroke="url(#{uid}_border)" stroke-width="1.25"/>
</svg>
'''


def generate_divider(mode: str, slug: str, label: str, right_tag: str, accent_key: str) -> str:
    t = THEMES[mode]
    accent = t[accent_key]
    uid = f"d_{slug}_{mode[0]}"
    # Generous width calc accounting for 11.5px mono + 2.2px letter-spacing (~9.5px/char)
    label_end_x = int(30 + len(label) * 9.5 + 18)
    right_start_x = int(892 - len(right_tag) * 8.4 - 18)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="36" viewBox="0 0 900 36" fill="none" role="img" aria-label="{escape(label)}">
  <defs>
    <linearGradient id="{uid}_line" x1="{label_end_x}" y1="18" x2="{right_start_x}" y2="18" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.55"/>
      <stop offset="50%" stop-color="{t['rule_mid']}" stop-opacity="0.9"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0.35"/>
    </linearGradient>
  </defs>
  <style><![CDATA[
    .shimmer {{
      stroke-dasharray: 44 640;
      animation: shim 4.8s linear infinite;
    }}
    @keyframes shim {{
      0% {{ stroke-dashoffset: 684; }}
      100% {{ stroke-dashoffset: 0; }}
    }}
  ]]></style>

  <!-- Accent Diamond -->
  <polygon points="14,13 19,18 14,23 9,18" fill="{accent}"/>
  <text x="30" y="22" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" letter-spacing="2.2" fill="{t['text_primary']}">{escape(label)}</text>

  <!-- Animated Signal Line -->
  <line x1="{label_end_x}" y1="18" x2="{right_start_x}" y2="18" stroke="url(#{uid}_line)" stroke-width="1"/>
  <line class="shimmer" x1="{label_end_x}" y1="18" x2="{right_start_x}" y2="18" stroke="{accent}" stroke-width="1.6" stroke-linecap="round"/>

  <!-- Right Tag -->
  <text x="892" y="22" text-anchor="end" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" letter-spacing="1.6" fill="{t['text_muted']}">{escape(right_tag)}</text>
</svg>
'''


def icon_svg(kind: str, color: str, bg_accent: str) -> str:
    if kind == "kb":
        return f'''
    <line x1="12" y1="25" x2="19" y2="12" stroke="{color}" stroke-width="1.5" opacity="0.7"/>
    <line x1="26" y1="25" x2="19" y2="12" stroke="{color}" stroke-width="1.5" opacity="0.7"/>
    <line x1="12" y1="25" x2="26" y2="25" stroke="{color}" stroke-width="1.5" opacity="0.5"/>
    <circle cx="19" cy="12" r="3.4" fill="{color}">
      <animate attributeName="opacity" values="0.65;1;0.65" dur="2.6s" repeatCount="indefinite"/>
    </circle>
    <circle cx="12" cy="25" r="2.6" fill="{bg_accent}" stroke="{color}" stroke-width="1.5"/>
    <circle cx="26" cy="25" r="2.6" fill="{bg_accent}" stroke="{color}" stroke-width="1.5"/>'''
    if kind == "skills":
        return f'''
    <path d="M 11 14 L 17 19.5 L 11 25" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
    <line x1="20" y1="25" x2="27" y2="25" stroke="{color}" stroke-width="2" stroke-linecap="round">
      <animate attributeName="opacity" values="1;0.25;1" dur="1.4s" repeatCount="indefinite"/>
    </line>'''
    if kind == "pde":
        return f'''
    <line x1="10" y1="26" x2="28" y2="26" stroke="{color}" stroke-width="1.2" opacity="0.45"/>
    <line x1="10" y1="11" x2="10" y2="26" stroke="{color}" stroke-width="1.2" opacity="0.45"/>
    <path d="M 10 24 Q 15 11 19 18 T 28 13" stroke="{color}" stroke-width="2" stroke-linecap="round" fill="none">
      <animate attributeName="d" values="M 10 24 Q 15 11 19 18 T 28 13; M 10 24 Q 15 15 19 16 T 28 11; M 10 24 Q 15 11 19 18 T 28 13" dur="3.8s" repeatCount="indefinite"/>
    </path>
    <circle cx="28" cy="13" r="2.2" fill="{color}"/>'''
    return f'''
    <rect x="13" y="10" width="14" height="16" rx="2.5" stroke="{color}" stroke-width="1.4" opacity="0.45"/>
    <rect x="10" y="13" width="14" height="16" rx="2.5" fill="{bg_accent}" stroke="{color}" stroke-width="1.7"/>
    <line x1="13.5" y1="18.5" x2="20.5" y2="18.5" stroke="{color}" stroke-width="1.5" stroke-linecap="round"/>
    <line x1="13.5" y1="22.5" x2="18.5" y2="22.5" stroke="{color}" stroke-width="1.5" stroke-linecap="round" opacity="0.75"/>'''


def generate_card(
    mode: str,
    slug: str,
    title: str,
    desc: str,
    badge: str,
    tags: list[str],
    accent_key: str,
    icon_kind: str,
) -> str:
    t = THEMES[mode]
    accent = t[accent_key]
    uid = f"c_{slug}_{mode[0]}"

    pills_svg = []
    px = 22
    for tag in tags:
        pw = int(len(tag) * 6.8 + 20)
        pills_svg.append(
            f'<rect x="{px}" y="114" width="{pw}" height="22" rx="6" fill="{t["pill_bg"]}" stroke="{t["pill_border"]}" stroke-width="0.9"/>'
            f'<text x="{px + pw / 2:.1f}" y="128.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.2" font-weight="500" fill="{t["pill_text"]}">{escape(tag)}</text>'
        )
        px += pw + 8

    # Generous badge width accounting for dot + letter-spacing 0.8 + right margin
    badge_w = int(len(badge) * 7.2 + 34)
    badge_x = 418 - badge_w

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="440" height="156" viewBox="0 0 440 156" fill="none" role="img" aria-label="{escape(title)} — {escape(desc)}">
  <defs>
    <linearGradient id="{uid}_bg" x1="0" y1="0" x2="440" y2="156" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['card_bg0']}"/>
      <stop offset="100%" stop-color="{t['card_bg1']}"/>
    </linearGradient>

    <linearGradient id="{uid}_top" x1="20" y1="0" x2="420" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.9"/>
      <stop offset="45%" stop-color="{accent}" stop-opacity="0.25"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0"/>
    </linearGradient>

    <radialGradient id="{uid}_glow" cx="38" cy="36" r="145" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.14"/>
      <stop offset="100%" stop-color="{t['card_bg0']}" stop-opacity="0"/>
    </radialGradient>

    <clipPath id="{uid}_clip">
      <rect x="1" y="1" width="438" height="154" rx="14"/>
    </clipPath>
  </defs>

  <style><![CDATA[
    .rail-pulse {{
      stroke-dasharray: 48 410;
      animation: railRun 5.2s linear infinite;
    }}
    @keyframes railRun {{
      0% {{ stroke-dashoffset: 458; }}
      100% {{ stroke-dashoffset: 0; }}
    }}
  ]]></style>

  <g clip-path="url(#{uid}_clip)">
    <rect x="1" y="1" width="438" height="154" rx="14" fill="url(#{uid}_bg)"/>
    <rect x="1" y="1" width="438" height="154" fill="url(#{uid}_glow)"/>

    <!-- Top Accent Energy Rail + Subtle Moving Glint -->
    <rect x="16" y="1" width="408" height="2" fill="url(#{uid}_top)"/>
    <line class="rail-pulse" x1="16" y1="2" x2="424" y2="2" stroke="{accent}" stroke-width="2" stroke-linecap="round" opacity="0.85"/>

    <!-- Icon Badge -->
    <g transform="translate(22, 20)">
      <rect x="0" y="0" width="38" height="38" rx="10" fill="{t['pill_bg']}" stroke="{accent}" stroke-opacity="0.42" stroke-width="1"/>
      {icon_svg(icon_kind, accent, t['pill_bg'])}
    </g>

    <!-- Top-Right Micro Status Pill -->
    <g>
      <rect x="{badge_x}" y="26" width="{badge_w}" height="22" rx="11" fill="{t['pill_bg']}" stroke="{accent}" stroke-opacity="0.38" stroke-width="0.9"/>
      <circle cx="{badge_x + 12}" cy="37" r="2.7" fill="{accent}">
        <animate attributeName="opacity" values="0.45;1;0.45" dur="2.4s" repeatCount="indefinite"/>
      </circle>
      <text x="{badge_x + 22}" y="40.5" font-family="{FONT_MONO}" font-size="9.5" font-weight="600" letter-spacing="0.8" fill="{t['text_secondary']}">{escape(badge)}</text>
    </g>

    <!-- Repo Name -->
    <text x="72" y="45" font-family="{FONT_SANS}" font-size="18.5" font-weight="700" letter-spacing="0.2" fill="{t['text_primary']}">{escape(title)}</text>

    <!-- Concise 1-Line Technical Description -->
    <text x="22" y="88" font-family="{FONT_SANS}" font-size="13" font-weight="400" fill="{t['text_secondary']}">{escape(desc)}</text>

    <!-- Tech Stack Pills -->
    <g>
      {''.join(pills_svg)}
    </g>

    <!-- Subtle Open-Link Arrow -->
    <text x="416" y="130" text-anchor="end" font-family="{FONT_MONO}" font-size="14" font-weight="600" fill="{accent}" opacity="0.85">↗</text>
  </g>

  <rect x="1" y="1" width="438" height="154" rx="14" stroke="{t['border']}" stroke-width="1.15"/>
</svg>
'''


def generate_footer(mode: str) -> str:
    t = THEMES[mode]
    uid = f"f_{mode[0]}"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="48" viewBox="0 0 900 48" fill="none" role="img" aria-label="Praise the great spirit of open source.">
  <defs>
    <linearGradient id="{uid}_bar" x1="40" y1="12" x2="860" y2="12" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['border']}" stop-opacity="0"/>
      <stop offset="25%" stop-color="{t['cyan']}" stop-opacity="0.4"/>
      <stop offset="50%" stop-color="{t['emerald']}" stop-opacity="0.7"/>
      <stop offset="75%" stop-color="{t['violet']}" stop-opacity="0.4"/>
      <stop offset="100%" stop-color="{t['border']}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <style><![CDATA[
    .f-pulse {{
      stroke-dasharray: 64 760;
      animation: fp 5.5s linear infinite;
    }}
    @keyframes fp {{
      0% {{ stroke-dashoffset: 824; }}
      100% {{ stroke-dashoffset: 0; }}
    }}
  ]]></style>

  <line x1="40" y1="10" x2="860" y2="10" stroke="url(#{uid}_bar)" stroke-width="1"/>
  <line class="f-pulse" x1="40" y1="10" x2="860" y2="10" stroke="{t['cyan']}" stroke-width="1.6" stroke-linecap="round"/>

  <text x="450" y="34" text-anchor="middle" font-family="{FONT_MONO}" font-size="11" font-weight="500" letter-spacing="2.4" fill="{t['text_muted']}">PRAISE THE GREAT SPIRIT OF OPEN SOURCE.</text>
</svg>
'''


CARDS = [
    {
        "slug": "kb",
        "title": "kite-agent-kb",
        "desc": "Multi-agent local knowledge architecture & skill protocol",
        "badge": "AGENT KB",
        "tags": ["Shell", "Markdown", "Local-First"],
        "accent": "emerald",
        "icon": "kb",
    },
    {
        "slug": "skills",
        "title": "MCM_skills",
        "desc": "Verifiable AI workflow pack with data contracts & PDE gates",
        "badge": "WORKFLOW",
        "tags": ["Python", "Agent Skills", "Contracts"],
        "accent": "cyan",
        "icon": "skills",
    },
    {
        "slug": "pde",
        "title": "MCM_2026",
        "desc": "Reproducible 1D radial heat-moisture FVM PDE solver",
        "badge": "60 TESTS",
        "tags": ["Python", "FVM / PDE", "Reproducible"],
        "accent": "violet",
        "icon": "pde",
    },
    {
        "slug": "clip",
        "title": "KiteClipboard",
        "desc": "Local-first native macOS clipboard & quick-paste utility",
        "badge": "MACOS 14+",
        "tags": ["Swift", "SwiftUI", "AppKit"],
        "accent": "sky",
        "icon": "clip",
    },
]


def main() -> None:
    for mode in ("dark", "light"):
        (ASSETS / f"hero-{mode}.svg").write_text(generate_hero(mode), encoding="utf-8")
        (ASSETS / f"section-works-{mode}.svg").write_text(
            generate_divider(mode, "works", "SELECTED REPOSITORIES", "04 // PUBLIC", "cyan"),
            encoding="utf-8",
        )
        (ASSETS / f"section-activity-{mode}.svg").write_text(
            generate_divider(mode, "activity", "CONTRIBUTION MATRIX", "AUTO-SYNCED", "emerald"),
            encoding="utf-8",
        )
        (ASSETS / f"footer-{mode}.svg").write_text(generate_footer(mode), encoding="utf-8")
        for c in CARDS:
            svg = generate_card(
                mode=mode,
                slug=c["slug"],
                title=c["title"],
                desc=c["desc"],
                badge=c["badge"],
                tags=c["tags"],
                accent_key=c["accent"],
                icon_kind=c["icon"],
            )
            (ASSETS / f"card-{c['slug']}-{mode}.svg").write_text(svg, encoding="utf-8")

    print(f"Generated {len(list(ASSETS.glob('*.svg')))} SVG assets in {ASSETS}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Post-process Platane/snk generated SVGs so contribution cells smoothly regrow
shortly after the snake passes over them ("eat-and-regrow") instead of staying
blank until the snake returns to the starting point at 100%.
Also hides the bottom progress bar (.u) for a cleaner, endless-loop visual.
"""

from pathlib import Path
import re
import sys

HOLD_PCT = 9.0   # % of loop cell stays empty while snake tail clears it (~1.5s)
FADE_PCT = 2.6   # % of loop cell smoothly blooms back to its original leaf color (~0.45s)

CELL_KF_RE = re.compile(
    r"@keyframes\s+(c\d+)\{\s*([\d.]+)%\{fill:(var\(--c\d\))\}\s*[\d.]+%,100%\{fill:var\(--ce\)\}\s*\}"
)


def rewrite_cell_keyframe(match: re.Match) -> str:
    name = match.group(1)
    t_eat = float(match.group(2))
    color_var = match.group(3)

    t_gone = min(99.96, t_eat + 0.04)
    raw_hold_end = t_eat + HOLD_PCT
    raw_bloom_end = raw_hold_end + FADE_PCT

    if raw_bloom_end < 99.85:
        return (
            f"@keyframes {name}{{"
            f"0%,{t_eat:.2f}%{{fill:{color_var}}}"
            f"{t_gone:.2f}%,{raw_hold_end:.2f}%{{fill:var(--ce)}}"
            f"{raw_bloom_end:.2f}%,100%{{fill:{color_var}}}"
            f"}}"
        )

    if raw_hold_end < 99.85:
        # Finishes blooming cleanly at 100% so 100% == 0% with zero snap
        return (
            f"@keyframes {name}{{"
            f"0%,{t_eat:.2f}%{{fill:{color_var}}}"
            f"{t_gone:.2f}%,{raw_hold_end:.2f}%{{fill:var(--ce)}}"
            f"99.95%,100%{{fill:{color_var}}}"
            f"}}"
        )

    # Wraps across 100% -> 0%: stays empty across seam, then blooms early in next cycle
    hold_end = raw_hold_end - 100.0
    bloom_end = min(t_eat - 0.1, raw_bloom_end - 100.0)
    if bloom_end <= hold_end:
        bloom_end = min(t_eat - 0.1, hold_end + 0.5)
    return (
        f"@keyframes {name}{{"
        f"0%,{hold_end:.2f}%{{fill:var(--ce)}}"
        f"{bloom_end:.2f}%,{t_eat:.2f}%{{fill:{color_var}}}"
        f"{t_gone:.2f}%,100%{{fill:var(--ce)}}"
        f"}}"
    )


def patch_svg(path: Path) -> int:
    svg = path.read_text(encoding="utf-8")
    patched, count = CELL_KF_RE.subn(rewrite_cell_keyframe, svg)
    # Hide the linear progress bar so the grid feels like a seamless endless garden
    if ".u{display:none}" not in patched:
        patched = patched.replace("</style>", ".u{display:none}</style>", 1)
    path.write_text(patched, encoding="utf-8")
    return count


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: patch_snake.py <svg_path> [<svg_path> ...]", file=sys.stderr)
        sys.exit(1)
    for arg in sys.argv[1:]:
        p = Path(arg)
        n = patch_svg(p)
        print(f"Patched {p.name}: rewrote {n} cell keyframes for continuous regrowth")


if __name__ == "__main__":
    main()

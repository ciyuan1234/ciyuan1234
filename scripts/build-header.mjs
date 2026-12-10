// Generates assets/header-light.svg and assets/header-dark.svg.
// Run: node scripts/build-header.mjs
import { mkdir, writeFile } from "node:fs/promises";

const themes = {
  light: { bg: "#f6f8fa", border: "#d0d7de", text: "#1f2328", muted: "#59636e", grid: "#d8dee4", accent: "#bc4c00", accentSoft: "#fff1e5" },
  dark: { bg: "#151b23", border: "#3d444d", text: "#f0f6fc", muted: "#9198a1", grid: "#262c36", accent: "#f0883e", accentSoft: "#2d1b0e" },
};

const width = 1200;
const height = 300;
const font = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', 'Noto Sans CJK SC', Helvetica, Arial, sans-serif";
const mono = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace";

function header(t) {
  // Coordinate grid on the right half.
  const grid = [];
  for (let x = 660; x <= 1160; x += 40) grid.push(`<line x1="${x}" y1="20" x2="${x}" y2="280"/>`);
  for (let y = 40; y <= 280; y += 40) grid.push(`<line x1="640" y1="${y}" x2="1180" y2="${y}"/>`);

  // Kite: a diamond with cross spars, flying on a damped-sine string.
  const kx = 1010, ky = 108;
  const kite = `M ${kx} ${ky - 58} L ${kx + 40} ${ky} L ${kx} ${ky + 74} L ${kx - 40} ${ky} Z`;
  const string = [];
  for (let i = 0; i <= 60; i++) {
    const s = i / 60;
    const x = kx - s * 300;
    const y = ky + 74 + s * 120 + Math.sin(s * Math.PI * 3) * 18 * (1 - s);
    string.push((i ? "L " : "M ") + x.toFixed(1) + " " + y.toFixed(1));
  }
  const bows = [0.2, 0.4, 0.6].map(s => {
    const x = kx - s * 300;
    const y = ky + 74 + s * 120 + Math.sin(s * Math.PI * 3) * 18 * (1 - s);
    return `<path d="M ${(x - 9).toFixed(1)} ${(y - 6).toFixed(1)} L ${x.toFixed(1)} ${y.toFixed(1)} L ${(x - 9).toFixed(1)} ${(y + 6).toFixed(1)}"/>`;
  });

  return `<svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="${height}" viewBox="0 0 ${width} ${height}" role="img" aria-labelledby="title desc">
  <title id="title">秋安.kite</title>
  <desc id="desc">数学建模 · AI 工具 · macOS 原生应用。Math modeling, AI tooling and native macOS apps.</desc>
  <rect x="0.5" y="0.5" width="${width - 1}" height="${height - 1}" rx="16" fill="${t.bg}" stroke="${t.border}"/>
  <defs>
    <linearGradient id="fade" x1="640" y1="0" x2="1180" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#fff" stop-opacity="0"/>
      <stop offset="0.35" stop-color="#fff" stop-opacity="1"/>
    </linearGradient>
    <mask id="grid-mask"><rect x="0" y="0" width="${width}" height="${height}" fill="url(#fade)"/></mask>
  </defs>
  <g stroke="${t.grid}" stroke-width="1" mask="url(#grid-mask)">${grid.join("")}</g>
  <path d="${string.join(" ")}" fill="none" stroke="${t.muted}" stroke-width="1.5" stroke-dasharray="4 5"/>
  <g fill="none" stroke="${t.accent}" stroke-width="2" stroke-linecap="round">${bows.join("")}</g>
  <path d="${kite}" fill="${t.accentSoft}" stroke="${t.accent}" stroke-width="2.5" stroke-linejoin="round"/>
  <path d="M ${kx} ${ky - 58} L ${kx} ${ky + 74} M ${kx - 40} ${ky} L ${kx + 40} ${ky}" stroke="${t.accent}" stroke-width="1.5"/>
  <g font-family="${mono}" font-size="13" fill="${t.muted}">
    <text x="${kx + 52}" y="${ky + 4}">(x, y)</text>
  </g>
  <g font-family="${font}">
    <text x="72" y="128" font-size="64" font-weight="700" fill="${t.text}" letter-spacing="-1">秋安<tspan fill="${t.accent}">.</tspan>kite</text>
    <text x="74" y="180" font-size="24" fill="${t.text}">数学建模 · AI 工具 · macOS 原生应用</text>
    <text x="74" y="214" font-size="17" fill="${t.muted}">Math modeling · AI tooling · Native macOS apps</text>
  </g>
  <g font-family="${mono}" font-size="14" fill="${t.muted}">
    <text x="74" y="256">@ciyuan1234 — 赞美伟大的开源精神</text>
  </g>
</svg>
`;
}

await mkdir(new URL("../assets/", import.meta.url), { recursive: true });
for (const [name, theme] of Object.entries(themes)) {
  await writeFile(new URL(`../assets/header-${name}.svg`, import.meta.url), header(theme));
}
console.log("Wrote assets/header-light.svg and assets/header-dark.svg");

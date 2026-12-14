#!/usr/bin/env python3
"""Generate bespoke animated dark & light cyber-editorial hero SVGs for github.com/anderson1950s."""

from pathlib import Path

# ---- Edit your profile copy here, then run `python3 build.py` ----
EYEBROW = "AI-NATIVE SYSTEMS  ·  NANJING"
HEADLINE_1 = "Building systems"
HEADLINE_2 = "that quietly work."
SUBTITLE_1 = "Languages fade in the AI era."
SUBTITLE_2 = "Architecture, taste, and systems endure."

CARDS = [
    ("01", "AI WORKFLOWS", "Agent Orchestration", "Autonomous dev tooling", "gold"),
    ("02", "NETWORKING", "Zero-Trust Mesh", "Smart routing & edge", "cyan"),
    ("03", "SELF-HOSTING", "Private Cloud & Lab", "NAS, HomeLab & craft", "violet"),
]

FOOTER_LEFT = "macOS · Linux · Tailscale · Cloudflare"
FOOTER_LINK = "blog.julysong.com ↗"
# ------------------------------------------------------------------

THEMES = {
    "dark": {
        "bg0": "#070a10",
        "bg1": "#0d1117",
        "bg2": "#111722",
        "border": "#263042",
        "grid": "#1b2432",
        "pill_bg": "#141a24",
        "pill_border": "#2d3748",
        "eyebrow": "#cbd5e1",
        "title_top": "#ffffff",
        "title_bot": "#b8c7dc",
        "title_accent_a": "#fbbf24",
        "title_accent_b": "#f59e0b",
        "title_accent_c": "#38bdf8",
        "subtitle": "#8b9bb4",
        "card_bg": "#0f1520",
        "card_border": "#212b3a",
        "card_k": "#f1f5f9",
        "card_v": "#8b9bb4",
        "gold": "#f5b841",
        "cyan": "#38bdf8",
        "violet": "#a78bfa",
        "ring_outer": "#263449",
        "ring_inner": "#334763",
        "wire": "#2a3a52",
        "wire_bright": "#38bdf8",
        "node_bg": "#0d131f",
        "footer": "#64748b",
        "divider": "#1e293b",
        "scan_opacity": "0.09",
        "glow_opacity": "0.22",
    },
    "light": {
        "bg0": "#ffffff",
        "bg1": "#f8fafc",
        "bg2": "#f1f5f9",
        "border": "#cbd5e1",
        "grid": "#e2e8f0",
        "pill_bg": "#ffffff",
        "pill_border": "#cbd5e1",
        "eyebrow": "#475569",
        "title_top": "#0f172a",
        "title_bot": "#334155",
        "title_accent_a": "#b45309",
        "title_accent_b": "#d97706",
        "title_accent_c": "#0284c7",
        "subtitle": "#475569",
        "card_bg": "#ffffff",
        "card_border": "#cbd5e1",
        "card_k": "#0f172a",
        "card_v": "#475569",
        "gold": "#b45309",
        "cyan": "#0284c7",
        "violet": "#7c3aed",
        "ring_outer": "#cbd5e1",
        "ring_inner": "#94a3b8",
        "wire": "#cbd5e1",
        "wire_bright": "#0284c7",
        "node_bg": "#ffffff",
        "footer": "#64748b",
        "divider": "#e2e8f0",
        "scan_opacity": "0.06",
        "glow_opacity": "0.14",
    },
}


def esc(text: str) -> str:
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def render_svg(theme_name: str) -> str:
    t = THEMES[theme_name]

    # 3 glowing glassmorphic Bento cards at bottom
    card_blocks = []
    for i, (num, title, line1, line2, color_key) in enumerate(CARDS):
        x = 36 + i * (258 + 17)
        acc = t[color_key]
        card_blocks.append(f'''  <g>
    <rect x="{x}" y="226" width="258" height="96" rx="11" fill="{t["card_bg"]}" stroke="{t["card_border"]}" stroke-width="1"/>
    <rect x="{x + 14}" y="226.5" width="76" height="2" rx="1" fill="{acc}" opacity="0.9"/>
    <circle cx="{x + 236}" cy="246" r="3" fill="{acc}" opacity="0.75" class="dot-blink-{i}"/>
    <text x="{x + 18}" y="250" class="mono" font-size="10" font-weight="700" letter-spacing="1.4" fill="{acc}">{esc(num)} · {esc(title)}</text>
    <text x="{x + 18}" y="280" class="sans" font-size="14.5" font-weight="600" fill="{t["card_k"]}">{esc(line1)}</text>
    <text x="{x + 18}" y="301" class="sans" font-size="12" fill="{t["card_v"]}">{esc(line2)}</text>
  </g>''')

    # Orbital hub center at (716, 118)
    cx, cy = 716, 118
    # 6 satellite nodes around the core
    nodes = [
        (618, 72, "gold"),
        (716, 36, "cyan"),
        (812, 74, "violet"),
        (804, 168, "cyan"),
        (708, 196, "gold"),
        (620, 158, "violet"),
    ]

    # Mesh links between satellites and core
    mesh_lines = []
    for nx, ny, _ in nodes:
        mesh_lines.append(
            f'    <line x1="{cx}" y1="{cy}" x2="{nx}" y2="{ny}" stroke="{t["wire"]}" stroke-width="1" opacity="0.85"/>'
        )
    # Outer polygon connections
    for idx in range(len(nodes)):
        x1, y1, _ = nodes[idx]
        x2, y2, _ = nodes[(idx + 1) % len(nodes)]
        mesh_lines.append(
            f'    <line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{t["wire"]}" stroke-width="0.9" stroke-dasharray="3 4" opacity="0.75"/>'
        )

    # Satellite node visuals
    node_circles = []
    for idx, (nx, ny, ckey) in enumerate(nodes):
        acc = t[ckey]
        node_circles.append(
            f'    <circle cx="{nx}" cy="{ny}" r="5.5" fill="{t["node_bg"]}" stroke="{acc}" stroke-width="1.3"/>\n'
            f'    <circle cx="{nx}" cy="{ny}" r="2.2" fill="{acc}" class="dot-blink-{idx % 3}"/>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 374" width="880" height="374" role="img" aria-label="Anderson — Cyber Editorial Systems Profile ({theme_name})">
  <defs>
    <linearGradient id="bg-{theme_name}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{t["bg0"]}"/>
      <stop offset="55%" stop-color="{t["bg1"]}"/>
      <stop offset="100%" stop-color="{t["bg2"]}"/>
    </linearGradient>

    <linearGradient id="title-grad-{theme_name}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{t["title_accent_a"]}"/>
      <stop offset="55%" stop-color="{t["title_accent_b"]}"/>
      <stop offset="100%" stop-color="{t["title_accent_c"]}"/>
    </linearGradient>

    <linearGradient id="top-beam-{theme_name}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{t["gold"]}" stop-opacity="0"/>
      <stop offset="30%" stop-color="{t["gold"]}" stop-opacity="0.9"/>
      <stop offset="70%" stop-color="{t["cyan"]}" stop-opacity="0.85"/>
      <stop offset="100%" stop-color="{t["violet"]}" stop-opacity="0"/>
    </linearGradient>

    <linearGradient id="scan-grad-{theme_name}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{t["cyan"]}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{t["cyan"]}" stop-opacity="{t["scan_opacity"]}"/>
      <stop offset="100%" stop-color="{t["cyan"]}" stop-opacity="0"/>
    </linearGradient>

    <radialGradient id="glow-gold-{theme_name}" cx="78%" cy="28%" r="34%">
      <stop offset="0%" stop-color="{t["gold"]}" stop-opacity="{t["glow_opacity"]}"/>
      <stop offset="100%" stop-color="{t["gold"]}" stop-opacity="0"/>
    </radialGradient>

    <radialGradient id="glow-cyan-{theme_name}" cx="86%" cy="46%" r="30%">
      <stop offset="0%" stop-color="{t["cyan"]}" stop-opacity="{t["glow_opacity"]}"/>
      <stop offset="100%" stop-color="{t["cyan"]}" stop-opacity="0"/>
    </radialGradient>

    <radialGradient id="glow-left-{theme_name}" cx="14%" cy="18%" r="28%">
      <stop offset="0%" stop-color="{t["violet"]}" stop-opacity="0.11"/>
      <stop offset="100%" stop-color="{t["violet"]}" stop-opacity="0"/>
    </radialGradient>

    <pattern id="grid-{theme_name}" x="0" y="0" width="28" height="28" patternUnits="userSpaceOnUse">
      <path d="M 28 0 L 0 0 0 28" fill="none" stroke="{t["grid"]}" stroke-width="0.65" opacity="0.55"/>
    </pattern>

    <filter id="neon-{theme_name}" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="2.5" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>

    <clipPath id="clip-{theme_name}">
      <rect x="1" y="1" width="878" height="372" rx="14"/>
    </clipPath>

    <!-- Packet flight paths for animated signal pulses -->
    <path id="pkt1-{theme_name}" d="M 618 72 L 716 118 L 812 74 L 716 36 Z"/>
    <path id="pkt2-{theme_name}" d="M 804 168 L 716 118 L 620 158 L 708 196 Z"/>
    <path id="pkt3-{theme_name}" d="M 716 36 L 716 118 L 708 196"/>
  </defs>

  <style>
    .sans {{
      font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "Segoe UI", "Inter", Helvetica, Arial, sans-serif;
    }}
    .mono {{
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", monospace;
    }}
    @keyframes spinCW {{
      from {{ transform: rotate(0deg); }}
      to {{ transform: rotate(360deg); }}
    }}
    @keyframes spinCCW {{
      from {{ transform: rotate(360deg); }}
      to {{ transform: rotate(0deg); }}
    }}
    @keyframes pulseCore {{
      0%, 100% {{ opacity: 1; transform: scale(1); }}
      50% {{ opacity: 0.6; transform: scale(1.18); }}
    }}
    @keyframes ripple {{
      0% {{ r: 9; opacity: 0.75; }}
      100% {{ r: 34; opacity: 0; }}
    }}
    @keyframes scanSweep {{
      0% {{ transform: translateX(-260px); }}
      100% {{ transform: translateX(960px); }}
    }}
    @keyframes blink {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.3; }}
    }}
    @keyframes flowDash {{
      to {{ stroke-dashoffset: -48; }}
    }}
    .orbit-outer {{
      transform-origin: {cx}px {cy}px;
      animation: spinCW 28s linear infinite;
    }}
    .orbit-inner {{
      transform-origin: {cx}px {cy}px;
      animation: spinCCW 18s linear infinite;
    }}
    .core-pulse {{
      transform-origin: {cx}px {cy}px;
      animation: pulseCore 2.8s ease-in-out infinite;
    }}
    .core-ripple {{
      animation: ripple 3s cubic-bezier(0.2, 0.7, 0.3, 1) infinite;
    }}
    .core-ripple-delay {{
      animation: ripple 3s cubic-bezier(0.2, 0.7, 0.3, 1) 1.5s infinite;
    }}
    .scanner {{
      animation: scanSweep 7s ease-in-out infinite;
    }}
    .dot-blink-0 {{ animation: blink 2.6s ease-in-out infinite; }}
    .dot-blink-1 {{ animation: blink 2.6s ease-in-out 0.8s infinite; }}
    .dot-blink-2 {{ animation: blink 2.6s ease-in-out 1.6s infinite; }}
    .active-wire {{
      stroke-dasharray: 6 10;
      animation: flowDash 2.4s linear infinite;
    }}
  </style>

  <!-- Outer Frame -->
  <rect x="0.5" y="0.5" width="879" height="373" rx="14" fill="url(#bg-{theme_name})" stroke="{t["border"]}" stroke-width="1"/>

  <g clip-path="url(#clip-{theme_name})">
    <!-- Subtle cyber blueprint grid & ambient dual aurora glows -->
    <rect x="1" y="1" width="878" height="372" fill="url(#grid-{theme_name})"/>
    <rect x="1" y="1" width="878" height="372" fill="url(#glow-gold-{theme_name})"/>
    <rect x="1" y="1" width="878" height="372" fill="url(#glow-cyan-{theme_name})"/>
    <rect x="1" y="1" width="878" height="372" fill="url(#glow-left-{theme_name})"/>

    <!-- Subtle sweeping light beam -->
    <rect x="0" y="0" width="220" height="374" fill="url(#scan-grad-{theme_name})" class="scanner"/>

    <!-- Top hairline glowing accent bar -->
    <rect x="36" y="1" width="540" height="2" fill="url(#top-beam-{theme_name})"/>

    <!-- Right-side Animated Orbital Mesh Core -->
    <g fill="none">
      <!-- Rotating outer & inner cyber rings -->
      <circle cx="{cx}" cy="{cy}" r="88" stroke="{t["ring_outer"]}" stroke-width="1" stroke-dasharray="14 8 3 8" class="orbit-outer"/>
      <circle cx="{cx}" cy="{cy}" r="58" stroke="{t["ring_inner"]}" stroke-width="1" stroke-dasharray="6 6" class="orbit-inner"/>
      <circle cx="{cx}" cy="{cy}" r="36" stroke="{t["gold"]}" stroke-width="0.7" opacity="0.35"/>

      <!-- Mesh connections -->
{chr(10).join(mesh_lines)}

      <!-- Animated flowing signal tracks -->
      <path d="M 618 72 L 716 118 L 812 74" stroke="{t["gold"]}" stroke-width="1.2" opacity="0.65" class="active-wire"/>
      <path d="M 620 158 L 716 118 L 804 168" stroke="{t["cyan"]}" stroke-width="1.2" opacity="0.65" class="active-wire"/>

      <!-- Satellite nodes -->
{chr(10).join(node_circles)}

      <!-- Traveling glowing data packets (SMIL animateMotion) -->
      <circle r="3.2" fill="{t["gold"]}" filter="url(#neon-{theme_name})">
        <animateMotion dur="4.2s" repeatCount="indefinite" rotate="auto">
          <mpath href="#pkt1-{theme_name}"/>
        </animateMotion>
      </circle>
      <circle r="3.0" fill="{t["cyan"]}" filter="url(#neon-{theme_name})">
        <animateMotion dur="5.0s" repeatCount="indefinite" rotate="auto">
          <mpath href="#pkt2-{theme_name}"/>
        </animateMotion>
      </circle>
      <circle r="2.6" fill="{t["violet"]}" filter="url(#neon-{theme_name})">
        <animateMotion dur="3.4s" repeatCount="indefinite">
          <mpath href="#pkt3-{theme_name}"/>
        </animateMotion>
      </circle>

      <!-- Central breathing core + dual ripples -->
      <circle cx="{cx}" cy="{cy}" r="9" stroke="{t["gold"]}" stroke-width="1.2" class="core-ripple"/>
      <circle cx="{cx}" cy="{cy}" r="9" stroke="{t["cyan"]}" stroke-width="1" class="core-ripple-delay"/>
      <circle cx="{cx}" cy="{cy}" r="14" fill="{t["node_bg"]}" stroke="{t["gold"]}" stroke-width="1.5"/>
      <circle cx="{cx}" cy="{cy}" r="5.5" fill="{t["gold"]}" filter="url(#neon-{theme_name})" class="core-pulse"/>
    </g>

    <!-- Left Editorial Hero Typography -->
    <g>
      <rect x="36" y="34" width="256" height="26" rx="13" fill="{t["pill_bg"]}" stroke="{t["pill_border"]}" stroke-width="1"/>
      <circle cx="51" cy="47" r="3.6" fill="{t["gold"]}" filter="url(#neon-{theme_name})" class="dot-blink-0"/>
      <text x="64" y="51" class="mono" font-size="10.5" font-weight="600" letter-spacing="1.4" fill="{t["eyebrow"]}">{esc(EYEBROW)}</text>

      <text x="36" y="106" class="sans" font-size="35" font-weight="800" letter-spacing="-1.0" fill="{t["title_top"]}">{esc(HEADLINE_1)}</text>
      <text x="36" y="146" class="sans" font-size="35" font-weight="800" letter-spacing="-1.0" fill="url(#title-grad-{theme_name})">{esc(HEADLINE_2)}</text>

      <text x="36" y="178" class="sans" font-size="13.5" fill="{t["subtitle"]}">{esc(SUBTITLE_1)}</text>
      <text x="36" y="198" class="sans" font-size="13.5" fill="{t["subtitle"]}">{esc(SUBTITLE_2)}</text>
    </g>

    <!-- Three Glowing Bento Cards -->
{chr(10).join(card_blocks)}

    <!-- Bottom Status Strip -->
    <line x1="36" y1="340" x2="844" y2="340" stroke="{t["divider"]}" stroke-width="1"/>
    <text x="36" y="359" class="mono" font-size="11" fill="{t["footer"]}">{esc(FOOTER_LEFT)}</text>
    <text x="844" y="359" text-anchor="end" class="mono" font-size="11.5" font-weight="600" fill="{t["gold"]}">{esc(FOOTER_LINK)}</text>
  </g>
</svg>
'''


def main() -> None:
    root = Path(__file__).resolve().parent
    assets = root / "assets"
    assets.mkdir(exist_ok=True)
    for theme in ("dark", "light"):
        out = assets / f"hero-{theme}.svg"
        out.write_text(render_svg(theme), encoding="utf-8")
        print(f"wrote {out}")


if __name__ == "__main__":
    main()

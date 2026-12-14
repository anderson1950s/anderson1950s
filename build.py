#!/usr/bin/env python3
"""Generate full bespoke animated cyber-editorial profile assets (dark & light) for github.com/anderson1950s."""

from pathlib import Path

# ==================== Profile Content Config ====================
EYEBROW = "AI-NATIVE SYSTEMS  ·  NANJING"
HEADLINE_1 = "Building systems"
HEADLINE_2 = "that quietly work."
SUBTITLE_1 = "Languages fade in the AI era."
SUBTITLE_2 = "Architecture, taste, and systems endure."

HERO_CARDS = [
    ("01", "AI WORKFLOWS", "Agent Orchestration", "Autonomous dev tooling", "gold"),
    ("02", "NETWORKING", "Zero-Trust Mesh", "Smart routing & edge", "cyan"),
    ("03", "SELF-HOSTING", "Private Cloud & Lab", "NAS, HomeLab & craft", "violet"),
]

FOOTER_LEFT = "macOS · Linux · Tailscale · Cloudflare"
FOOTER_LINK = "blog.julysong.com ↗"

PROJECT_CARDS = [
    {
        "slug": "claudecode-ink-hud",
        "tag": "HARDWARE · AI HUD",
        "title": "claudecode-ink-hud",
        "desc1": "Turns a jailbroken Kindle Paperwhite into a",
        "desc2": "fullscreen e-ink Claude Code usage & cost HUD.",
        "pills": ["Kindle E-Ink", "Claude Code", "TypeScript"],
        "accent": "gold",
        "icon": "hud",
    },
    {
        "slug": "fullpage-shot",
        "tag": "BROWSER · PRODUCTIVITY",
        "title": "fullpage-shot",
        "desc1": "Full-page scrolling screenshots with interactive",
        "desc2": "cropping — export Word / PDF / PNG 100% locally.",
        "pills": ["Chrome MV3", "Local-First", "Export"],
        "accent": "cyan",
        "icon": "shot",
    },
    {
        "slug": "zsh-shift-select",
        "tag": "TERMINAL · DX",
        "title": "zsh-shift-select",
        "desc1": "Bring editor-style Shift+Arrow text selection",
        "desc2": "and automatic clipboard sync right into Zsh.",
        "pills": ["Zsh Plugin", "Ghostty", "Keybindings"],
        "accent": "violet",
        "icon": "zsh",
    },
    {
        "slug": "ssh-lucy",
        "tag": "INFRA · CLI",
        "title": "ssh-lucy",
        "desc1": "Lightweight interactive SSH session launcher",
        "desc2": "for fast, frictionless terminal server access.",
        "pills": ["SSH", "Shell CLI", "DevOps"],
        "accent": "emerald",
        "icon": "ssh",
    },
]
# ================================================================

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
        "title_accent_a": "#fbbf24",
        "title_accent_b": "#f59e0b",
        "title_accent_c": "#38bdf8",
        "subtitle": "#8b9bb4",
        "card_bg": "#0f1520",
        "card_bg_alt": "#131b29",
        "card_border": "#222e42",
        "card_k": "#f1f5f9",
        "card_v": "#8b9bb4",
        "gold": "#f5b841",
        "cyan": "#38bdf8",
        "violet": "#a78bfa",
        "emerald": "#34d399",
        "ring_outer": "#263449",
        "ring_inner": "#334763",
        "wire": "#2a3a52",
        "node_bg": "#0d131f",
        "footer": "#64748b",
        "divider": "#1e293b",
        "scan_opacity": "0.09",
        "glow_opacity": "0.22",
        "tag_bg": "#172030",
        "tag_text": "#cbd5e1",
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
        "title_accent_a": "#b45309",
        "title_accent_b": "#d97706",
        "title_accent_c": "#0284c7",
        "subtitle": "#475569",
        "card_bg": "#ffffff",
        "card_bg_alt": "#f8fafc",
        "card_border": "#cbd5e1",
        "card_k": "#0f172a",
        "card_v": "#475569",
        "gold": "#b45309",
        "cyan": "#0284c7",
        "violet": "#7c3aed",
        "emerald": "#059669",
        "ring_outer": "#cbd5e1",
        "ring_inner": "#94a3b8",
        "wire": "#cbd5e1",
        "node_bg": "#ffffff",
        "footer": "#64748b",
        "divider": "#e2e8f0",
        "scan_opacity": "0.06",
        "glow_opacity": "0.14",
        "tag_bg": "#f1f5f9",
        "tag_text": "#334155",
    },
}


def esc(text: str) -> str:
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def render_hero(theme_name: str) -> str:
    t = THEMES[theme_name]
    card_blocks = []
    for i, (num, title, line1, line2, color_key) in enumerate(HERO_CARDS):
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

    cx, cy = 716, 118
    nodes = [
        (618, 72, "gold"),
        (716, 36, "cyan"),
        (812, 74, "violet"),
        (804, 168, "cyan"),
        (708, 196, "gold"),
        (620, 158, "violet"),
    ]
    mesh_lines = []
    for nx, ny, _ in nodes:
        mesh_lines.append(
            f'    <line x1="{cx}" y1="{cy}" x2="{nx}" y2="{ny}" stroke="{t["wire"]}" stroke-width="1" opacity="0.85"/>'
        )
    for idx in range(len(nodes)):
        x1, y1, _ = nodes[idx]
        x2, y2, _ = nodes[(idx + 1) % len(nodes)]
        mesh_lines.append(
            f'    <line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{t["wire"]}" stroke-width="0.9" stroke-dasharray="3 4" opacity="0.75"/>'
        )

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
    <path id="pkt1-{theme_name}" d="M 618 72 L 716 118 L 812 74 L 716 36 Z"/>
    <path id="pkt2-{theme_name}" d="M 804 168 L 716 118 L 620 158 L 708 196 Z"/>
    <path id="pkt3-{theme_name}" d="M 716 36 L 716 118 L 708 196"/>
  </defs>

  <style>
    .sans {{ font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "Segoe UI", "Inter", Helvetica, Arial, sans-serif; }}
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", monospace; }}
    @keyframes spinCW {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
    @keyframes spinCCW {{ from {{ transform: rotate(360deg); }} to {{ transform: rotate(0deg); }} }}
    @keyframes pulseCore {{ 0%, 100% {{ opacity: 1; transform: scale(1); }} 50% {{ opacity: 0.6; transform: scale(1.18); }} }}
    @keyframes ripple {{ 0% {{ r: 9; opacity: 0.75; }} 100% {{ r: 34; opacity: 0; }} }}
    @keyframes scanSweep {{ 0% {{ transform: translateX(-260px); }} 100% {{ transform: translateX(960px); }} }}
    @keyframes blink {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.3; }} }}
    @keyframes flowDash {{ to {{ stroke-dashoffset: -48; }} }}
    .orbit-outer {{ transform-origin: {cx}px {cy}px; animation: spinCW 28s linear infinite; }}
    .orbit-inner {{ transform-origin: {cx}px {cy}px; animation: spinCCW 18s linear infinite; }}
    .core-pulse {{ transform-origin: {cx}px {cy}px; animation: pulseCore 2.8s ease-in-out infinite; }}
    .core-ripple {{ animation: ripple 3s cubic-bezier(0.2, 0.7, 0.3, 1) infinite; }}
    .core-ripple-delay {{ animation: ripple 3s cubic-bezier(0.2, 0.7, 0.3, 1) 1.5s infinite; }}
    .scanner {{ animation: scanSweep 7s ease-in-out infinite; }}
    .dot-blink-0 {{ animation: blink 2.6s ease-in-out infinite; }}
    .dot-blink-1 {{ animation: blink 2.6s ease-in-out 0.8s infinite; }}
    .dot-blink-2 {{ animation: blink 2.6s ease-in-out 1.6s infinite; }}
    .active-wire {{ stroke-dasharray: 6 10; animation: flowDash 2.4s linear infinite; }}
  </style>

  <rect x="0.5" y="0.5" width="879" height="373" rx="14" fill="url(#bg-{theme_name})" stroke="{t["border"]}" stroke-width="1"/>
  <g clip-path="url(#clip-{theme_name})">
    <rect x="1" y="1" width="878" height="372" fill="url(#grid-{theme_name})"/>
    <rect x="1" y="1" width="878" height="372" fill="url(#glow-gold-{theme_name})"/>
    <rect x="1" y="1" width="878" height="372" fill="url(#glow-cyan-{theme_name})"/>
    <rect x="1" y="1" width="878" height="372" fill="url(#glow-left-{theme_name})"/>
    <rect x="0" y="0" width="220" height="374" fill="url(#scan-grad-{theme_name})" class="scanner"/>
    <rect x="36" y="1" width="540" height="2" fill="url(#top-beam-{theme_name})"/>

    <g fill="none">
      <circle cx="{cx}" cy="{cy}" r="88" stroke="{t["ring_outer"]}" stroke-width="1" stroke-dasharray="14 8 3 8" class="orbit-outer"/>
      <circle cx="{cx}" cy="{cy}" r="58" stroke="{t["ring_inner"]}" stroke-width="1" stroke-dasharray="6 6" class="orbit-inner"/>
      <circle cx="{cx}" cy="{cy}" r="36" stroke="{t["gold"]}" stroke-width="0.7" opacity="0.35"/>
{chr(10).join(mesh_lines)}
      <path d="M 618 72 L 716 118 L 812 74" stroke="{t["gold"]}" stroke-width="1.2" opacity="0.65" class="active-wire"/>
      <path d="M 620 158 L 716 118 L 804 168" stroke="{t["cyan"]}" stroke-width="1.2" opacity="0.65" class="active-wire"/>
{chr(10).join(node_circles)}
      <circle r="3.2" fill="{t["gold"]}" filter="url(#neon-{theme_name})">
        <animateMotion dur="4.2s" repeatCount="indefinite" rotate="auto"><mpath href="#pkt1-{theme_name}"/></animateMotion>
      </circle>
      <circle r="3.0" fill="{t["cyan"]}" filter="url(#neon-{theme_name})">
        <animateMotion dur="5.0s" repeatCount="indefinite" rotate="auto"><mpath href="#pkt2-{theme_name}"/></animateMotion>
      </circle>
      <circle r="2.6" fill="{t["violet"]}" filter="url(#neon-{theme_name})">
        <animateMotion dur="3.4s" repeatCount="indefinite"><mpath href="#pkt3-{theme_name}"/></animateMotion>
      </circle>
      <circle cx="{cx}" cy="{cy}" r="9" stroke="{t["gold"]}" stroke-width="1.2" class="core-ripple"/>
      <circle cx="{cx}" cy="{cy}" r="9" stroke="{t["cyan"]}" stroke-width="1" class="core-ripple-delay"/>
      <circle cx="{cx}" cy="{cy}" r="14" fill="{t["node_bg"]}" stroke="{t["gold"]}" stroke-width="1.5"/>
      <circle cx="{cx}" cy="{cy}" r="5.5" fill="{t["gold"]}" filter="url(#neon-{theme_name})" class="core-pulse"/>
    </g>

    <g>
      <rect x="36" y="34" width="256" height="26" rx="13" fill="{t["pill_bg"]}" stroke="{t["pill_border"]}" stroke-width="1"/>
      <circle cx="51" cy="47" r="3.6" fill="{t["gold"]}" filter="url(#neon-{theme_name})" class="dot-blink-0"/>
      <text x="64" y="51" class="mono" font-size="10.5" font-weight="600" letter-spacing="1.4" fill="{t["eyebrow"]}">{esc(EYEBROW)}</text>
      <text x="36" y="106" class="sans" font-size="35" font-weight="800" letter-spacing="-1.0" fill="{t["title_top"]}">{esc(HEADLINE_1)}</text>
      <text x="36" y="146" class="sans" font-size="35" font-weight="800" letter-spacing="-1.0" fill="url(#title-grad-{theme_name})">{esc(HEADLINE_2)}</text>
      <text x="36" y="178" class="sans" font-size="13.5" fill="{t["subtitle"]}">{esc(SUBTITLE_1)}</text>
      <text x="36" y="198" class="sans" font-size="13.5" fill="{t["subtitle"]}">{esc(SUBTITLE_2)}</text>
    </g>

{chr(10).join(card_blocks)}

    <line x1="36" y1="340" x2="844" y2="340" stroke="{t["divider"]}" stroke-width="1"/>
    <text x="36" y="359" class="mono" font-size="11" fill="{t["footer"]}">{esc(FOOTER_LEFT)}</text>
    <text x="844" y="359" text-anchor="end" class="mono" font-size="11.5" font-weight="600" fill="{t["gold"]}">{esc(FOOTER_LINK)}</text>
  </g>
</svg>
'''


def render_blueprint(theme_name: str) -> str:
    """Module 2: Animated 3-Layer Personal Systems & Zero-Trust Architecture Blueprint."""
    t = THEMES[theme_name]
    layers = [
        (
            28, "LAYER 01", "AI & AGENT CONTROL PLANE", "gold",
            [
                ("Multi-Agent Loops", "Task orchestration & workers"),
                ("Skills & MCP", "Modular domain toolchains"),
                ("Automated Pipelines", "Scheduled audits & syncs"),
            ],
        ),
        (
            148, "LAYER 02", "ZERO-TRUST NETWORK FABRIC", "cyan",
            [
                ("Smart Policy Routing", "Decoupled Surge & DNS rules"),
                ("Private Mesh & DERP", "Tailscale encrypted tunnels"),
                ("Edge Distribution", "Cloudflare Workers, KV & D1"),
            ],
        ),
        (
            268, "LAYER 03", "PERSONAL CLOUD & HARDWARE LAB", "violet",
            [
                ("Hardened NAS", "Firewall-locked private storage"),
                ("Edge Hardware Craft", "Kindle e-ink & Android TV UI"),
                ("Observability", "Global probes & budget guards"),
            ],
        ),
    ]

    layer_svg = []
    for idx, (y, code, title, ckey, boxes) in enumerate(layers):
        acc = t[ckey]
        inner = []
        for b_idx, (b_title, b_sub) in enumerate(boxes):
            bx = 228 + b_idx * 206
            inner.append(f'''    <rect x="{bx}" y="{y + 18}" width="192" height="58" rx="8" fill="{t["card_bg_alt"]}" stroke="{t["card_border"]}" stroke-width="1"/>
    <circle cx="{bx + 14}" cy="{y + 36}" r="2.6" fill="{acc}" class="bp-blink-{(idx + b_idx) % 3}"/>
    <text x="{bx + 24}" y="{y + 40}" class="sans" font-size="12.5" font-weight="600" fill="{t["card_k"]}">{esc(b_title)}</text>
    <text x="{bx + 14}" y="{y + 61}" class="sans" font-size="11" fill="{t["card_v"]}">{esc(b_sub)}</text>''')

        layer_svg.append(f'''  <g>
    <rect x="28" y="{y}" width="824" height="94" rx="12" fill="{t["card_bg"]}" stroke="{t["card_border"]}" stroke-width="1"/>
    <rect x="28.5" y="{y + 14}" width="3" height="66" rx="1.5" fill="{acc}"/>
    <text x="48" y="{y + 34}" class="mono" font-size="10" font-weight="700" letter-spacing="1.4" fill="{acc}">{esc(code)}</text>
    <text x="48" y="{y + 56}" class="sans" font-size="13.5" font-weight="700" fill="{t["card_k"]}">{esc(title.split(" ")[0])} {esc(title.split(" ")[1])}</text>
    <text x="48" y="{y + 74}" class="sans" font-size="11.5" fill="{t["card_v"]}">{esc(" ".join(title.split(" ")[2:]))}</text>
{chr(10).join(inner)}
  </g>''')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 390" width="880" height="390" role="img" aria-label="Systems Architecture Blueprint ({theme_name})">
  <defs>
    <linearGradient id="bp-bg-{theme_name}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{t["bg0"]}"/>
      <stop offset="100%" stop-color="{t["bg2"]}"/>
    </linearGradient>
    <pattern id="bp-grid-{theme_name}" x="0" y="0" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="0.8" fill="{t["grid"]}" opacity="0.85"/>
    </pattern>
    <filter id="bp-glow-{theme_name}" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="2.2" result="blur"/>
      <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <!-- Vertical data bus paths connecting Layer 1 -> Layer 2 -> Layer 3 -->
    <path id="bus-1-{theme_name}" d="M 324 122 L 324 148 M 324 242 L 324 268"/>
    <path id="bus-down-a-{theme_name}" d="M 324 104 L 324 286"/>
    <path id="bus-down-b-{theme_name}" d="M 530 104 L 530 286"/>
    <path id="bus-up-c-{theme_name}" d="M 736 286 L 736 104"/>
  </defs>

  <style>
    .sans {{ font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "Segoe UI", "Inter", Helvetica, Arial, sans-serif; }}
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", monospace; }}
    @keyframes bpBlink {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.3; }} }}
    @keyframes bpDash {{ to {{ stroke-dashoffset: -24; }} }}
    .bp-blink-0 {{ animation: bpBlink 2.4s ease-in-out infinite; }}
    .bp-blink-1 {{ animation: bpBlink 2.4s ease-in-out 0.8s infinite; }}
    .bp-blink-2 {{ animation: bpBlink 2.4s ease-in-out 1.6s infinite; }}
    .bp-bus {{ stroke-dasharray: 4 4; animation: bpDash 1.4s linear infinite; }}
    .bp-bus-rev {{ stroke-dasharray: 4 4; animation: bpDash 1.4s linear infinite reverse; }}
  </style>

  <rect x="0.5" y="0.5" width="879" height="389" rx="14" fill="url(#bp-bg-{theme_name})" stroke="{t["border"]}" stroke-width="1"/>
  <rect x="1" y="1" width="878" height="388" rx="13.5" fill="url(#bp-grid-{theme_name})"/>

  <!-- Animated vertical conduits between layers -->
  <g fill="none">
    <line x1="324" y1="122" x2="324" y2="148" stroke="{t["gold"]}" stroke-width="1.5" class="bp-bus"/>
    <line x1="530" y1="122" x2="530" y2="148" stroke="{t["cyan"]}" stroke-width="1.5" class="bp-bus"/>
    <line x1="736" y1="122" x2="736" y2="148" stroke="{t["emerald"]}" stroke-width="1.5" class="bp-bus-rev"/>

    <line x1="324" y1="242" x2="324" y2="268" stroke="{t["cyan"]}" stroke-width="1.5" class="bp-bus"/>
    <line x1="530" y1="242" x2="530" y2="268" stroke="{t["violet"]}" stroke-width="1.5" class="bp-bus"/>
    <line x1="736" y1="242" x2="736" y2="268" stroke="{t["emerald"]}" stroke-width="1.5" class="bp-bus-rev"/>
  </g>

  <!-- Three Architecture Layers -->
{chr(10).join(layer_svg)}

  <!-- Glowing telemetry packets traveling across conduits -->
  <circle r="3" fill="{t["gold"]}" filter="url(#bp-glow-{theme_name})">
    <animateMotion dur="2.8s" repeatCount="indefinite" path="M 324 122 L 324 148"/>
  </circle>
  <circle r="3" fill="{t["cyan"]}" filter="url(#bp-glow-{theme_name})">
    <animateMotion dur="2.8s" begin="0.9s" repeatCount="indefinite" path="M 530 122 L 530 148"/>
  </circle>
  <circle r="3" fill="{t["violet"]}" filter="url(#bp-glow-{theme_name})">
    <animateMotion dur="2.8s" begin="0.4s" repeatCount="indefinite" path="M 530 242 L 530 268"/>
  </circle>
  <circle r="3" fill="{t["emerald"]}" filter="url(#bp-glow-{theme_name})">
    <animateMotion dur="2.6s" repeatCount="indefinite" path="M 736 268 L 736 242"/>
  </circle>
  <circle r="3" fill="{t["emerald"]}" filter="url(#bp-glow-{theme_name})">
    <animateMotion dur="2.6s" begin="1.1s" repeatCount="indefinite" path="M 736 148 L 736 122"/>
  </circle>
</svg>
'''


def render_project_card(proj: dict, theme_name: str) -> str:
    """Module 3: High-craft clickable project showcase card (430x172)."""
    t = THEMES[theme_name]
    acc = t[proj["accent"]]
    slug = proj["slug"]

    # Mini vector icon per project (top-right corner)
    icon_paths = {
        "hud": f'<rect x="372" y="22" width="32" height="38" rx="4" fill="none" stroke="{acc}" stroke-width="1.5"/>'
               f'<line x1="378" y1="31" x2="398" y2="31" stroke="{acc}" stroke-width="1.4"/>'
               f'<rect x="378" y="37" width="9" height="14" rx="1.5" fill="{acc}" opacity="0.35"/>'
               f'<rect x="390" y="42" width="8" height="9" rx="1.5" fill="{acc}" opacity="0.8"/>',
        "shot": f'<rect x="368" y="24" width="36" height="28" rx="4" fill="none" stroke="{acc}" stroke-width="1.5"/>'
                f'<path d="M 374 33 L 374 30 L 378 30 M 398 30 L 398 33 M 398 44 L 398 46 L 394 46 M 374 44 L 374 46 L 378 46" fill="none" stroke="{acc}" stroke-width="1.5"/>'
                f'<circle cx="386" cy="38" r="4" fill="{acc}" opacity="0.75"/>',
        "zsh": f'<rect x="368" y="24" width="36" height="28" rx="4" fill="none" stroke="{acc}" stroke-width="1.5"/>'
               f'<path d="M 375 34 L 381 38 L 375 42" fill="none" stroke="{acc}" stroke-width="1.6" stroke-linecap="round"/>'
               f'<rect x="385" y="34" width="12" height="8" rx="1.5" fill="{acc}" opacity="0.45"/>',
        "ssh": f'<circle cx="376" cy="38" r="5" fill="none" stroke="{acc}" stroke-width="1.5"/>'
               f'<circle cx="398" cy="30" r="4" fill="none" stroke="{acc}" stroke-width="1.5"/>'
               f'<circle cx="398" cy="46" r="4" fill="none" stroke="{acc}" stroke-width="1.5"/>'
               f'<line x1="381" y1="36" x2="394" y2="31" stroke="{acc}" stroke-width="1.3"/>'
               f'<line x1="381" y1="40" x2="394" y2="45" stroke="{acc}" stroke-width="1.3"/>',
    }

    # Pills
    pill_nodes = []
    px = 22
    for pill in proj["pills"]:
        pw = len(pill) * 6.8 + 18
        pill_nodes.append(
            f'  <rect x="{px:.0f}" y="128" width="{pw:.0f}" height="22" rx="6" fill="{t["tag_bg"]}" stroke="{t["card_border"]}" stroke-width="0.9"/>\n'
            f'  <text x="{px + pw/2:.1f}" y="142.5" text-anchor="middle" class="mono" font-size="10" fill="{t["tag_text"]}">{esc(pill)}</text>'
        )
        px += pw + 8

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 430 172" width="430" height="172" role="img" aria-label="{esc(proj["title"])} ({theme_name})">
  <defs>
    <linearGradient id="cbg-{slug}-{theme_name}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{t["bg1"]}"/>
      <stop offset="100%" stop-color="{t["bg2"]}"/>
    </linearGradient>
    <radialGradient id="cglow-{slug}-{theme_name}" cx="92%" cy="18%" r="45%">
      <stop offset="0%" stop-color="{acc}" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="{acc}" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <style>
    .sans {{ font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "Segoe UI", "Inter", Helvetica, Arial, sans-serif; }}
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", monospace; }}
  </style>

  <rect x="0.5" y="0.5" width="429" height="171" rx="12" fill="url(#cbg-{slug}-{theme_name})" stroke="{t["card_border"]}" stroke-width="1"/>
  <rect x="1" y="1" width="428" height="170" rx="11.5" fill="url(#cglow-{slug}-{theme_name})"/>
  <rect x="22" y="1" width="110" height="2" rx="1" fill="{acc}" opacity="0.95"/>

  <text x="22" y="30" class="mono" font-size="10" font-weight="700" letter-spacing="1.3" fill="{acc}">{esc(proj["tag"])}</text>
  <text x="22" y="60" class="sans" font-size="19" font-weight="700" letter-spacing="-0.3" fill="{t["card_k"]}">{esc(proj["title"])}</text>
  <text x="22" y="87" class="sans" font-size="12.5" fill="{t["card_v"]}">{esc(proj["desc1"])}</text>
  <text x="22" y="106" class="sans" font-size="12.5" fill="{t["card_v"]}">{esc(proj["desc2"])}</text>

  {icon_paths[proj["icon"]]}

{chr(10).join(pill_nodes)}
  <text x="406" y="143" text-anchor="end" class="mono" font-size="11.5" font-weight="600" fill="{acc}">↗</text>
</svg>
'''


def main() -> None:
    root = Path(__file__).resolve().parent
    assets = root / "assets"
    cards_dir = assets / "cards"
    cards_dir.mkdir(parents=True, exist_ok=True)

    for theme in ("dark", "light"):
        (assets / f"hero-{theme}.svg").write_text(render_hero(theme), encoding="utf-8")
        (assets / f"blueprint-{theme}.svg").write_text(render_blueprint(theme), encoding="utf-8")
        for proj in PROJECT_CARDS:
            (cards_dir / f'{proj["slug"]}-{theme}.svg').write_text(
                render_project_card(proj, theme), encoding="utf-8"
            )
    print("Generated hero, blueprint, and 4 project cards (dark & light).")


if __name__ == "__main__":
    main()

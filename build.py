#!/usr/bin/env python3
"""Generate dark & light terminal profile SVGs for github.com/anderson1950s."""

from pathlib import Path

# ---- Edit your profile content here, then run `python3 build.py` ----
PROMPT_TITLE = "zsh — anderson@nanjing"
HEADER_USER = "anderson@nanjing"

ASCII_LOGO = [
    "        /\\",
    "       /  \\",
    "      / /\\ \\",
    "     / /  \\ \\",
    "    / /____\\ \\",
    "   / /______\\ \\",
    "  / /        \\ \\",
    " /_/          \\_\\",
]

BADGE_TAGLINE = "AI-NATIVE · SYSTEMS"
STATUS_TEXT = "status: building"

INFO_ROWS = [
    ("Role", "AI-Native Builder · Systems & Infra"),
    ("Focus", "AI Workflows, Networking, Self-Hosting"),
    ("Playground", "Zero-Trust Mesh, HomeLab, Edge Workers"),
    ("Environment", "macOS · Linux · Tailscale · Cloudflare"),
]

PHILOSOPHY_LINES = [
    '"Languages fade in the AI era.',
    ' Architecture, taste, and systems endure."',
]

LINK_ROWS = [
    ("Blog", "https://blog.julysong.com"),
]
# ---------------------------------------------------------------------

THEMES = {
    "dark": {
        "bg": "#161b22",
        "border": "#30363d",
        "divider": "#21262d",
        "title": "#6e7681",
        "user": "#e6edf3",
        "rule": "#3b434b",
        "key": "#ffa657",
        "dots": "#484f58",
        "val": "#e6edf3",
        "val_sub": "#c9d1d9",
        "section": "#8b949e",
        "quote": "#79c0ff",
        "link": "#58a6ff",
        "tagline": "#8b949e",
        "status": "#3fb950",
        "ascii": [
            "#79c0ff", "#79c0ff",
            "#58a6ff", "#58a6ff",
            "#388bfd", "#388bfd",
            "#1f6feb", "#1f6feb",
        ],
        "palette": ["#30363d", "#f78166", "#3fb950", "#d29922", "#58a6ff", "#bc8cff", "#39c5cf"],
    },
    "light": {
        "bg": "#f6f8fa",
        "border": "#d0d7de",
        "divider": "#d8dee4",
        "title": "#656d76",
        "user": "#1f2328",
        "rule": "#c5ccd4",
        "key": "#bc4c00",
        "dots": "#afb8c1",
        "val": "#1f2328",
        "val_sub": "#32383f",
        "section": "#57606a",
        "quote": "#0969da",
        "link": "#0969da",
        "tagline": "#57606a",
        "status": "#1a7f37",
        "ascii": [
            "#0969da", "#0969da",
            "#0550ae", "#0550ae",
            "#033d8b", "#033d8b",
            "#0a3069", "#0a3069",
        ],
        "palette": ["#d0d7de", "#cf222e", "#1a7f37", "#9a6700", "#0969da", "#8250df", "#1b7c83"],
    },
}


def esc(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace(" ", "&#160;")
    )


def render_svg(theme_name: str) -> str:
    t = THEMES[theme_name]

    ascii_nodes = []
    # Position every non-space run explicitly by column so alignment is 100% identical across all SVG engines
    char_w = 8.2
    for i, line in enumerate(ASCII_LOGO):
        y = 92 + i * 20
        col_hex = t["ascii"][i]
        idx = 0
        while idx < len(line):
            if line[idx] == " ":
                idx += 1
                continue
            start = idx
            while idx < len(line) and line[idx] != " ":
                idx += 1
            chunk = line[start:idx]
            x = 64 + start * char_w
            ascii_nodes.append(
                f'    <text x="{x:.1f}" y="{y}" fill="{col_hex}">{esc(chunk)}</text>'
            )

    palette_nodes = []
    for i, col in enumerate(t["palette"]):
        x = 64 + i * 20
        palette_nodes.append(f'    <rect x="{x}" y="334" width="14" height="9" rx="2" fill="{col}"/>')

    # Right column rows: fixed value x=426 so values align vertically across every platform/font
    info_nodes = []
    for idx, (k, v) in enumerate(INFO_ROWS):
        y = 116 + idx * 26
        val_col = t["val"] if idx == 0 else t["val_sub"]
        dot_x = 304 + len(k) * 8.2 + 8
        dot_w = max(16, 418 - dot_x)
        dot_cnt = max(2, int(dot_w // 8.2))
        info_nodes.append(
            f'    <text x="304" y="{y}" fill="{t["key"]}">{esc(k)}</text>\n'
            f'    <text x="{dot_x:.1f}" y="{y}" fill="{t["dots"]}">{"." * dot_cnt}</text>\n'
            f'    <text x="426" y="{y}" fill="{val_col}">{esc(v)}</text>'
        )

    link_nodes = []
    for idx, (k, v) in enumerate(LINK_ROWS):
        y = 346 + idx * 24
        dot_x = 304 + len(k) * 8.2 + 8
        dot_w = max(16, 418 - dot_x)
        dot_cnt = max(2, int(dot_w // 8.2))
        link_nodes.append(
            f'    <text x="304" y="{y}" fill="{t["key"]}">{esc(k)}</text>\n'
            f'    <text x="{dot_x:.1f}" y="{y}" fill="{t["dots"]}">{"." * dot_cnt}</text>\n'
            f'    <text x="426" y="{y}" fill="{t["link"]}">{esc(v)}</text>'
        )

    quote_nodes = []
    for idx, line in enumerate(PHILOSOPHY_LINES):
        y = 260 + idx * 22
        quote_nodes.append(f'    <text x="304" y="{y}" fill="{t["quote"]}">{esc(line)}</text>')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 390" width="860" height="390" role="img" aria-label="Anderson terminal profile card ({theme_name})">
  <style>
    .mono {{
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", "Courier New", monospace;
    }}
    @keyframes pulse {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.35; }}
    }}
    .status-dot {{
      animation: pulse 2.6s ease-in-out infinite;
    }}
  </style>

  <rect x="0.5" y="0.5" width="859" height="389" rx="10" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1"/>

  <!-- Window controls -->
  <circle cx="24" cy="22" r="5" fill="#ff5f56" opacity="0.88"/>
  <circle cx="42" cy="22" r="5" fill="#ffbd2e" opacity="0.88"/>
  <circle cx="60" cy="22" r="5" fill="#27c93f" opacity="0.88"/>
  <text x="430" y="26" text-anchor="middle" fill="{t["title"]}" class="mono" font-size="12">{esc(PROMPT_TITLE)}</text>
  <line x1="1" y1="42" x2="859" y2="42" stroke="{t["divider"]}" stroke-width="1"/>

  <!-- Left panel: ASCII emblem + status + palette -->
  <g class="mono" font-size="13.5">
{chr(10).join(ascii_nodes)}
    <line x1="64" y1="258" x2="216" y2="258" stroke="{t["rule"]}" stroke-width="1"/>
    <text x="64" y="286" fill="{t["tagline"]}" font-size="12">{esc(BADGE_TAGLINE)}</text>
    <circle cx="69" cy="306" r="3.6" fill="{t["status"]}" class="status-dot"/>
    <text x="80" y="310" fill="{t["status"]}" font-size="12">{esc(STATUS_TEXT)}</text>
{chr(10).join(palette_nodes)}
  </g>

  <!-- Right panel: Neofetch-inspired profile -->
  <g class="mono" font-size="13.5">
    <text x="304" y="84" fill="{t["user"]}" font-weight="700">{esc(HEADER_USER)}</text>
    <line x1="446" y1="80" x2="824" y2="80" stroke="{t["rule"]}" stroke-width="1"/>

{chr(10).join(info_nodes)}

    <text x="304" y="230" fill="{t["section"]}" font-weight="600">—&#160;Philosophy</text>
    <line x1="414" y1="226" x2="824" y2="226" stroke="{t["rule"]}" stroke-width="1"/>
{chr(10).join(quote_nodes)}

    <text x="304" y="318" fill="{t["section"]}" font-weight="600">—&#160;Links</text>
    <line x1="374" y1="314" x2="824" y2="314" stroke="{t["rule"]}" stroke-width="1"/>
{chr(10).join(link_nodes)}
  </g>
</svg>
'''


def main() -> None:
    root = Path(__file__).resolve().parent
    assets = root / "assets"
    assets.mkdir(exist_ok=True)
    for theme in ("dark", "light"):
        out = assets / f"terminal-{theme}.svg"
        out.write_text(render_svg(theme), encoding="utf-8")
        print(f"wrote {out}")


if __name__ == "__main__":
    main()

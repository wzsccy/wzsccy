import os

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(REPO_ROOT, "assets", "badges")

BADGES = [
    {
        "filename": "github.svg",
        "width": 152,
        "height": 50,
        "tag": "GITHUB",
        "value": "@wzsccy",
        "sweep_begin": "0.0s",
        "pulse_begin": "0.0s",
        "show_dot": True,
        "extra_svg": "",
        "icon": """
          <!-- GitHub Octocat -->
          <path d="M12 2.2C6.48 2.2 2 6.68 2 12.2c0 4.42 2.87 8.17 6.84 9.5.5.09.68-.22.68-.48 0-.24-.01-.87-.01-1.7-2.78.6-3.37-1.34-3.37-1.34-.45-1.15-1.11-1.46-1.11-1.46-.91-.62.07-.61.07-.61 1 .07 1.53 1.03 1.53 1.03.89 1.53 2.34 1.09 2.91.83.09-.65.35-1.09.63-1.34-2.22-.25-4.55-1.11-4.55-4.94 0-1.09.39-1.98 1.03-2.68-.1-.25-.45-1.27.1-2.65 0 0 .84-.27 2.75 1.02a9.56 9.56 0 0 1 5 0c1.91-1.29 2.75-1.02 2.75-1.02.55 1.38.2 2.4.1 2.65.64.7 1.03 1.59 1.03 2.68 0 3.84-2.34 4.68-4.57 4.93.36.31.68.92.68 1.85 0 1.34-.01 2.42-.01 2.75 0 .27.18.58.69.48A10.01 10.01 0 0 0 22 12.2c0-5.52-4.48-10-10-10z" fill="#d0d7de" />
        """,
    },
    {
        "filename": "email.svg",
        "width": 224,
        "height": 50,
        "tag": "EMAIL",
        "value": "scm25253@gmail.com",
        "sweep_begin": "0.9s",
        "pulse_begin": "0.6s",
        "show_dot": False,
        "extra_svg": "",
        "icon": """
          <!-- Mail Envelope -->
          <rect x="2.5" y="4.5" width="19" height="15" rx="2.2" fill="none" stroke="#d0d7de" stroke-width="1.75" />
          <path d="M3.5 6.4 L12 13.0 L20.5 6.4" fill="none" stroke="#d0d7de" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" />
        """,
    },
    {
        "filename": "portfolio.svg",
        "width": 186,
        "height": 50,
        "tag": "PORTFOLIO",
        "value": "Personal Web",
        "sweep_begin": "1.8s",
        "pulse_begin": "1.2s",
        "show_dot": False,
        "extra_svg": """
  <!-- Subtle external-link arrow -->
  <g transform="translate(158, 26.5)" stroke="#4ade80" stroke-width="1.45" stroke-linecap="round" stroke-linejoin="round" fill="none" opacity="0.72">
    <path d="M1 7.5 L7.5 1" />
    <path d="M3 1 H7.5 V5.5" />
  </g>""",
        "icon": """
          <!-- Minimal Globe -->
          <circle cx="12" cy="12" r="9.0" fill="none" stroke="#d0d7de" stroke-width="1.65" />
          <ellipse cx="12" cy="12" rx="4.1" ry="9.0" fill="none" stroke="#d0d7de" stroke-width="1.35" />
          <line x1="3.3" y1="9" x2="20.7" y2="9" stroke="#d0d7de" stroke-width="1.25" />
          <line x1="3.3" y1="15" x2="20.7" y2="15" stroke="#d0d7de" stroke-width="1.25" />
        """,
    },
    {
        "filename": "location.svg",
        "width": 176,
        "height": 50,
        "tag": "LOCATION",
        "value": "Hefei, China",
        "sweep_begin": "2.7s",
        "pulse_begin": "1.8s",
        "show_dot": True,
        "extra_svg": "",
        "icon": """
          <!-- Minimal Location Pin -->
          <path d="M12 2.5 C8.0 2.5 5.0 5.5 5.0 9.4 C5.0 14.6 12 21.4 12 21.4 C12 21.4 19.0 14.6 19.0 9.4 C19.0 5.5 16.0 2.5 12 2.5 Z" fill="none" stroke="#d0d7de" stroke-width="1.7" stroke-linejoin="round" />
          <circle cx="12" cy="9.4" r="2.3" fill="#4ade80" opacity="0.9" />
        """,
    },
]


def render_badge(cfg: dict) -> str:
    w = cfg["width"]
    h = cfg["height"]
    tag = cfg["tag"]
    value = cfg["value"]
    sweep_begin = cfg["sweep_begin"]
    pulse_begin = cfg["pulse_begin"]
    show_dot = cfg.get("show_dot", False)
    extra_svg = cfg.get("extra_svg", "")
    icon_svg = cfg["icon"]

    uid = cfg["filename"].replace(".svg", "")

    # Sleek architectural card geometry
    r = 9
    icon_x = 10
    icon_y = 9
    icon_size = 32
    text_x = 52

    # Gliding top edge light beam
    beam_w = 52
    beam_from = -beam_w - 20
    beam_to = w + 20

    # Whisper-soft diagonal glass reflection
    sheen_from = -70
    sheen_to = w + 70

    dot_svg = ""
    if show_dot:
        dot_x = w - 12
        dot_y = 12
        dot_svg = f'''
  <!-- Subtle breathing status dot -->
  <circle cx="{dot_x}" cy="{dot_y}" r="2.0" fill="#4ade80" opacity="0.22">
    <animate attributeName="r" values="2.0;4.8;2.0" dur="3.6s" begin="{pulse_begin}" repeatCount="indefinite" />
    <animate attributeName="opacity" values="0.32;0;0.32" dur="3.6s" begin="{pulse_begin}" repeatCount="indefinite" />
  </circle>
  <circle cx="{dot_x}" cy="{dot_y}" r="1.8" fill="#4ade80" opacity="0.82">
    <animate attributeName="opacity" values="0.88;0.38;0.88" dur="3.6s" begin="{pulse_begin}" repeatCount="indefinite" />
  </circle>'''

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{tag} {value}">
  <defs>
    <!-- Obsidian glass surface -->
    <linearGradient id="{uid}-bg" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#131920" />
      <stop offset="100%" stop-color="#0b0f14" />
    </linearGradient>

    <!-- Subtle metallic hairline border -->
    <linearGradient id="{uid}-border" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#30363d" stop-opacity="0.95" />
      <stop offset="100%" stop-color="#1c2128" stop-opacity="0.95" />
    </linearGradient>

    <!-- Top-edge gliding phosphor pulse -->
    <linearGradient id="{uid}-edge-beam" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#4ade80" stop-opacity="0" />
      <stop offset="50%" stop-color="#4ade80" stop-opacity="0.72" />
      <stop offset="100%" stop-color="#4ade80" stop-opacity="0" />
    </linearGradient>

    <!-- Whisper-soft glass sheen -->
    <linearGradient id="{uid}-sheen" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0" />
      <stop offset="50%" stop-color="#86efac" stop-opacity="0.055" />
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0" />
    </linearGradient>

    <!-- Subtle icon bay recessed tint -->
    <linearGradient id="{uid}-icon-bg" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#171e26" />
      <stop offset="100%" stop-color="#0e1319" />
    </linearGradient>

    <!-- Ultra-faint CRT micro-scanlines -->
    <pattern id="{uid}-scan" width="4" height="3" patternUnits="userSpaceOnUse">
      <line x1="0" y1="0" x2="4" y2="0" stroke="#000000" stroke-width="1" stroke-opacity="0.14" />
    </pattern>

    <clipPath id="{uid}-clip">
      <rect x="1" y="1" width="{w-2}" height="{h-2}" rx="{r-0.5}" />
    </clipPath>
  </defs>

  <!-- Main obsidian glass card -->
  <rect x="0.75" y="0.75" width="{w-1.5}" height="{h-1.5}" rx="{r}" fill="url(#{uid}-bg)" stroke="url(#{uid}-border)" stroke-width="1" />

  <!-- Clipped interior details -->
  <g clip-path="url(#{uid}-clip)">
    <!-- Subtle scanline texture -->
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#{uid}-scan)" />

    <!-- Top inner specular hairline -->
    <line x1="{r}" y1="1.25" x2="{w-r}" y2="1.25" stroke="#ffffff" stroke-opacity="0.07" stroke-width="1" />

    <!-- Gliding phosphor light pulse along top edge -->
    <rect x="{beam_from}" y="0.75" width="{beam_w}" height="1.5" fill="url(#{uid}-edge-beam)">
      <animate attributeName="x" values="{beam_from};{beam_to};{beam_to}" keyTimes="0;0.34;1" dur="6.4s" begin="{sweep_begin}" repeatCount="indefinite" />
    </rect>

    <!-- Whisper-soft glass reflection sweep -->
    <rect x="{sheen_from}" y="-8" width="46" height="{h+16}" fill="url(#{uid}-sheen)" transform="skewX(-20)">
      <animate attributeName="x" values="{sheen_from};{sheen_to};{sheen_to}" keyTimes="0;0.34;1" dur="6.4s" begin="{sweep_begin}" repeatCount="indefinite" />
    </rect>
  </g>

  <!-- Left recessed icon bay -->
  <rect x="{icon_x}" y="{icon_y}" width="{icon_size}" height="{icon_size}" rx="7" fill="url(#{uid}-icon-bg)" stroke="#262c34" stroke-width="0.9" />
  <g transform="translate({icon_x + 6.5}, {icon_y + 6.5}) scale(0.79)">
    {icon_svg}
  </g>{dot_svg}

  <!-- Muted terminal prompt + tag -->
  <text x="{text_x}" y="20" font-family="'JetBrains Mono','Fira Code','Cascadia Code','SFMono-Regular',Consolas,'Liberation Mono',Menlo,monospace" font-size="8.8" font-weight="600" letter-spacing="1.2"><tspan fill="#4ade80" opacity="0.75">› </tspan><tspan fill="#7d8590">{tag}</tspan></text>

  <!-- Crisp off-white value -->
  <text x="{text_x}" y="36.5" fill="#e6edf3" font-family="'JetBrains Mono','Fira Code','Cascadia Code','SFMono-Regular',Consolas,'Liberation Mono',Menlo,monospace" font-size="12.6" font-weight="600" letter-spacing="0.1">{value}</text>{extra_svg}
</svg>
'''


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    for cfg in BADGES:
        svg_text = render_badge(cfg)
        out_path = os.path.join(OUT_DIR, cfg["filename"])
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(svg_text)
        print(f"Generated: {out_path} ({cfg['width']}x{cfg['height']})")


if __name__ == "__main__":
    main()

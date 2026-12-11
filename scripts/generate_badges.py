import os

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(REPO_ROOT, "assets", "badges")

BADGES = [
    {
        "filename": "github.svg",
        "width": 158,
        "height": 58,
        "tag": "01 // GITHUB",
        "value": "@wzsccy",
        "accent": "#4ade80",
        "accent_dim": "#166534",
        "accent_bright": "#bbf7d0",
        "bg_top": "#091810",
        "bg_bot": "#050b08",
        "sweep_begin": "0.0s",
        "pulse_begin": "0.0s",
        "extra_svg": "",
        "icon": """
          <!-- GitHub Octocat -->
          <path d="M12 2.2C6.48 2.2 2 6.68 2 12.2c0 4.42 2.87 8.17 6.84 9.5.5.09.68-.22.68-.48 0-.24-.01-.87-.01-1.7-2.78.6-3.37-1.34-3.37-1.34-.45-1.15-1.11-1.46-1.11-1.46-.91-.62.07-.61.07-.61 1 .07 1.53 1.03 1.53 1.03.89 1.53 2.34 1.09 2.91.83.09-.65.35-1.09.63-1.34-2.22-.25-4.55-1.11-4.55-4.94 0-1.09.39-1.98 1.03-2.68-.1-.25-.45-1.27.1-2.65 0 0 .84-.27 2.75 1.02a9.56 9.56 0 0 1 5 0c1.91-1.29 2.75-1.02 2.75-1.02.55 1.38.2 2.4.1 2.65.64.7 1.03 1.59 1.03 2.68 0 3.84-2.34 4.68-4.57 4.93.36.31.68.92.68 1.85 0 1.34-.01 2.42-.01 2.75 0 .27.18.58.69.48A10.01 10.01 0 0 0 22 12.2c0-5.52-4.48-10-10-10z" fill="{accent}" />
        """,
    },
    {
        "filename": "email.svg",
        "width": 236,
        "height": 58,
        "tag": "02 // EMAIL",
        "value": "scm25253@gmail.com",
        "accent": "#2dd4bf",
        "accent_dim": "#115e59",
        "accent_bright": "#ccfbf1",
        "bg_top": "#081918",
        "bg_bot": "#050b0b",
        "sweep_begin": "0.65s",
        "pulse_begin": "0.4s",
        "extra_svg": "",
        "icon": """
          <!-- Mail Envelope -->
          <rect x="2.5" y="4.5" width="19" height="15" rx="2.2" fill="none" stroke="{accent}" stroke-width="1.9" />
          <path d="M3.5 6.2 L12 13.1 L20.5 6.2" fill="none" stroke="{accent}" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" />
          <path d="M3.8 18.2 L9.2 12.8 M20.2 18.2 L14.8 12.8" fill="none" stroke="{accent}" stroke-width="1.4" stroke-linecap="round" opacity="0.55" />
        """,
    },
    {
        "filename": "portfolio.svg",
        "width": 196,
        "height": 58,
        "tag": "03 // PORTFOLIO",
        "value": "Personal Web",
        "accent": "#38bdf8",
        "accent_dim": "#075985",
        "accent_bright": "#e0f2fe",
        "bg_top": "#071722",
        "bg_bot": "#050a0f",
        "sweep_begin": "1.3s",
        "pulse_begin": "0.8s",
        "extra_svg": """
  <!-- Crisp vector external-link arrow -->
  <g transform="translate(166, 31)" stroke="#38bdf8" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" fill="none" opacity="0.92">
    <path d="M1 9 L9 1" />
    <path d="M3.5 1 H9 V6.5" />
  </g>""",
        "icon": """
          <!-- Cyber Globe -->
          <circle cx="12" cy="12" r="9.2" fill="none" stroke="{accent}" stroke-width="1.8" />
          <ellipse cx="12" cy="12" rx="4.3" ry="9.2" fill="none" stroke="{accent}" stroke-width="1.5" />
          <line x1="3.1" y1="9" x2="20.9" y2="9" stroke="{accent}" stroke-width="1.4" />
          <line x1="3.1" y1="15" x2="20.9" y2="15" stroke="{accent}" stroke-width="1.4" />
        """,
    },
    {
        "filename": "location.svg",
        "width": 186,
        "height": 58,
        "tag": "04 // LOCATION",
        "value": "Hefei, China",
        "accent": "#a3e635",
        "accent_dim": "#3f6212",
        "accent_bright": "#ecfccb",
        "bg_top": "#101a08",
        "bg_bot": "#070b05",
        "sweep_begin": "1.95s",
        "pulse_begin": "1.2s",
        "extra_svg": "",
        "icon": """
          <!-- Radar Location Pin -->
          <path d="M12 2.4 C7.9 2.4 4.8 5.5 4.8 9.5 C4.8 14.8 12 21.6 12 21.6 C12 21.6 19.2 14.8 19.2 9.5 C19.2 5.5 16.1 2.4 12 2.4 Z" fill="none" stroke="{accent}" stroke-width="1.85" stroke-linejoin="round" />
          <circle cx="12" cy="9.4" r="2.7" fill="{accent}" />
        """,
    },
]


def render_badge(cfg: dict) -> str:
    w = cfg["width"]
    h = cfg["height"]
    accent = cfg["accent"]
    accent_dim = cfg["accent_dim"]
    accent_bright = cfg["accent_bright"]
    bg_top = cfg["bg_top"]
    bg_bot = cfg["bg_bot"]
    tag = cfg["tag"]
    value = cfg["value"]
    sweep_begin = cfg["sweep_begin"]
    pulse_begin = cfg["pulse_begin"]
    extra_svg = cfg.get("extra_svg", "")
    icon_svg = cfg["icon"].format(accent=accent)

    # Outer chamfered polygon (1px inset for crisp stroke)
    c = 9  # chamfer size
    poly_points = f"{c+1},1 {w-1},1 {w-1},{h-c-1} {w-c-1},{h-1} 1,{h-1} 1,{c+1}"
    # Inner clip polygon
    clip_points = f"{c+2},2 {w-2},2 {w-2},{h-c-2} {w-c-2},{h-2} 2,{h-2} 2,{c+2}"

    # Icon bay position
    icon_x = 12
    icon_y = 11
    icon_size = 36

    # Text x position
    text_x = 58
    # LED x position
    led_x = w - 13
    led_y = 13

    # Sweep bar animation coordinates
    sweep_from = -80
    sweep_to = w + 80

    # Unique prefix so multiple SVGs never collide if inlined
    uid = cfg["filename"].replace(".svg", "")

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{tag} {value}">
  <defs>
    <linearGradient id="{uid}-bg" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{bg_top}" />
      <stop offset="100%" stop-color="{bg_bot}" />
    </linearGradient>

    <linearGradient id="{uid}-border" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.95" />
      <stop offset="45%" stop-color="{accent_dim}" stop-opacity="0.7" />
      <stop offset="100%" stop-color="{accent}" stop-opacity="0.85" />
    </linearGradient>

    <linearGradient id="{uid}-sweep" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0" />
      <stop offset="50%" stop-color="{accent_bright}" stop-opacity="0.18" />
      <stop offset="100%" stop-color="{accent}" stop-opacity="0" />
    </linearGradient>

    <radialGradient id="{uid}-icon-glow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.22" />
      <stop offset="100%" stop-color="{accent}" stop-opacity="0" />
    </radialGradient>

    <pattern id="{uid}-scanlines" width="4" height="3" patternUnits="userSpaceOnUse">
      <line x1="0" y1="0" x2="4" y2="0" stroke="#000000" stroke-width="1" stroke-opacity="0.32" />
    </pattern>

    <filter id="{uid}-glow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="1.8" result="blur" />
      <feMerge>
        <feMergeNode in="blur" />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>

    <clipPath id="{uid}-clip">
      <polygon points="{clip_points}" />
    </clipPath>
  </defs>

  <!-- Main chamfered HUD chassis -->
  <polygon points="{poly_points}" fill="url(#{uid}-bg)" stroke="url(#{uid}-border)" stroke-width="1.25" />

  <!-- Subtle inner grid / scanlines & sweep beam -->
  <g clip-path="url(#{uid}-clip)">
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#{uid}-scanlines)" />

    <!-- Top highlight hairline -->
    <line x1="{c+2}" y1="2.5" x2="{w-2}" y2="2.5" stroke="{accent}" stroke-opacity="0.28" stroke-width="1" />

    <!-- Animated diagonal laser sheen -->
    <g opacity="0.9">
      <rect x="{sweep_from}" y="-10" width="56" height="{h+20}" fill="url(#{uid}-sweep)" transform="skewX(-22)">
        <animate attributeName="x" from="{sweep_from}" to="{sweep_to}" dur="4.2s" begin="{sweep_begin}" repeatCount="indefinite" />
      </rect>
    </g>

    <!-- Bottom neon accent bar -->
    <rect x="12" y="{h-3.5}" width="36" height="2" rx="1" fill="{accent}" opacity="0.85" />
    <rect x="52" y="{h-3.5}" width="10" height="2" rx="1" fill="{accent}" opacity="0.35" />
  </g>

  <!-- Corner HUD brackets -->
  <path d="M1 {c+1} L{c+1} 1 L{c+16} 1" fill="none" stroke="{accent}" stroke-width="1.6" stroke-linecap="round" />
  <path d="M{w-1} {h-c-1} L{w-c-1} {h-1} L{w-c-16} {h-1}" fill="none" stroke="{accent}" stroke-width="1.6" stroke-linecap="round" />

  <!-- Left icon bay -->
  <rect x="{icon_x}" y="{icon_y}" width="{icon_size}" height="{icon_size}" rx="7" fill="#040a07" stroke="{accent}" stroke-opacity="0.38" stroke-width="1" />
  <circle cx="{icon_x + icon_size/2}" cy="{icon_y + icon_size/2}" r="16" fill="url(#{uid}-icon-glow)" />
  <g transform="translate({icon_x + 7}, {icon_y + 7}) scale(0.92)" filter="url(#{uid}-glow)">
    {icon_svg}
  </g>

  <!-- Pulsing status LED top-right -->
  <circle cx="{led_x}" cy="{led_y}" r="2.4" fill="{accent}" opacity="0.35">
    <animate attributeName="r" values="2.2;6.2;2.2" dur="2.6s" begin="{pulse_begin}" repeatCount="indefinite" />
    <animate attributeName="opacity" values="0.55;0;0.55" dur="2.6s" begin="{pulse_begin}" repeatCount="indefinite" />
  </circle>
  <circle cx="{led_x}" cy="{led_y}" r="2.3" fill="{accent}" filter="url(#{uid}-glow)">
    <animate attributeName="opacity" values="1;0.45;1" dur="2.6s" begin="{pulse_begin}" repeatCount="indefinite" />
  </circle>

  <!-- HUD Channel Tag -->
  <text x="{text_x}" y="22" fill="{accent}" font-family="'JetBrains Mono','Fira Code','Cascadia Code','SFMono-Regular',Consolas,'Liberation Mono',Menlo,monospace" font-size="9.5" font-weight="700" letter-spacing="1.1" opacity="0.88">{tag}</text>

  <!-- Main Value Text -->
  <text x="{text_x}" y="41" fill="#f0fdf4" font-family="'JetBrains Mono','Fira Code','Cascadia Code','SFMono-Regular',Consolas,'Liberation Mono',Menlo,monospace" font-size="13.5" font-weight="700" letter-spacing="0.2">{value}</text>{extra_svg}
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

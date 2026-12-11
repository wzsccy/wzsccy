import os

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(REPO_ROOT, "assets", "badges")

CARD_W = 382
CARD_H = 76

BADGES = [
    {
        "filename": "github.svg",
        "index": "01",
        "en_tag": "GITHUB",
        "sub_tag": "OPEN SOURCE",
        "value": "@wzsccy",
        "accent": "#34d399",
        "accent_soft": "#a7f3d0",
        "glow_rgb": "#10b981",
        "delay": "0.0s",
        "arrow": True,
        "icon": """
          <!-- Crisp GitHub Octocat -->
          <path d="M12 2.2C6.48 2.2 2 6.68 2 12.2c0 4.42 2.87 8.17 6.84 9.5.5.09.68-.22.68-.48 0-.24-.01-.87-.01-1.7-2.78.6-3.37-1.34-3.37-1.34-.45-1.15-1.11-1.46-1.11-1.46-.91-.62.07-.61.07-.61 1 .07 1.53 1.03 1.53 1.03.89 1.53 2.34 1.09 2.91.83.09-.65.35-1.09.63-1.34-2.22-.25-4.55-1.11-4.55-4.94 0-1.09.39-1.98 1.03-2.68-.1-.25-.45-1.27.1-2.65 0 0 .84-.27 2.75 1.02a9.56 9.56 0 0 1 5 0c1.91-1.29 2.75-1.02 2.75-1.02.55 1.38.2 2.4.1 2.65.64.7 1.03 1.59 1.03 2.68 0 3.84-2.34 4.68-4.57 4.93.36.31.68.92.68 1.85 0 1.34-.01 2.42-.01 2.75 0 .27.18.58.69.48A10.01 10.01 0 0 0 22 12.2c0-5.52-4.48-10-10-10z" fill="#d1fae5" />
        """,
        "emblem": """
          <!-- Hexagonal Cyber-Rune Core -->
          <g opacity="0.38">
            <polygon points="0,-24 20.8,-12 20.8,12 0,24 -20.8,12 -20.8,-12" fill="none" stroke="#34d399" stroke-width="0.9">
              <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="38s" repeatCount="indefinite" />
            </polygon>
            <polygon points="0,-16 13.8,-8 13.8,8 0,16 -13.8,8 -13.8,-8" fill="none" stroke="#34d399" stroke-width="0.7" stroke-dasharray="4 3">
              <animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="28s" repeatCount="indefinite" />
            </polygon>
          </g>
          <!-- Inner sharp crystal diamond -->
          <polygon points="0,-9 6,0 0,9 -6,0" fill="#34d399" opacity="0.28" />
          <polygon points="0,-5 3.2,0 0,5 -3.2,0" fill="none" stroke="#a7f3d0" stroke-width="0.8" opacity="0.5" />
        """,
    },
    {
        "filename": "email.svg",
        "index": "02",
        "en_tag": "CONTACT",
        "sub_tag": "DIRECT MAIL",
        "value": "scm25253@gmail.com",
        "accent": "#38bdf8",
        "accent_soft": "#bae6fd",
        "glow_rgb": "#0284c7",
        "delay": "1.1s",
        "arrow": True,
        "icon": """
          <!-- Crisp Mail Envelope -->
          <rect x="2.2" y="4.5" width="19.6" height="15" rx="2.4" fill="none" stroke="#e0f2fe" stroke-width="1.65" />
          <path d="M3.6 6.8 L12 13.2 L20.4 6.8" fill="none" stroke="#e0f2fe" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round" />
        """,
        "emblem": """
          <!-- Angular 4-Blade Storm Shuriken Crest -->
          <circle cx="0" cy="0" r="24" fill="none" stroke="#38bdf8" stroke-width="0.75" stroke-dasharray="10 6" opacity="0.34">
            <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="32s" repeatCount="indefinite" />
          </circle>
          <g fill="#38bdf8" opacity="0.26">
            <animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="24s" repeatCount="indefinite" />
            <path d="M0 -17 L4.5 -4.5 L0 -1.5 L-2.2 -7 Z" />
            <path d="M0 -17 L4.5 -4.5 L0 -1.5 L-2.2 -7 Z" transform="rotate(90)" />
            <path d="M0 -17 L4.5 -4.5 L0 -1.5 L-2.2 -7 Z" transform="rotate(180)" />
            <path d="M0 -17 L4.5 -4.5 L0 -1.5 L-2.2 -7 Z" transform="rotate(270)" />
          </g>
          <circle cx="0" cy="0" r="3.4" fill="none" stroke="#bae6fd" stroke-width="1" opacity="0.52" />
        """,
    },
    {
        "filename": "portfolio.svg",
        "index": "03",
        "en_tag": "PORTFOLIO",
        "sub_tag": "WORKS &amp; LAB",
        "value": "Personal Web",
        "accent": "#818cf8",
        "accent_soft": "#c7d2fe",
        "glow_rgb": "#6366f1",
        "delay": "2.2s",
        "arrow": True,
        "icon": """
          <!-- Crisp Globe -->
          <circle cx="12" cy="12" r="9.2" fill="none" stroke="#e0e7ff" stroke-width="1.6" />
          <ellipse cx="12" cy="12" rx="4.2" ry="9.2" fill="none" stroke="#e0e7ff" stroke-width="1.3" />
          <path d="M3.2 9 H20.8 M3.2 15 H20.8" stroke="#e0e7ff" stroke-width="1.2" />
        """,
        "emblem": """
          <!-- Arcane Rune Blade & Diamond Halo (RPG / Game Dev Motif) -->
          <g opacity="0.34">
            <rect x="-15.5" y="-15.5" width="31" height="31" fill="none" stroke="#818cf8" stroke-width="0.8" transform="rotate(45)">
              <animateTransform attributeName="transform" type="rotate" from="45" to="405" dur="42s" repeatCount="indefinite" />
            </rect>
            <circle cx="0" cy="0" r="24" fill="none" stroke="#818cf8" stroke-width="0.65" stroke-dasharray="3 5" />
          </g>
          <!-- Stylized vertical rune sword -->
          <g fill="#a5b4fc" opacity="0.34">
            <polygon points="0,-18 2.6,-9 2,5 0,7 -2,5 -2.6,-9" />
            <rect x="-7" y="4.5" width="14" height="2.2" rx="1" />
            <rect x="-1.3" y="6.7" width="2.6" height="7" rx="0.8" />
            <polygon points="0,16 2.5,13.5 0,11 -2.5,13.5" />
          </g>
        """,
    },
    {
        "filename": "location.svg",
        "index": "04",
        "en_tag": "LOCATION",
        "sub_tag": "BASE NODE",
        "value": "Hefei, China",
        "accent": "#f59e0b",
        "accent_soft": "#fde68a",
        "glow_rgb": "#d97706",
        "delay": "3.3s",
        "arrow": False,
        "icon": """
          <!-- Crisp Location Pin -->
          <path d="M12 2.4 C8.0 2.4 4.9 5.5 4.9 9.5 C4.9 14.7 12 21.5 12 21.5 C12 21.5 19.1 14.7 19.1 9.5 C19.1 5.5 16.0 2.4 12 2.4 Z" fill="none" stroke="#fef3c7" stroke-width="1.65" stroke-linejoin="round" />
          <circle cx="12" cy="9.4" r="2.4" fill="#fbbf24" />
        """,
        "emblem": """
          <!-- Sovereign Tactical Compass Blade -->
          <circle cx="0" cy="0" r="24" fill="none" stroke="#f59e0b" stroke-width="0.75" stroke-dasharray="6 4 1.5 4" opacity="0.36">
            <animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="40s" repeatCount="indefinite" />
          </circle>
          <circle cx="0" cy="0" r="15" fill="none" stroke="#f59e0b" stroke-width="0.65" opacity="0.22" />
          <g fill="#fbbf24" opacity="0.28">
            <polygon points="0,-16 2.5,-2.5 16,0 2.5,2.5 0,16 -2.5,2.5 -16,0 -2.5,-2.5" />
            <polygon points="0,-9 1.6,-1.6 9,0 1.6,1.6 0,9 -1.6,1.6 -9,0 -1.6,-1.6" transform="rotate(45)" opacity="0.6" />
          </g>
          <circle cx="0" cy="0" r="2.2" fill="#fef3c7" opacity="0.55" />
        """,
    },
]


def render_badge(cfg: dict) -> str:
    w = CARD_W
    h = CARD_H
    r = 12
    uid = cfg["filename"].replace(".svg", "")
    idx = cfg["index"]
    en_tag = cfg["en_tag"]
    sub_tag = cfg["sub_tag"]
    value = cfg["value"]
    accent = cfg["accent"]
    accent_soft = cfg["accent_soft"]
    glow_rgb = cfg["glow_rgb"]
    delay = cfg["delay"]
    icon_svg = cfg["icon"]
    emblem_svg = cfg["emblem"]

    if cfg["arrow"]:
        right_indicator = f'''
  <g transform="translate({w - 28}, {h/2 - 5})" stroke="{accent_soft}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" fill="none" opacity="0.68">
    <path d="M1 9 L9 1" />
    <path d="M3.2 1 H9 V6.8" />
  </g>'''
    else:
        right_indicator = f'''
  <g transform="translate({w - 23}, {h/2})">
    <circle cx="0" cy="0" r="2.3" fill="{accent}" opacity="0.26">
      <animate attributeName="r" values="2.3;6.2;2.3" dur="3.4s" repeatCount="indefinite" />
      <animate attributeName="opacity" values="0.42;0;0.42" dur="3.4s" repeatCount="indefinite" />
    </circle>
    <circle cx="0" cy="0" r="2.1" fill="{accent}" opacity="0.9" />
  </g>'''

    sheen_from = -110
    sheen_to = w + 110

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{en_tag} {value}">
  <defs>
    <!-- Deep obsidian-midnight velvet fill -->
    <linearGradient id="{uid}-bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#131822" />
      <stop offset="55%" stop-color="#0e121b" />
      <stop offset="100%" stop-color="#0b0e15" />
    </linearGradient>

    <!-- Refined metallic hairline rim -->
    <linearGradient id="{uid}-border" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.54" />
      <stop offset="35%" stop-color="#ffffff" stop-opacity="0.14" />
      <stop offset="75%" stop-color="#ffffff" stop-opacity="0.06" />
      <stop offset="100%" stop-color="{accent_soft}" stop-opacity="0.32" />
    </linearGradient>

    <!-- Dual subtle aurora glow -->
    <radialGradient id="{uid}-aurora-l" cx="12%" cy="20%" r="55%">
      <stop offset="0%" stop-color="{glow_rgb}" stop-opacity="0.17" />
      <stop offset="100%" stop-color="{glow_rgb}" stop-opacity="0" />
    </radialGradient>

    <radialGradient id="{uid}-aurora-r" cx="86%" cy="75%" r="48%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.12" />
      <stop offset="100%" stop-color="{accent}" stop-opacity="0" />
    </radialGradient>

    <!-- Slow metallic sheen -->
    <linearGradient id="{uid}-shimmer" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0" />
      <stop offset="50%" stop-color="{accent_soft}" stop-opacity="0.065" />
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0" />
    </linearGradient>

    <!-- Hairline gradient rule -->
    <linearGradient id="{uid}-rule" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.65" />
      <stop offset="100%" stop-color="{accent}" stop-opacity="0" />
    </linearGradient>

    <clipPath id="{uid}-clip">
      <rect x="1" y="1" width="{w-2}" height="{h-2}" rx="{r-1}" />
    </clipPath>
  </defs>

  <!-- Main luxury card -->
  <rect x="0.75" y="0.75" width="{w-1.5}" height="{h-1.5}" rx="{r}" fill="url(#{uid}-bg)" stroke="url(#{uid}-border)" stroke-width="1" />

  <!-- Clipped atmospheric layer -->
  <g clip-path="url(#{uid}-clip)">
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#{uid}-aurora-l)" />
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#{uid}-aurora-r)" />

    <!-- Top specular glass edge -->
    <line x1="{r}" y1="1.35" x2="{w - r}" y2="1.35" stroke="#ffffff" stroke-opacity="0.1" stroke-width="1" />

    <!-- Rotating anime / game crest on right -->
    <g transform="translate({w - 58}, {h/2})">
      {emblem_svg}
    </g>

    <!-- Slow silk light shimmer -->
    <rect x="{sheen_from}" y="-14" width="90" height="{h+28}" fill="url(#{uid}-shimmer)" transform="skewX(-22)">
      <animate attributeName="x" values="{sheen_from};{sheen_to};{sheen_to}" keyTimes="0;0.32;1" dur="7.6s" begin="{delay}" repeatCount="indefinite" />
    </rect>
  </g>

  <!-- Crisp left accent pillar -->
  <rect x="16" y="21" width="2.4" height="34" rx="1.2" fill="{accent}" opacity="0.85" />

  <!-- Floating circular emblem icon -->
  <circle cx="44" cy="{h/2}" r="18" fill="{accent}" opacity="0.09" />
  <circle cx="44" cy="{h/2}" r="18" fill="none" stroke="{accent}" stroke-opacity="0.3" stroke-width="0.9" />
  <g transform="translate(33.5, 27.5) scale(0.88)">
    {icon_svg}
  </g>

  <!-- Clean English-only editorial header -->
  <text x="76" y="29" font-family="'Segoe UI','SF Pro Display','Inter',-apple-system,sans-serif" font-size="9.6" font-weight="700" letter-spacing="1.7">
    <tspan fill="{accent}" opacity="0.9">{idx}</tspan>
    <tspan fill="#475569" opacity="0.8">  /  </tspan>
    <tspan fill="{accent_soft}" opacity="0.86">{en_tag}</tspan>
    <tspan fill="#64748b" opacity="0.72" font-size="8.4" font-weight="600" letter-spacing="1.2">  ·  {sub_tag}</tspan>
  </text>

  <!-- Subtle gradient rule -->
  <line x1="76" y1="35" x2="196" y2="35" stroke="url(#{uid}-rule)" stroke-width="0.75" opacity="0.52" />

  <!-- Large, crisp primary value -->
  <text x="76" y="55" fill="#f8fafc" font-family="'Segoe UI','SF Pro Display','Inter',-apple-system,sans-serif" font-size="16" font-weight="600" letter-spacing="0.2">{value}</text>

  <!-- Crisp geometric corner diamond tick -->
  <polygon points="{w-18},12 {w-15.2},14.8 {w-18},17.6 {w-20.8},14.8" fill="{accent}" opacity="0.55">
    <animate attributeName="opacity" values="0.75;0.2;0.75" dur="3.8s" begin="{delay}" repeatCount="indefinite" />
  </polygon>
  {right_indicator}
</svg>
'''


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    for cfg in BADGES:
        svg_text = render_badge(cfg)
        out_path = os.path.join(OUT_DIR, cfg["filename"])
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(svg_text)
        print(f"Generated: {out_path} ({CARD_W}x{CARD_H})")


if __name__ == "__main__":
    main()

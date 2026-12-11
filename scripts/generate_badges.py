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
        "jp_tag": "コード",
        "value": "@wzsccy",
        "accent": "#6ee7b7",
        "accent_soft": "#d1fae5",
        "glow_rgb": "#34d399",
        "delay": "0.0s",
        "arrow": True,
        "icon": """
          <!-- Crisp GitHub Octocat -->
          <path d="M12 2.2C6.48 2.2 2 6.68 2 12.2c0 4.42 2.87 8.17 6.84 9.5.5.09.68-.22.68-.48 0-.24-.01-.87-.01-1.7-2.78.6-3.37-1.34-3.37-1.34-.45-1.15-1.11-1.46-1.11-1.46-.91-.62.07-.61.07-.61 1 .07 1.53 1.03 1.53 1.03.89 1.53 2.34 1.09 2.91.83.09-.65.35-1.09.63-1.34-2.22-.25-4.55-1.11-4.55-4.94 0-1.09.39-1.98 1.03-2.68-.1-.25-.45-1.27.1-2.65 0 0 .84-.27 2.75 1.02a9.56 9.56 0 0 1 5 0c1.91-1.29 2.75-1.02 2.75-1.02.55 1.38.2 2.4.1 2.65.64.7 1.03 1.59 1.03 2.68 0 3.84-2.34 4.68-4.57 4.93.36.31.68.92.68 1.85 0 1.34-.01 2.42-.01 2.75 0 .27.18.58.69.48A10.01 10.01 0 0 0 22 12.2c0-5.52-4.48-10-10-10z" fill="#e2f8ef" />
        """,
        "emblem": """
          <!-- Fine-line celestial astrolabe & 4-point star -->
          <circle cx="0" cy="0" r="24" fill="none" stroke="#6ee7b7" stroke-width="0.7" stroke-dasharray="3 4" opacity="0.38">
            <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="36s" repeatCount="indefinite" />
          </circle>
          <circle cx="0" cy="0" r="16" fill="none" stroke="#6ee7b7" stroke-width="0.6" opacity="0.22" />
          <path d="M0 -11 Q1.2 -1.2 11 0 Q1.2 1.2 0 11 Q-1.2 1.2 -11 0 Q-1.2 -1.2 0 -11 Z" fill="#6ee7b7" opacity="0.22" />
        """,
    },
    {
        "filename": "email.svg",
        "index": "02",
        "en_tag": "CONTACT",
        "jp_tag": "メール",
        "value": "scm25253@gmail.com",
        "accent": "#f9a8d4",
        "accent_soft": "#fce7f3",
        "glow_rgb": "#f472b6",
        "delay": "1.1s",
        "arrow": True,
        "icon": """
          <!-- Fine-line Envelope -->
          <rect x="2.2" y="4.5" width="19.6" height="15" rx="2.6" fill="none" stroke="#fce7f3" stroke-width="1.65" />
          <path d="M3.6 6.8 L12 13.2 L20.4 6.8" fill="none" stroke="#fce7f3" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round" />
        """,
        "emblem": """
          <!-- Fine-line celestial sakura ring -->
          <circle cx="0" cy="0" r="24" fill="none" stroke="#f9a8d4" stroke-width="0.7" stroke-dasharray="2 5" opacity="0.38">
            <animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="38s" repeatCount="indefinite" />
          </circle>
          <circle cx="0" cy="0" r="15" fill="none" stroke="#f9a8d4" stroke-width="0.6" opacity="0.22" />
          <g fill="#f9a8d4" opacity="0.24">
            <path d="M0 -10 C2.6 -7 3.2 -3.5 0 -1.2 C-3.2 -3.5 -2.6 -7 0 -10 Z" />
            <path d="M0 -10 C2.6 -7 3.2 -3.5 0 -1.2 C-3.2 -3.5 -2.6 -7 0 -10 Z" transform="rotate(72)" />
            <path d="M0 -10 C2.6 -7 3.2 -3.5 0 -1.2 C-3.2 -3.5 -2.6 -7 0 -10 Z" transform="rotate(144)" />
            <path d="M0 -10 C2.6 -7 3.2 -3.5 0 -1.2 C-3.2 -3.5 -2.6 -7 0 -10 Z" transform="rotate(216)" />
            <path d="M0 -10 C2.6 -7 3.2 -3.5 0 -1.2 C-3.2 -3.5 -2.6 -7 0 -10 Z" transform="rotate(288)" />
          </g>
        """,
    },
    {
        "filename": "portfolio.svg",
        "index": "03",
        "en_tag": "PORTFOLIO",
        "jp_tag": "作品集",
        "value": "Personal Web",
        "accent": "#a5b4fc",
        "accent_soft": "#e0e7ff",
        "glow_rgb": "#818cf8",
        "delay": "2.2s",
        "arrow": True,
        "icon": """
          <!-- Fine-line Globe -->
          <circle cx="12" cy="12" r="9.2" fill="none" stroke="#e0e7ff" stroke-width="1.6" />
          <ellipse cx="12" cy="12" rx="4.2" ry="9.2" fill="none" stroke="#e0e7ff" stroke-width="1.3" />
          <path d="M3.2 9 H20.8 M3.2 15 H20.8" stroke="#e0e7ff" stroke-width="1.2" />
        """,
        "emblem": """
          <!-- Fine-line crescent moon & orbital ring -->
          <circle cx="0" cy="0" r="24" fill="none" stroke="#a5b4fc" stroke-width="0.7" stroke-dasharray="4 4" opacity="0.38">
            <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="42s" repeatCount="indefinite" />
          </circle>
          <path d="M4 -9.5 A10 10 0 1 0 10.5 6.5 A7.8 7.8 0 1 1 4 -9.5 Z" fill="#a5b4fc" opacity="0.26" />
        """,
    },
    {
        "filename": "location.svg",
        "index": "04",
        "en_tag": "LOCATION",
        "jp_tag": "所在地",
        "value": "Hefei, China",
        "accent": "#fcd34d",
        "accent_soft": "#fef3c7",
        "glow_rgb": "#f59e0b",
        "delay": "3.3s",
        "arrow": False,
        "icon": """
          <!-- Fine-line Location Pin -->
          <path d="M12 2.4 C8.0 2.4 4.9 5.5 4.9 9.5 C4.9 14.7 12 21.5 12 21.5 C12 21.5 19.1 14.7 19.1 9.5 C19.1 5.5 16.0 2.4 12 2.4 Z" fill="none" stroke="#fef3c7" stroke-width="1.65" stroke-linejoin="round" />
          <circle cx="12" cy="9.4" r="2.4" fill="#fcd34d" />
        """,
        "emblem": """
          <!-- Fine-line celestial compass -->
          <circle cx="0" cy="0" r="24" fill="none" stroke="#fcd34d" stroke-width="0.7" stroke-dasharray="2 4" opacity="0.36">
            <animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="40s" repeatCount="indefinite" />
          </circle>
          <path d="M0 -13 L2.2 -2.2 L13 0 L2.2 2.2 L0 13 L-2.2 2.2 L-13 0 L-2.2 -2.2 Z" fill="#fcd34d" opacity="0.22" />
          <circle cx="0" cy="0" r="3" fill="none" stroke="#fcd34d" stroke-width="0.9" opacity="0.4" />
        """,
    },
]


def render_badge(cfg: dict) -> str:
    w = CARD_W
    h = CARD_H
    r = 14
    uid = cfg["filename"].replace(".svg", "")
    idx = cfg["index"]
    en_tag = cfg["en_tag"]
    jp_tag = cfg["jp_tag"]
    value = cfg["value"]
    accent = cfg["accent"]
    accent_soft = cfg["accent_soft"]
    glow_rgb = cfg["glow_rgb"]
    delay = cfg["delay"]
    icon_svg = cfg["icon"]
    emblem_svg = cfg["emblem"]

    # Right side indicator: sleek arrow for clickable links, subtle star-dot for location
    if cfg["arrow"]:
        right_indicator = f'''
  <g transform="translate({w - 30}, {h/2 - 5})" stroke="{accent_soft}" stroke-width="1.45" stroke-linecap="round" stroke-linejoin="round" fill="none" opacity="0.65">
    <path d="M1 9 L9 1" />
    <path d="M3.2 1 H9 V6.8" />
  </g>'''
    else:
        right_indicator = f'''
  <g transform="translate({w - 25}, {h/2})">
    <circle cx="0" cy="0" r="2.4" fill="{accent}" opacity="0.25">
      <animate attributeName="r" values="2.4;6.5;2.4" dur="3.6s" repeatCount="indefinite" />
      <animate attributeName="opacity" values="0.4;0;0.4" dur="3.6s" repeatCount="indefinite" />
    </circle>
    <circle cx="0" cy="0" r="2.2" fill="{accent}" opacity="0.85" />
  </g>'''

    sheen_from = -110
    sheen_to = w + 110

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{en_tag} {value}">
  <defs>
    <!-- Deep midnight silk velvet background -->
    <linearGradient id="{uid}-bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#141824" />
      <stop offset="55%" stop-color="#0f131d" />
      <stop offset="100%" stop-color="#0c1018" />
    </linearGradient>

    <!-- Luxury metallic pearl-pastel rim -->
    <linearGradient id="{uid}-border" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.52" />
      <stop offset="35%" stop-color="#ffffff" stop-opacity="0.14" />
      <stop offset="75%" stop-color="#ffffff" stop-opacity="0.06" />
      <stop offset="100%" stop-color="{accent_soft}" stop-opacity="0.34" />
    </linearGradient>

    <!-- Soft ambient aurora wash -->
    <radialGradient id="{uid}-aurora-l" cx="12%" cy="20%" r="55%">
      <stop offset="0%" stop-color="{glow_rgb}" stop-opacity="0.16" />
      <stop offset="100%" stop-color="{glow_rgb}" stop-opacity="0" />
    </radialGradient>

    <radialGradient id="{uid}-aurora-r" cx="88%" cy="80%" r="48%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.12" />
      <stop offset="100%" stop-color="{accent}" stop-opacity="0" />
    </radialGradient>

    <!-- Subtle silk shimmer -->
    <linearGradient id="{uid}-shimmer" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0" />
      <stop offset="50%" stop-color="{accent_soft}" stop-opacity="0.065" />
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0" />
    </linearGradient>

    <!-- Hairline accent rule -->
    <linearGradient id="{uid}-rule" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.65" />
      <stop offset="100%" stop-color="{accent}" stop-opacity="0" />
    </linearGradient>

    <clipPath id="{uid}-clip">
      <rect x="1" y="1" width="{w-2}" height="{h-2}" rx="{r-1}" />
    </clipPath>
  </defs>

  <!-- Main luxury editorial card -->
  <rect x="0.75" y="0.75" width="{w-1.5}" height="{h-1.5}" rx="{r}" fill="url(#{uid}-bg)" stroke="url(#{uid}-border)" stroke-width="1" />

  <!-- Clipped atmospheric layer -->
  <g clip-path="url(#{uid}-clip)">
    <!-- Dual soft aurora washes -->
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#{uid}-aurora-l)" />
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#{uid}-aurora-r)" />

    <!-- Top specular glass hairline -->
    <line x1="{r}" y1="1.35" x2="{w - r}" y2="1.35" stroke="#ffffff" stroke-opacity="0.1" stroke-width="1" />

    <!-- Rotating celestial anime emblem on right -->
    <g transform="translate({w - 58}, {h/2 + 2})">
      {emblem_svg}
    </g>

    <!-- Slow silk light shimmer -->
    <rect x="{sheen_from}" y="-14" width="90" height="{h+28}" fill="url(#{uid}-shimmer)" transform="skewX(-22)">
      <animate attributeName="x" values="{sheen_from};{sheen_to};{sheen_to}" keyTimes="0;0.32;1" dur="7.6s" begin="{delay}" repeatCount="indefinite" />
    </rect>
  </g>

  <!-- Subtle left vertical accent bar -->
  <rect x="16" y="21" width="2.2" height="34" rx="1.1" fill="{accent}" opacity="0.78" />

  <!-- Clean floating luminous icon (no clunky box) -->
  <circle cx="44" cy="{h/2}" r="18" fill="{accent}" opacity="0.09" />
  <circle cx="44" cy="{h/2}" r="18" fill="none" stroke="{accent}" stroke-opacity="0.28" stroke-width="0.85" />
  <g transform="translate(33.5, 27.5) scale(0.88)">
    {icon_svg}
  </g>

  <!-- Editorial top label: index + EN + JP -->
  <text x="76" y="29" font-family="'Segoe UI','SF Pro Display','Yu Gothic UI','Hiragino Sans','PingFang SC',sans-serif" font-size="9.6" font-weight="600" letter-spacing="1.8">
    <tspan fill="{accent}" opacity="0.85">{idx}</tspan>
    <tspan fill="#64748b" opacity="0.75">  /  </tspan>
    <tspan fill="{accent_soft}" opacity="0.82">{en_tag}</tspan>
    <tspan fill="#94a3b8" opacity="0.52" font-size="8.8" letter-spacing="1.0">  ·  {jp_tag}</tspan>
  </text>

  <!-- Subtle gradient underline under editorial label -->
  <line x1="76" y1="35" x2="188" y2="35" stroke="url(#{uid}-rule)" stroke-width="0.75" opacity="0.5" />

  <!-- Large, crisp, generous main value -->
  <text x="76" y="55" fill="#f8fafc" font-family="'Segoe UI','SF Pro Display','Hiragino Sans','PingFang SC',sans-serif" font-size="16" font-weight="600" letter-spacing="0.25">{value}</text>

  <!-- Twinkling delicate 4-point star accent -->
  <g transform="translate({w - 18}, 16)">
    <path d="M0 -4 Q0.5 -0.5 4 0 Q0.5 0.5 0 4 Q-0.5 0.5 -4 0 Q-0.5 -0.5 0 -4 Z" fill="{accent_soft}">
      <animate attributeName="opacity" values="0.85;0.18;0.85" dur="3.6s" begin="{delay}" repeatCount="indefinite" />
    </path>
  </g>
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

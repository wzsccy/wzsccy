import argparse
import os
from collections import deque
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

# ==============================================================================
# Configuration - Feel free to customize your info and re-run this script!
# Usage: python scripts/generate_crt.py --avatar path/to/avatar.jpg
# ==============================================================================
REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_AVATAR_PATH = os.path.join(REPO_ROOT, "assets", "avatar.jpg")
OUT_DIR = os.path.join(REPO_ROOT, "assets")
OUT_PNG = os.path.join(OUT_DIR, "crt-banner.png")
OUT_GIF = os.path.join(OUT_DIR, "crt-banner.gif")

PROMPT_TEXT = "wzsccy@hfu:~$"

PROFILE_LINES = [
    ("Name", "wzsccy"),
    ("Edu", "Hefei University (M.S.)"),
    ("Major", "Data Science & Big Data"),
    ("Focus", "Multimodal AI & Game Dev"),
    ("Editor", "VS Code / Unity"),
    ("Languages", "Python, C#, JavaScript,"),
    ("", "HTML/CSS, SQL"),
    ("Skills", "Deep Learning, Data Mining,"),
    ("", "Unity 2D/Card, Web & CLI"),
    ("Motto", "Code, Research, Build Worlds"),
]

# Canvas & CRT geometry
W, H = 1040, 620
BEZEL_X, BEZEL_Y = 36, 30
SCREEN_W = W - 2 * BEZEL_X
SCREEN_H = H - 2 * BEZEL_Y

FONT_MONO_BOLD = r"C:\Windows\Fonts\consolab.ttf"
FONT_MONO = r"C:\Windows\Fonts\consola.ttf"


def flood_fill_background(rgb_arr: np.ndarray, tol: float = 16.0) -> np.ndarray:
    """Identify the outer pale background connected to the image borders without leaking through thin ink lines."""
    h, w, _ = rgb_arr.shape
    lum = 0.299 * rgb_arr[:, :, 0] + 0.587 * rgb_arr[:, :, 1] + 0.114 * rgb_arr[:, :, 2]

    # Build a dilated ink barrier so thin 1px anime lines seal the face & tiger completely
    ink = lum < 218.0
    barrier = ink.copy()
    barrier[1:, :] |= ink[:-1, :]
    barrier[:-1, :] |= ink[1:, :]
    barrier[:, 1:] |= ink[:, :-1]
    barrier[:, :-1] |= ink[:, 1:]

    visited = np.zeros((h, w), dtype=bool)
    bg_mask = np.zeros((h, w), dtype=bool)

    corners = [
        rgb_arr[2, 2],
        rgb_arr[2, w - 3],
        rgb_arr[h - 3, 2],
    ]
    ref_color = np.mean(corners, axis=0).astype(np.float32)

    def is_bg_pixel(y: int, x: int) -> bool:
        if barrier[y, x]:
            return False
        return float(np.linalg.norm(rgb_arr[y, x].astype(np.float32) - ref_color)) < tol

    q = deque()
    for x in range(w):
        for y in (0, 1):
            if not visited[y, x] and is_bg_pixel(y, x):
                visited[y, x] = True
                q.append((y, x))
    for y in range(h):
        for x in (0, 1, w - 1):
            if not visited[y, x] and is_bg_pixel(y, x):
                visited[y, x] = True
                q.append((y, x))

    while q:
        cy, cx = q.popleft()
        bg_mask[cy, cx] = True
        for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            ny, nx = cy + dy, cx + dx
            if 0 <= ny < h and 0 <= nx < w and not visited[ny, nx]:
                if is_bg_pixel(ny, nx):
                    visited[ny, nx] = True
                    q.append((ny, nx))

    return bg_mask


def render_crt_avatar(avatar_path: str, target_w: int, target_h: int) -> Image.Image:
    """Convert the anime avatar into a crisp, high-contrast CRT block-pixel/ASCII portrait."""
    img = Image.open(avatar_path).convert("RGB")
    # Make square crop centered
    side = min(img.size)
    left = (img.width - side) // 2
    top = (img.height - side) // 2
    img = img.crop((left, top, left + side, top + side))

    # Work at 300x300 for clean background segmentation & line detection
    work_size = 300
    work_img = img.resize((work_size, work_size), Image.Resampling.LANCZOS)
    rgb = np.array(work_img, dtype=np.float32)

    bg_mask = flood_fill_background(rgb, tol=16.0)

    # Luminance
    lum = 0.299 * rgb[:, :, 0] + 0.587 * rgb[:, :, 1] + 0.114 * rgb[:, :, 2]

    # Detect golden eye pixels (high R & G, much lower B)
    gold_mask = (rgb[:, :, 0] > 165) & (rgb[:, :, 1] > 140) & ((rgb[:, :, 0] - rgb[:, :, 2]) > 75) & (~bg_mask)

    # Grid dimensions: crisp retro terminal cells (rectangular blocks like yetone's CRT)
    cols = 72
    rows = 62
    cell_w = target_w / cols
    cell_h = target_h / rows

    out = Image.new("RGB", (target_w, target_h), (8, 28, 12))
    draw = ImageDraw.Draw(out)

    # Bayer 2x2 dither pattern for mid-tones (gives authentic terminal ░▒▓ texture)
    bayer = np.array([[0, 2], [3, 1]]) / 4.0

    for r in range(rows):
        y0 = int(r * work_size / rows)
        y1 = max(y0 + 1, int((r + 1) * work_size / rows))
        for c in range(cols):
            x0 = int(c * work_size / cols)
            x1 = max(x0 + 1, int((c + 1) * work_size / cols))

            patch_lum = lum[y0:y1, x0:x1]
            patch_bg = bg_mask[y0:y1, x0:x1]
            patch_gold = gold_mask[y0:y1, x0:x1]

            bg_ratio = patch_bg.mean()
            gold_ratio = patch_gold.mean()

            # Preserve thin dark ink lines (eyes, smile, tiger stripes, hair lines)
            p_min = float(np.percentile(patch_lum, 18))
            p_mean = float(patch_lum.mean())
            eff_lum = 0.55 * p_min + 0.45 * p_mean

            px0 = int(round(c * cell_w))
            py0 = int(round(r * cell_h))
            px1 = int(round((c + 1) * cell_w)) - 1
            py1 = int(round((r + 1) * cell_h)) - 1

            # Leave a crisp 1px horizontal gap between rows (terminal line spacing)
            if py1 - py0 >= 4:
                py1 -= 1

            if bg_ratio > 0.65:
                # Retro CRT mid-green phosphor backdrop (like yetone's green matrix backdrop)
                # Subtle stippled phosphor texture
                d = bayer[r % 2, c % 2]
                g_val = int(118 + d * 24)
                r_val = int(42 + d * 12)
                b_val = int(48 + d * 10)
                draw.rectangle([px0, py0, px1, py1], fill=(r_val, g_val, b_val))
                # Draw subtle terminal dither dots inside background cells
                if (r + c) % 2 == 0 and (px1 - px0) >= 4:
                    draw.rectangle([px0 + 1, py0 + 1, px0 + 2, py0 + 2], fill=(r_val - 12, g_val - 22, b_val - 12))
            elif gold_ratio > 0.22:
                # Glowing golden-amber eye accent on CRT!
                draw.rectangle([px0, py0, px1, py1], fill=(235, 245, 115))
            else:
                # Map foreground luminance to 6-level CRT phosphor ramp
                if eff_lum < 58:
                    # Deep dark ink / black uniform
                    col = (14, 52, 20)
                elif eff_lum < 95:
                    # Dark shadow / jacket folds / dark hair lines
                    col = (28, 92, 36)
                elif eff_lum < 140:
                    # Medium shadow / grey hair shading / tiger stripes
                    col = (68, 152, 74)
                elif eff_lum < 185:
                    # Soft mid-bright tone
                    col = (135, 208, 130)
                elif eff_lum < 222:
                    # Bright skin / hair / tiger fur
                    col = (198, 242, 186)
                else:
                    # Peak glowing phosphor white-green
                    col = (232, 255, 224)

                draw.rectangle([px0, py0, px1, py1], fill=col)

                # Add subtle ASCII/block sub-texture on mid-tone cells
                if 58 <= eff_lum < 140 and (px1 - px0) >= 4 and (py1 - py0) >= 4:
                    cx = (px0 + px1) // 2
                    cy = (py0 + py1) // 2
                    draw.point((cx, cy), fill=(col[0] + 22, min(255, col[1] + 35), col[2] + 22))

    return out


def build_base_screen(avatar_path: str, cursor_on: bool = True) -> Image.Image:
    """Render the flat CRT screen contents (before curvature, bloom, and scanlines)."""
    screen = Image.new("RGB", (SCREEN_W, SCREEN_H), (7, 22, 10))
    draw = ImageDraw.Draw(screen)

    # Subtle radial phosphor background gradient
    yy, xx = np.mgrid[0:SCREEN_H, 0:SCREEN_W]
    nx = (xx - SCREEN_W * 0.45) / (SCREEN_W * 0.6)
    ny = (yy - SCREEN_H * 0.5) / (SCREEN_H * 0.6)
    dist = np.clip(np.sqrt(nx * nx + ny * ny), 0, 1.3)
    bg_arr = np.zeros((SCREEN_H, SCREEN_W, 3), dtype=np.float32)
    bg_arr[:, :, 0] = 6 + (1.0 - dist / 1.3) * 8
    bg_arr[:, :, 1] = 20 + (1.0 - dist / 1.3) * 24
    bg_arr[:, :, 2] = 9 + (1.0 - dist / 1.3) * 10
    screen = Image.fromarray(np.clip(bg_arr, 0, 255).astype(np.uint8))
    draw = ImageDraw.Draw(screen)

    # 1. Left: Virtualized CRT Avatar
    avatar_w, avatar_h = 464, 464
    avatar_x, avatar_y = 26, 28
    crt_avatar = render_crt_avatar(avatar_path, avatar_w, avatar_h)
    screen.paste(crt_avatar, (avatar_x, avatar_y))

    # Subtle glowing inner border around portrait
    draw.rectangle(
        [avatar_x - 2, avatar_y - 2, avatar_x + avatar_w + 1, avatar_y + avatar_h + 1],
        outline=(55, 130, 62),
        width=1,
    )

    # 2. Right: Neofetch-style Terminal Info
    font_key = ImageFont.truetype(FONT_MONO_BOLD, 19)
    font_val = ImageFont.truetype(FONT_MONO, 19)
    font_prompt = ImageFont.truetype(FONT_MONO_BOLD, 21)

    info_x = avatar_x + avatar_w + 30
    info_y = 34
    line_h = 31

    key_color = (128, 245, 118)
    val_color = (182, 255, 168)
    dim_color = (85, 185, 90)

    # Header line (like neofetch user@host)
    draw.text((info_x, info_y), "wzsccy@hefei-university", font=font_key, fill=(165, 255, 145))
    info_y += 26
    draw.text((info_x, info_y), "-----------------------", font=font_val, fill=dim_color)
    info_y += 30

    val_indent = info_x + 124
    for key, val in PROFILE_LINES:
        if key:
            draw.text((info_x, info_y), f"{key}:", font=font_key, fill=key_color)
            draw.text((val_indent, info_y), val, font=font_val, fill=val_color)
        else:
            draw.text((val_indent, info_y), val, font=font_val, fill=val_color)
        info_y += line_h

    # 3. Iconic 8-color Neofetch Palette Bar (2 rows of 8 blocks)
    pal_x = info_x
    pal_y = info_y + 14
    blk_w, blk_h = 34, 24
    row1_colors = [
        (30, 58, 35),
        (195, 92, 62),
        (82, 212, 92),
        (225, 205, 78),
        (72, 178, 172),
        (188, 108, 138),
        (98, 224, 185),
        (195, 242, 190),
    ]
    row2_colors = [
        (72, 145, 80),
        (242, 148, 102),
        (135, 248, 135),
        (252, 244, 128),
        (118, 228, 215),
        (232, 155, 185),
        (158, 252, 224),
        (235, 255, 232),
    ]
    for i, col in enumerate(row1_colors):
        x0 = pal_x + i * blk_w
        draw.rectangle([x0, pal_y, x0 + blk_w - 1, pal_y + blk_h - 1], fill=col)
    for i, col in enumerate(row2_colors):
        x0 = pal_x + i * blk_w
        draw.rectangle([x0, pal_y + blk_h, x0 + blk_w - 1, pal_y + 2 * blk_h - 1], fill=col)

    # 4. Bottom-left Terminal Prompt + Blinking Cursor
    prompt_y = avatar_y + avatar_h + 18
    draw.text((avatar_x, prompt_y), PROMPT_TEXT, font=font_prompt, fill=(142, 250, 132))
    bbox = draw.textbbox((avatar_x, prompt_y), PROMPT_TEXT, font=font_prompt)
    cursor_x = bbox[2] + 10
    if cursor_on:
        draw.rectangle([cursor_x, prompt_y + 2, cursor_x + 13, prompt_y + 24], fill=(175, 255, 160))

    return screen


def precompute_barrel_map(w: int, h: int, k: float = 0.055):
    """Precompute CRT curved-glass barrel distortion sampling coordinates."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    nx = (xx / (w - 1)) * 2.0 - 1.0
    ny = (yy / (h - 1)) * 2.0 - 1.0
    r2 = nx * nx + ny * ny
    factor = 1.0 + k * r2
    src_x = ((nx * factor + 1.0) * 0.5) * (w - 1)
    src_y = ((ny * factor + 1.0) * 0.5) * (h - 1)

    valid = (src_x >= 0) & (src_x <= w - 1) & (src_y >= 0) & (src_y <= h - 1)
    src_x = np.clip(src_x, 0, w - 1).astype(np.int32)
    src_y = np.clip(src_y, 0, h - 1).astype(np.int32)
    return src_x, src_y, valid


def apply_crt_optics(
    screen_img: Image.Image,
    src_x: np.ndarray,
    src_y: np.ndarray,
    valid: np.ndarray,
    scan_band_y: float = -1.0,
) -> Image.Image:
    """Apply phosphor bloom, scanlines, subtle rolling refresh bar, barrel curvature, and vignette."""
    # 1. Phosphor bloom (soft additive glow)
    bloom_soft = screen_img.filter(ImageFilter.GaussianBlur(radius=6.0))
    bloom_tight = screen_img.filter(ImageFilter.GaussianBlur(radius=2.0))

    base = np.array(screen_img, dtype=np.float32)
    b1 = np.array(bloom_tight, dtype=np.float32)
    b2 = np.array(bloom_soft, dtype=np.float32)

    glow = base * 0.92 + b1 * 0.34 + b2 * 0.24
    glow = np.clip(glow, 0, 255)

    # 2. Horizontal CRT scanlines (darkens every 3rd row)
    h, w, _ = glow.shape
    scanline = np.ones((h, 1, 1), dtype=np.float32)
    scanline[2::3, 0, 0] = 0.72
    scanline[1::3, 0, 0] = 0.93
    glow *= scanline

    # 3. Optional subtle rolling CRT refresh sweep band
    if scan_band_y >= 0:
        yy = np.arange(h, dtype=np.float32)[:, None, None]
        dist = np.abs(yy - scan_band_y)
        band = np.exp(-(dist ** 2) / (2.0 * 28.0 ** 2)) * 16.0
        glow[:, :, 1] = np.clip(glow[:, :, 1] + band[:, :, 0], 0, 255)
        glow[:, :, 0] = np.clip(glow[:, :, 0] + band[:, :, 0] * 0.35, 0, 255)
        glow[:, :, 2] = np.clip(glow[:, :, 2] + band[:, :, 0] * 0.35, 0, 255)

    # 4. Subtle glass reflection sheen (top-left diagonal)
    yy2, xx2 = np.mgrid[0:h, 0:w].astype(np.float32)
    sheen = np.clip(1.0 - (xx2 / w * 1.15 + yy2 / h * 1.35), 0, 1) ** 3 * 22.0
    glow[:, :, 0] += sheen * 0.5
    glow[:, :, 1] += sheen * 0.9
    glow[:, :, 2] += sheen * 0.6

    # 5. Apply barrel curvature
    warped = glow[src_y, src_x]
    warped[~valid] = 0

    # 6. CRT corner vignette
    nx = (xx2 / (w - 1)) * 2.0 - 1.0
    ny = (yy2 / (h - 1)) * 2.0 - 1.0
    vig = 1.0 - 0.32 * np.clip((nx ** 4 + ny ** 4), 0, 1.5)
    warped *= vig[:, :, None]

    return Image.fromarray(np.clip(warped, 0, 255).astype(np.uint8))


def build_monitor_bezel() -> Image.Image:
    """Create a dark retro CRT monitor frame with subtle 3D bevel and glass cutout."""
    frame = Image.new("RGB", (W, H), (22, 24, 22))
    draw = ImageDraw.Draw(frame)

    # Outer dark metallic casing gradient (subtle)
    for y in range(H):
        v = int(26 - (y / H) * 8)
        draw.line([(0, y), (W, y)], fill=(v, v + 2, v))

    # Recessed bevel around the screen
    for i in range(14):
        shade = 10 + i
        draw.rounded_rectangle(
            [BEZEL_X - 14 + i, BEZEL_Y - 14 + i, W - BEZEL_X + 14 - i, H - BEZEL_Y + 14 - i],
            radius=24 - i // 2,
            outline=(shade, shade + 2, shade),
            width=1,
        )

    # Tiny green power LED at bottom-right bezel
    led_x, led_y = W - BEZEL_X - 18, H - 15
    draw.ellipse([led_x - 4, led_y - 4, led_x + 4, led_y + 4], fill=(65, 235, 95))
    return frame


def compose_frame(bezel: Image.Image, crt_screen: Image.Image) -> Image.Image:
    """Composite the curved CRT glass inside the rounded monitor bezel."""
    out = bezel.copy()
    mask = Image.new("L", (SCREEN_W, SCREEN_H), 0)
    mdraw = ImageDraw.Draw(mask)
    mdraw.rounded_rectangle([0, 0, SCREEN_W - 1, SCREEN_H - 1], radius=22, fill=255)
    out.paste(crt_screen, (BEZEL_X, BEZEL_Y), mask)
    return out


def main():
    parser = argparse.ArgumentParser(description="Generate retro CRT animated terminal banner.")
    parser.add_argument("--avatar", default=DEFAULT_AVATAR_PATH, help="Path to source avatar image")
    args = parser.parse_args()

    os.makedirs(OUT_DIR, exist_ok=True)
    print("Rendering CRT terminal banner...")

    src_x, src_y, valid = precompute_barrel_map(SCREEN_W, SCREEN_H, k=0.048)
    bezel = build_monitor_bezel()

    screen_on = build_base_screen(args.avatar, cursor_on=True)
    screen_off = build_base_screen(args.avatar, cursor_on=False)

    # Save crisp static PNG (cursor ON)
    static_crt = apply_crt_optics(screen_on, src_x, src_y, valid, scan_band_y=-1.0)
    static_final = compose_frame(bezel, static_crt)
    static_final.save(OUT_PNG, optimize=True)
    print(f"Saved static PNG: {OUT_PNG}")

    # Build smooth 12-frame animated GIF (blinking cursor + gentle scan sweep)
    num_frames = 12
    frames = []
    for i in range(num_frames):
        cursor_on = (i % 6) < 3
        base_scr = screen_on if cursor_on else screen_off
        band_y = (i / num_frames) * (SCREEN_H + 120) - 60
        crt = apply_crt_optics(base_scr, src_x, src_y, valid, scan_band_y=band_y)
        comp = compose_frame(bezel, crt)
        # Quantize cleanly for fast-loading GIF on GitHub
        frames.append(comp.convert("P", palette=Image.Palette.ADAPTIVE, colors=96))

    frames[0].save(
        OUT_GIF,
        save_all=True,
        append_images=frames[1:],
        duration=160,
        loop=0,
        optimize=True,
    )
    gif_kb = os.path.getsize(OUT_GIF) / 1024
    print(f"Saved animated GIF: {OUT_GIF} ({gif_kb:.1f} KB)")


if __name__ == "__main__":
    main()

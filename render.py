"""Render a one-page newspaper front page (1024x1024 PNG) with Pillow.

All drawing is done with vector shapes and text; there are no image
assets, no network access, no randomness and no clock, so the output
is byte-for-byte deterministic.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

# ---- palette -------------------------------------------------------
PAPER = (250, 247, 238)
INK = (22, 22, 22)
MUTED = (74, 74, 74)
RULE = (22, 22, 22)
RED = (158, 32, 28)
BLUE = (28, 66, 128)
GOLD = (176, 132, 44)
CARD = (255, 253, 247)
CARD_LINE = (196, 188, 172)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_text_block(draw, x, y, text, fnt, max_w, leading, color=INK):
    """Draw wrapped text; return the y just below the last line."""
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def kicker(draw, x, y, text, color=RED):
    f = font(SANS_B, 15)
    draw.text((x, y), text.upper(), font=f, fill=color)
    return y + 22


def source_line(draw, x, y, text, max_w=900):
    """Source/date line, shrinking the font if needed to fit max_w."""
    for size in (13, 12, 11):
        f = font(SANS, size)
        if draw.textlength(text, font=f) <= max_w or size == 11:
            break
    draw.text((x, y), text, font=f, fill=MUTED)
    return y + 18


def rule(draw, x0, y, x1, width=2):
    draw.line([(x0, y), (x1, y)], fill=RULE, width=width)


# ---- illustrations (flat vector scenes) ----------------------------

def scene_mine(draw, x, y, w, h):
    """Dusk desert, mountains and a mine headframe at Reko Diq."""
    # sky bands
    bands = [(233, 178, 118), (226, 150, 104), (205, 118, 96), (172, 92, 96)]
    bh = h // 4 + 1
    for i, c in enumerate(bands):
        draw.rectangle([x, y + i * (h // 4), x + w, y + (i + 1) * (h // 4)], fill=c)
    # sun
    cx, cy, r = x + w - 70, y + 52, 30
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(252, 224, 148))
    # far mountains
    draw.polygon([(x, y + h * 0.55), (x + w * 0.25, y + h * 0.30),
                  (x + w * 0.45, y + h * 0.55), (x + w * 0.68, y + h * 0.34),
                  (x + w, y + h * 0.55), (x + w, y + h), (x, y + h)],
                 fill=(122, 78, 84))
    # near ground
    draw.polygon([(x, y + h * 0.72), (x + w * 0.3, y + h * 0.62),
                  (x + w * 0.62, y + h * 0.74), (x + w, y + h * 0.66),
                  (x + w, y + h), (x, y + h)], fill=(94, 62, 52))
    # mine headframe (tower)
    tx, ty = x + int(w * 0.16), y + int(h * 0.30)
    tw, th = 54, int(h * 0.42)
    draw.rectangle([tx, ty, tx + tw, ty + th], outline=(40, 30, 28), width=3)
    draw.line([(tx, ty), (tx + tw, ty + th)], fill=(40, 30, 28), width=3)
    draw.line([(tx + tw, ty), (tx, ty + th)], fill=(40, 30, 28), width=3)
    draw.line([(tx, ty + th // 2), (tx + tw, ty + th // 2)], fill=(40, 30, 28), width=3)
    # wheel on top
    draw.ellipse([tx + tw // 2 - 12, ty - 24, tx + tw // 2 + 12, ty], fill=(40, 30, 28))
    # low buildings
    draw.rectangle([x + int(w * 0.42), y + int(h * 0.66), x + int(w * 0.62), y + int(h * 0.80)],
                   fill=(64, 48, 44))
    draw.rectangle([x + int(w * 0.66), y + int(h * 0.70), x + int(w * 0.84), y + int(h * 0.80)],
                   fill=(80, 58, 50))
    for bx in (0.45, 0.52, 0.58, 0.70, 0.77):
        draw.rectangle([x + int(w * bx), y + int(h * 0.70),
                        x + int(w * bx) + 10, y + int(h * 0.75)], fill=(252, 224, 148))
    # fence posts
    for i in range(7):
        px = x + 12 + i * int(w * 0.14)
        draw.line([(px, y + h - 34), (px, y + h - 12)], fill=(40, 30, 28), width=3)
    draw.line([(x + 8, y + h - 26), (x + w - 8, y + h - 26)], fill=(40, 30, 28), width=2)


def scene_ballot(draw, x, y, w, h):
    """Gambia's marble ballot: drums in flag colours and a marble."""
    draw.rectangle([x, y, x + w, y + h], fill=(16, 92, 66))
    # main drum: tall upright drum with flag-colour bands and a flat lid
    dx, dy, dw, dh = x + int(w * 0.38), y + int(h * 0.30), int(w * 0.20), int(h * 0.56)
    draw.rectangle([dx, dy, dx + dw, dy + dh], fill=(240, 236, 224),
                   outline=(22, 22, 22), width=2)
    draw.rectangle([dx, dy, dx + dw, dy + int(dh * 0.30)], fill=(206, 32, 40))
    draw.rectangle([dx, dy + int(dh * 0.30), dx + dw, dy + int(dh * 0.62)], fill=(28, 66, 168))
    draw.rectangle([dx, dy + int(dh * 0.62), dx + dw, dy + dh], fill=(16, 92, 66))
    draw.rectangle([dx, dy - 10, dx + dw, dy + 2], fill=(250, 247, 238),
                   outline=(22, 22, 22), width=2)
    # slot in the lid
    draw.ellipse([dx + dw // 2 - 12, dy - 7, dx + dw // 2 + 12, dy + 1],
                 fill=(22, 22, 22))
    # falling marble just above the slot
    mx, my = dx + dw // 2, dy - 24
    draw.ellipse([mx - 10, my - 10, mx + 10, my + 10], fill=(250, 247, 238),
                 outline=(22, 22, 22), width=2)
    draw.ellipse([mx - 4, my - 6, mx + 2, my], fill=(180, 180, 180))
    # small second drum at left
    sx, sy, sw, sh = x + int(w * 0.08), y + int(h * 0.48), int(w * 0.11), int(h * 0.36)
    draw.rectangle([sx, sy, sx + sw, sy + sh], fill=(206, 32, 40),
                   outline=(22, 22, 22), width=2)
    draw.rectangle([sx, sy - 8, sx + sw, sy + 2], fill=(250, 247, 238),
                   outline=(22, 22, 22), width=2)
    # small drum at right
    rx, ry, rw, rh = x + int(w * 0.80), y + int(h * 0.52), int(w * 0.10), int(h * 0.32)
    draw.rectangle([rx, ry, rx + rw, ry + rh], fill=(28, 66, 168),
                   outline=(22, 22, 22), width=2)
    draw.rectangle([rx, ry - 8, rx + rw, ry + 2], fill=(250, 247, 238),
                   outline=(22, 22, 22), width=2)


def scene_knesset(draw, x, y, w, h):
    """Knesset-style parliament building under a blue sky."""
    draw.rectangle([x, y, x + w, y + h], fill=(214, 230, 242))
    draw.ellipse([x + w - 46, y + 16, x + w - 14, y + 48], fill=(252, 224, 148))
    # main block
    bx, by, bw, bh = x + int(w * 0.14), y + int(h * 0.42), int(w * 0.72), int(h * 0.40)
    draw.rectangle([bx, by, bx + bw, by + bh], fill=(240, 236, 224),
                   outline=(22, 22, 22), width=2)
    # pediment
    draw.polygon([(bx - 8, by), (bx + bw // 2, by - int(h * 0.20)),
                  (bx + bw + 8, by)], fill=(232, 226, 210), outline=(22, 22, 22))
    # columns
    for i in range(5):
        cx0 = bx + 14 + i * int((bw - 28) / 5)
        draw.rectangle([cx0, by + 8, cx0 + 14, by + bh - 6], fill=(250, 247, 238),
                       outline=(22, 22, 22), width=1)
    # steps
    for i in range(3):
        draw.rectangle([bx - 14 - i * 8, by + bh + i * 8,
                        bx + bw + 14 + i * 8, by + bh + 8 + i * 8],
                       fill=(200, 194, 180))
    # flags
    for fx, fc in ((x + int(w * 0.10), BLUE), (x + int(w * 0.84), BLUE)):
        draw.line([(fx, y + int(h * 0.30)), (fx, y + int(h * 0.52))], fill=(22, 22, 22), width=3)
        draw.polygon([(fx, y + int(h * 0.30)), (fx + 34, y + int(h * 0.34)),
                      (fx, y + int(h * 0.38))], fill=(250, 247, 238), outline=fc)
        draw.line([(fx + 8, y + int(h * 0.335)), (fx + 26, y + int(h * 0.345))],
                  fill=fc, width=2)


def scene_temple(draw, x, y, w, h):
    """Tiered temple tower (gopuram) at dawn over green hills."""
    draw.rectangle([x, y, x + w, y + h], fill=(250, 214, 160))
    draw.ellipse([x + 18, y + 14, x + 50, y + 46], fill=(252, 236, 180))
    draw.polygon([(x, y + h * 0.62), (x + w * 0.35, y + h * 0.48),
                  (x + w * 0.7, y + h * 0.62), (x + w, y + h * 0.52),
                  (x + w, y + h), (x, y + h)], fill=(96, 138, 80))
    # gopuram: stacked shrinking tiers
    cx = x + w // 2
    base_w, base_y = int(w * 0.44), y + int(h * 0.86)
    tiers = 5
    for i in range(tiers):
        tw = base_w - i * int(base_w * 0.16)
        th = int(h * 0.10)
        ty = base_y - (i + 1) * th
        draw.rectangle([cx - tw // 2, ty, cx + tw // 2, ty + th],
                       fill=(196, 84, 52) if i % 2 == 0 else (222, 138, 74),
                       outline=(120, 52, 32), width=1)
    # finial
    draw.polygon([(cx - 10, base_y - tiers * int(h * 0.10)),
                  (cx + 10, base_y - tiers * int(h * 0.10)),
                  (cx, base_y - tiers * int(h * 0.10) - 22)], fill=(176, 132, 44))
    # doorway
    draw.rectangle([cx - 12, base_y - 26, cx + 12, base_y], fill=(60, 32, 26))
    # small trees
    for tx in (x + int(w * 0.08), x + int(w * 0.86)):
        draw.line([(tx, y + int(h * 0.78)), (tx, y + int(h * 0.66))], fill=(60, 90, 50), width=3)
        draw.ellipse([tx - 12, y + int(h * 0.56), tx + 12, y + int(h * 0.70)],
                     fill=(60, 110, 60))


def scene_market(draw, x, y, w, h):
    """Exchange columns with a rising overnight chart line."""
    draw.rectangle([x, y, x + w, y + h], fill=(24, 48, 84))
    # columns
    for i in range(4):
        cx0 = x + 18 + i * int((w - 36) / 4)
        draw.rectangle([cx0, y + int(h * 0.30), cx0 + 16, y + int(h * 0.82)],
                       fill=(214, 206, 188))
        draw.rectangle([cx0 - 4, y + int(h * 0.26), cx0 + 20, y + int(h * 0.30)],
                       fill=(232, 226, 210))
    draw.rectangle([x + 10, y + int(h * 0.82), x + w - 10, y + int(h * 0.88)],
                   fill=(232, 226, 210))
    draw.rectangle([x + 10, y + int(h * 0.20), x + w - 10, y + int(h * 0.26)],
                   fill=(232, 226, 210))
    # rising chart line across the building
    pts = [(x + 16, y + int(h * 0.72)), (x + int(w * 0.30), y + int(h * 0.62)),
           (x + int(w * 0.48), y + int(h * 0.66)), (x + int(w * 0.66), y + int(h * 0.44)),
           (x + int(w * 0.86), y + int(h * 0.30))]
    draw.line(pts, fill=(96, 220, 130), width=4)
    for px, py in pts:
        draw.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(96, 220, 130))
    # arrow head
    ax, ay = pts[-1]
    draw.polygon([(ax, ay - 12), (ax + 16, ay + 2), (ax - 2, ay + 12)], fill=(96, 220, 130))
    # moon (overnight)
    draw.ellipse([x + w - 52, y + 12, x + w - 22, y + 42], fill=(250, 247, 238))
    draw.ellipse([x + w - 44, y + 10, x + w - 18, y + 40], fill=(24, 48, 84))


def scene_chess(draw, x, y, w, h):
    """Chessboard corner with a big king and queen."""
    draw.rectangle([x, y, x + w, y + h], fill=(42, 60, 44))
    # small board on the left
    n = 4
    s = (h - 12) // n
    bx, by = x + 14, y + (h - s * n) // 2
    light, dark = (240, 232, 210), (96, 78, 62)
    for r in range(n):
        for c in range(n):
            fill = light if (r + c) % 2 == 0 else dark
            draw.rectangle([bx + c * s, by + r * s, bx + (c + 1) * s, by + (r + 1) * s],
                           fill=fill)
    draw.rectangle([bx, by, bx + s * n, by + s * n], outline=(22, 22, 22), width=2)
    # big white king on the right
    kx, ky = x + int(w * 0.62), y + h // 2 - 4
    draw.ellipse([kx - 24, ky - 24, kx + 24, ky + 24], fill=(250, 247, 238),
                 outline=(22, 22, 22), width=2)
    draw.text((kx - 11, ky - 17), "K", font=font(SERIF_B, 32), fill=(22, 22, 22))
    # big black queen, overlapping the king's lower right
    qx, qy = x + int(w * 0.86), y + h // 2 + 10
    draw.ellipse([qx - 20, qy - 20, qx + 20, qy + 20], fill=(30, 30, 30),
                 outline=(250, 247, 238), width=2)
    draw.text((qx - 10, qy - 15), "Q", font=font(SERIF_B, 28), fill=(250, 247, 238))

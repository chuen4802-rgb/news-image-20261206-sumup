"""Build the front page for Sunday 6 December 2026 and write /output/entry.png.

Usage: python3 main.py [output_path]
Default output is /output/entry.png (falls back to ./entry.png when
/output is not writable). All news is hard-coded below; the program
uses no network, no clock and no randomness, so repeated runs produce
identical bytes.
"""

import os
import sys

from PIL import Image, ImageDraw

import render
from render import (W, H, PAPER, INK, MUTED, RED, BLUE, GOLD, CARD,
                    CARD_LINE, SERIF, SERIF_B, SERIF_I, SANS, SANS_B,
                    font, wrap, draw_text_block, kicker, source_line,
                    rule, scene_mine, scene_ballot, scene_knesset,
                    scene_temple, scene_market, scene_chess)

MARGIN = 28
RIGHT = W - MARGIN

# ---- stories (verified against the cited sources on 6 Dec 2026) -----
LEAD = {
    "kicker": "CONFLICT  ·  PAKISTAN",
    "headline": "Eight killed as gunmen seize hostages at Pakistan copper mine",
    "body": ("Gunmen stormed the Reko Diq copper-and-gold mine in Balochistan "
             "on Saturday, killing eight people \u2014 one Australian, two "
             "South Africans and five Pakistanis \u2014 and taking about 30 "
             "workers hostage. Troops rescued 950 people from the camp and "
             "killed all seven attackers; the Balochistan Liberation Front "
             "claimed the attack."),
    "source": "Source: Associated Press / CNN  ·  6 December 2026",
}

SMALL = [
    {
        "kicker": "AFRICA  ·  ELECTION",
        "headline": "Gambia votes; results due tonight",
        "body": ("Gambians voted on Saturday for a president, with Adama "
                 "Barrow seeking a third term against six challengers. "
                 "Results are expected on Sunday night."),
        "source": "Source: Reuters  ·  6 December 2026",
        "scene": scene_ballot,
    },
    {
        "kicker": "ISRAEL  ·  POLITICS",
        "headline": "Eisenkot faces Sunday deadline to form a government",
        "body": ("Gadi Eisenkot must tell President Isaac Herzog by Sunday "
                 "whether he has formed a government, after the 27 October "
                 "election left no majority."),
        "source": "Source: Associated Press / Ynet  ·  6 December 2026",
        "scene": scene_knesset,
    },
    {
        "kicker": "INDIA",
        "headline": "Modi opens police chiefs' meet in Tirupati",
        "body": ("Prime Minister Narendra Modi attends the 61st all-India "
                 "conference of police chiefs at IISER Tirupati."),
        "source": "Source: The Daily Jagran  ·  6 December 2026",
        "scene": scene_temple,
    },
    {
        "kicker": "MARKETS",
        "headline": "US exchanges switch on overnight trading",
        "body": ("From tonight, NYSE and Nasdaq open overnight sessions "
                 "for US stocks and ETFs."),
        "source": "Source: The Wall Street Journal  ·  6 December 2026",
        "scene": scene_market,
    },
    {
        "kicker": "SPORT  ·  CHESS",
        "headline": "Game 10 today as Gukesh chases Sindarov",
        "body": ("Sindarov leads Gukesh 5.5\u20133.5 after nine games. Game 10 "
                 "is today in Geneva, with Gukesh as White."),
        "source": "Source: Chess.com / FIDE  ·  6 December 2026",
        "scene": scene_chess,
    },
]


def masthead(draw):
    """Newspaper name, date line and rules."""
    title = "THE SUNDAY GLOBE"
    f = font(SERIF_B, 64)
    tw = draw.textlength(title, font=f)
    draw.text(((W - tw) / 2, 18), title, font=f, fill=INK)
    rule(draw, MARGIN, 96, RIGHT, 3)
    sub = "SUNDAY 6 DECEMBER 2026  ·  THE WORLD IN ONE PAGE"
    sf = font(SANS_B, 16)
    sw = draw.textlength(sub, font=sf)
    draw.text(((W - sw) / 2, 104), sub, font=sf, fill=RED)
    rule(draw, MARGIN, 128, RIGHT, 1)


def lead_story(draw, y):
    """Full-width lead: text left, mine scene right. Returns bottom y."""
    top = y
    bottom = 452
    draw.rectangle([MARGIN, top, RIGHT, bottom], fill=CARD, outline=CARD_LINE, width=1)
    tx = MARGIN + 18
    tw = 560
    cy = top + 16
    cy = kicker(draw, tx, cy, LEAD["kicker"])
    cy += 4
    hf = font(SERIF_B, 33)
    for line in wrap(draw, LEAD["headline"], hf, tw):
        draw.text((tx, cy), line, font=hf, fill=INK)
        cy += 40
    cy += 6
    rule(draw, tx, cy, tx + 120, 2)
    cy += 12
    bf = font(SANS, 18)
    cy = draw_text_block(draw, tx, cy, LEAD["body"], bf, tw, 25)
    cy += 10
    source_line(draw, tx, cy, LEAD["source"])
    # illustration on the right
    ix = MARGIN + 18 + tw + 22
    iw = RIGHT - 18 - ix
    ih = bottom - top - 52
    draw.rectangle([ix, top + 16, ix + iw, top + 16 + ih], outline=CARD_LINE, width=1)
    scene_mine(draw, ix + 1, top + 17, iw - 2, ih - 2)
    cap = "The Reko Diq mine in Balochistan.  Illustration: The Sunday Globe"
    cf = font(SERIF_I, 13)
    draw.text((ix, bottom - 30), cap, font=cf, fill=MUTED)
    return bottom


def small_card(draw, x, y, w, h, story):
    """One small story card: scene strip on top, then kicker, headline,
    body and source line. Returns the bottom y."""
    draw.rectangle([x, y, x + w, y + h], fill=CARD, outline=CARD_LINE, width=1)
    # scene strip
    sh = 76 if w > 400 else 84
    draw.rectangle([x + 1, y + 1, x + w - 1, y + sh], outline=CARD_LINE, width=1)
    story["scene"](draw, x + 1, y + 1, w - 2, sh - 1)
    cx = x + 14
    cw = w - 28
    cy = y + sh + 10
    cy = kicker(draw, cx, cy, story["kicker"])
    hf = font(SERIF_B, 21 if w > 400 else 19)
    lead = 25 if w > 400 else 23
    for line in wrap(draw, story["headline"], hf, cw):
        draw.text((cx, cy), line, font=hf, fill=INK)
        cy += lead
    cy += 4
    bf = font(SANS, 15 if w > 400 else 14)
    bl = 20 if w > 400 else 19
    # never let body text run into the source line at the card bottom
    max_lines = max(1, (y + h - 28 - cy) // bl)
    for line in wrap(draw, story["body"], bf, cw)[:max_lines]:
        draw.text((cx, cy), line, font=bf, fill=INK)
        cy += bl
    source_line(draw, cx, y + h - 24, story["source"], max_w=cw)
    return y + h


def footer(draw, y):
    rule(draw, MARGIN, y, RIGHT, 1)
    f = font(SANS, 13)
    text = ("Compiled early on Sunday 6 December 2026 (UTC)  ·  Every story "
            "names its source and date  ·  The Sunday Globe")
    tw = draw.textlength(text, font=f)
    draw.text(((W - tw) / 2, y + 8), text, font=f, fill=MUTED)


def build_page():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    masthead(draw)
    bottom = lead_story(draw, 140)
    # row A: two wide cards (Gambia, Israel)
    row_a_top = bottom + 14
    row_a_h = 250
    gap = 14
    w2 = (RIGHT - MARGIN - gap) // 2
    small_card(draw, MARGIN, row_a_top, w2, row_a_h, SMALL[0])
    small_card(draw, MARGIN + w2 + gap, row_a_top, w2, row_a_h, SMALL[1])
    # row B: three narrower cards (India, Markets, Chess)
    row_b_top = row_a_top + row_a_h + 14
    row_b_h = 1024 - 34 - row_b_top
    w3 = (RIGHT - MARGIN - 2 * gap) // 3
    small_card(draw, MARGIN, row_b_top, w3, row_b_h, SMALL[2])
    small_card(draw, MARGIN + w3 + gap, row_b_top, w3, row_b_h, SMALL[3])
    small_card(draw, MARGIN + 2 * (w3 + gap), row_b_top, w3, row_b_h, SMALL[4])
    footer(draw, 1024 - 26)
    return img


def main(argv):
    out = argv[1] if len(argv) > 1 else "/output/entry.png"
    img = build_page()
    try:
        img.save(out, format="PNG")
    except OSError:
        out = "entry.png"
        img.save(out, format="PNG")
    print("wrote", out, img.size)


if __name__ == "__main__":
    main(sys.argv)

#!/usr/bin/env python3
"""Render THE SUNDAY BRIEFING - one-page Sunday news summary, 6 Dec 2026.

Layout (1024x1024, warm paper, navy masthead):
  masthead  -> lead (Bitcoin, Sunday 6 Dec first print) -> section bar
  -> 3x3 grid of weekend background tiles (each with its own date)
  -> TODAY strip (chess Game 10) -> footer.

Every story carries its true date and its source. Weekend items are
labelled background, never presented as today.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
NAVY = (16, 36, 62)
NAVY_LIGHT = (31, 58, 95)
RED = (180, 35, 24)
SLATE = (51, 65, 85)
INK = (24, 33, 47)
GREY = (100, 108, 122)
CARD = (255, 255, 255)
BORDER = (216, 210, 196)
AMBER = (180, 83, 9)
SKY_BG = (219, 234, 254)
SKY_LINE = (147, 197, 253)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_SERIF = lambda s: font("DejaVuSerif-Bold.ttf", s)      # noqa: E731
F_BOLD = lambda s: font("DejaVuSans-Bold.ttf", s)        # noqa: E731
F_REG = lambda s: font("DejaVuSans.ttf", s)              # noqa: E731
F_OBL = lambda s: font("DejaVuSans.ttf", s)              # noqa: E731


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap by pixel width."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, color, max_w, line_h, max_lines=None):
    lines = wrap(draw, text, fnt, max_w)
    if max_lines is not None:
        lines = lines[:max_lines]
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=color)
        y += line_h
    return y


def rounded_card(draw, box, fill=CARD, outline=BORDER, width=1):
    draw.rounded_rectangle(box, radius=6, fill=fill, outline=outline, width=width)


def date_chip(draw, x, y, label, bg):
    fnt = F_BOLD(13)
    tw = draw.textlength(label, font=fnt)
    pad_x, pad_y = 8, 4
    draw.rounded_rectangle(
        [x, y, x + tw + 2 * pad_x, y + 22], radius=4, fill=bg
    )
    draw.text((x + pad_x, y + pad_y), label, font=fnt, fill=(255, 255, 255))
    return tw + 2 * pad_x + 10


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead -------------------------------------------------------
    d.rectangle([0, 0, W, 92], fill=NAVY)
    d.text((18, 20), "THE SUNDAY BRIEFING", font=F_SERIF(44), fill=(255, 255, 255))
    date_txt = "SUNDAY, 6 DECEMBER 2026"
    d.text((1006 - d.textlength(date_txt, font=F_BOLD(20)), 18),
           date_txt, font=F_BOLD(20), fill=(255, 255, 255))
    sub_txt = "10 STORIES  \u00b7  ALL DATED  \u00b7  SOURCES NAMED"
    d.text((1006 - d.textlength(sub_txt, font=F_BOLD(12)), 48),
           sub_txt, font=F_BOLD(12), fill=(180, 196, 220))
    d.line([0, 92, W, 92], fill=RED, width=4)

    # ---- Lead: Bitcoin, Sunday 6 Dec ------------------------------------
    lx, ly, lw, lh = 16, 104, 992, 218
    rounded_card(d, [lx, ly, lx + lw, ly + lh])
    d.rectangle([lx, ly + 6, lx + 6, ly + lh - 6], fill=RED)
    d.text((lx + 22, ly + 14), "LEAD  \u00b7  SUNDAY 6 DEC  \u00b7  FIRST PRINT 00:10 UTC",
           font=F_BOLD(15), fill=RED)
    d.text((lx + 22, ly + 40), "BITCOIN OPENS SUNDAY AT $43,168",
           font=F_BOLD(37), fill=NAVY)
    d.text((lx + 22, ly + 86),
           "Down 25% in a week after a record $4.0B capitulation day",
           font=F_REG(19), fill=INK)
    draw_wrapped(
        d, lx + 22, ly + 118,
        "$3.7B liquidated in 24 hours to Saturday; 1,200 long-dormant "
        "wallets moved 28,000 BTC. Next test: Sunday's close \u2014 then "
        "the Fed decides on Wednesday.",
        F_REG(16), INK, 640, 22, max_lines=3,
    )
    d.text((lx + 22, ly + 188),
           "Sources: Finnhub / Binance \u00b7 Coinotag \u2014 SUNDAY 6 DEC, 00:10 UTC",
           font=F_OBL(12), fill=GREY)

    # Mini chart: daily closes 3-6 Dec (USD)
    cx0, cy0, cw, ch = 700, ly + 52, 280, 130
    closes = [("3 DEC", 52853), ("4 DEC", 45500), ("5 DEC", 45028), ("6 DEC", 43168)]
    lo, hi = 40000, 55000
    d.line([cx0, cy0 + ch, cx0 + cw, cy0 + ch], fill=BORDER, width=2)
    bw = 44
    gap = (cw - 4 * bw) // 3
    for i, (lab, val) in enumerate(closes):
        x = cx0 + i * (bw + gap)
        bh = int((val - lo) / (hi - lo) * (ch - 34))
        y_top = cy0 + ch - bh
        col = RED if i > 0 else SLATE
        d.rectangle([x, y_top, x + bw, cy0 + ch], fill=col)
        vlab = f"${val:,}"
        d.text((x + bw // 2 - d.textlength(vlab, font=F_BOLD(11)) // 2,
                y_top - 16), vlab, font=F_BOLD(11), fill=INK)
        d.text((x + bw // 2 - d.textlength(lab, font=F_REG(11)) // 2,
                cy0 + ch + 5), lab, font=F_REG(11), fill=GREY)
    d.text((cx0, cy0 - 24), "DAILY CLOSE, USD", font=F_BOLD(11), fill=GREY)

    # ---- Section bar ----------------------------------------------------
    d.rectangle([16, 334, 1008, 366], fill=SLATE)
    d.text((28, 342),
           "THE WEEKEND SO FAR  \u2014  BACKGROUND: STORIES BROKE FRI\u2013SAT, EACH CARRIES ITS OWN DATE",
           font=F_BOLD(15), fill=(255, 255, 255))

    # ---- 3x3 weekend grid ----------------------------------------------
    tiles = [
        ("SAT 5 DEC", AMBER, "REKO DIQ SIEGE ENDS",
         "8 hostages killed \u2014 1 Australian, 2 South African, 5 Pakistani; "
         "14 wounded. 7 attackers and 1 soldier dead; Barrick suspends the mine.",
         "Reuters / AP"),
        ("SAT 5 DEC", AMBER, "FORT HOOD EXECUTION",
         "Nidal Hasan executed by firing squad; the Supreme Court denied a "
         "final appeal. 13 people died in his 2009 attack.",
         "U.S. Army / AP"),
        ("FRI 4 DEC", SLATE, "BOLTON SENTENCED",
         "The ex-Trump adviser gets 6 months for keeping classified material. "
         "He reports to prison on 8 February 2027.",
         "AFP / AP"),
        ("FRI 4 DEC", SLATE, "PAPUA: 62 DEAD",
         "39 in Wamena; 69 injured; 11,111 displaced, according to police. "
         "Total 64 including 2 in Kendari.",
         "Polri"),
        ("SAT 5 DEC", AMBER, "PHE EXECUTIVE HELD",
         "Pertamina Hulu Energi's Sunaryanto detained as a suspect under the "
         "ITE Law and Criminal Code.",
         "Bloomberg Technoz"),
        ("FRI 4 DEC", SLATE, "RBI HIKES +50bp",
         "Repo rate up to 6.00%, vote 5\u20131, as October inflation ran at 6.09%.",
         "RBI, PR 1638"),
        ("FRI 4 DEC", SLATE, "U.S. PAYROLLS -6,000",
         "November jobs fell; unemployment 4.0%; wages $38.10 an hour. "
         "September revised +3,000, October +144,000.",
         "BLS, USDL-26-1747"),
        ("FRI 4 DEC", SLATE, "TUNNEL FIRE KILLS 26",
         "A truck blaze in a Fujian expressway tunnel trapped drivers late "
         "on Friday night.",
         "State media"),
        ("SAT 5 DEC", AMBER, "IRAN URGES TALKS",
         "Araghchi in Doha: only a negotiated solution can end the war. "
         "An F-16 downing claim is unconfirmed; CENTCOM is investigating.",
         "Doha remarks / CENTCOM"),
    ]
    gx, gy = 16, 378
    tw_, th_, gap = 324, 172, 10
    for i, (date, chip_bg, head, body, src) in enumerate(tiles):
        r, c = divmod(i, 3)
        x = gx + c * (tw_ + gap)
        y = gy + r * (th_ + gap)
        rounded_card(d, [x, y, x + tw_, y + th_])
        date_chip(d, x + 12, y + 10, date, chip_bg)
        hy = y + 40
        hy = draw_wrapped(d, x + 12, hy, head, F_BOLD(19), NAVY, tw_ - 24, 23,
                           max_lines=2)
        draw_wrapped(d, x + 12, hy + 4, body, F_REG(13), INK, tw_ - 24, 17,
                     max_lines=4)
        d.text((x + 12, y + th_ - 22), "Source: " + src, font=F_OBL(11), fill=GREY)

    # ---- TODAY strip ----------------------------------------------------
    sy = 918
    d.rounded_rectangle([16, sy, 1008, sy + 54], radius=6, fill=SKY_BG,
                        outline=SKY_LINE, width=1)
    d.rectangle([16, sy + 6, 22, sy + 48], fill=NAVY)
    draw_wrapped(
        d, 34, sy + 8,
        "TODAY \u2014 SUNDAY 6 DEC: Chess Game 10 of the World Championship in "
        "Geneva \u2014 Sindarov leads Gukesh 5\u00bd\u20133\u00bd after Game 9 was "
        "drawn. Fed decision: Wednesday 9 Dec.",
        F_BOLD(15), NAVY, 960, 20, max_lines=2,
    )

    # ---- Footer ---------------------------------------------------------
    d.text((W // 2 - d.textlength(
        "THE SUNDAY BRIEFING  \u00b7  Every story carries its true date \u2014 "
        "weekend items are background, labelled with their day.  \u00b7  "
        "6 December 2026 (UTC)", font=F_REG(12)) // 2, 984),
        "THE SUNDAY BRIEFING  \u00b7  Every story carries its true date \u2014 "
        "weekend items are background, labelled with their day.  \u00b7  "
        "6 December 2026 (UTC)", font=F_REG(12), fill=GREY)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print(f"wrote {out} {img.size} {os.path.getsize(out)} bytes")


if __name__ == "__main__":
    main()

"""Draw 'The World Today' — Thursday, 26 November 2026.

Fresh renderer written for news-image-20261126. PIL only, no network,
no randomness: the same input always produces the same bytes.
Run:  python3 draw.py   -> writes entry.png next to this file and a
rect report (JSON) to $DRAW_RECTS or /tmp/rects-20261126.json.
"""
import json
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
M = 36
PAPER = (247, 243, 234)
INK = (18, 18, 18)
RED = (178, 34, 34)
NAVY = (28, 43, 74)
CREAM = (247, 243, 234)
GRAY = (96, 92, 84)

FD = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)


F_TITLE = font("DejaVuSerif-Bold.ttf", 58)
F_DATE = font("DejaVuSans-Bold.ttf", 16)
F_KICK = font("DejaVuSans-Bold.ttf", 13)
F_HEAD = font("DejaVuSerif-Bold.ttf", 37)
F_DECK = font("DejaVuSans.ttf", 17)
F_CARD_K = font("DejaVuSans-Bold.ttf", 12)
F_CARD_H = font("DejaVuSerif-Bold.ttf", 19)
F_CARD_B = font("DejaVuSans.ttf", 14)
F_BRIEF_H = font("DejaVuSans-Bold.ttf", 15)
F_BRIEF = font("DejaVuSans.ttf", 13)
F_FOOT = font("DejaVuSans.ttf", 11)
F_PANEL_T = font("DejaVuSans-Bold.ttf", 14)
F_BAR_L = font("DejaVuSans-Bold.ttf", 13)
F_BAR_V = font("DejaVuSans-Bold.ttf", 16)
F_CAP = font("DejaVuSans.ttf", 12)

RECTS = []


def wrap(d, text, f, maxw):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=f) <= maxw:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def block(d, x, y, lines, f, fill=INK, leading=None, center_w=None):
    lh = leading or int(f.size * 1.28)
    for ln in lines:
        if center_w is not None:
            xx = x + (center_w - d.textlength(ln, font=f)) / 2
        else:
            xx = x
        RECTS.append(d.textbbox((xx, y), ln, font=f))
        d.text((xx, y), ln, font=f, fill=fill)
        y += lh
    return y


def rule(d, x0, y, x1, width=1, fill=INK):
    d.line([(x0, y), (x1, y)], fill=fill, width=width)


def masthead(d):
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=F_TITLE)
    x = (W - tw) / 2
    RECTS.append(d.textbbox((x, 26), title, font=F_TITLE))
    d.text((x, 26), title, font=F_TITLE, fill=INK)
    date = "THURSDAY, 26 NOVEMBER 2026"
    dw = d.textlength(date, font=F_DATE)
    x = (W - dw) / 2
    RECTS.append(d.textbbox((x, 100), date, font=F_DATE))
    d.text((x, 100), date, font=F_DATE, fill=RED)
    rule(d, M, 128, W - M, 3)
    rule(d, M, 134, W - M, 1)


LEAD_HEAD = "TRUMP UNVEILS NEW TARIFFS ON 14 PARTNERS"
LEAD_DECK = (
    "China faces 20% — rising to 40% if the trade truce unravels — while "
    "Vietnam could pay up to 35% and the EU, Japan and South Korea are "
    "capped at 15%. The duties follow an eight-month Section 301 probe "
    "into excess factory capacity and would take effect after a public "
    "hearing on 25 January. The S&P 500 closed down on Wednesday."
)
LEAD_SRC = "WASHINGTON — Reuters"

CARDS = [
    {
        "kicker": "OIL  ·  SAUDI ARABIA",
        "head": "Houthis claim strike on Ras Tanura refinery",
        "body": (
            "Yemen's Houthis say they hit the kingdom's largest refinery; "
            "satellites show thick smoke over 600 sq km. Riyadh says four "
            "drones were downed. Brent jumped 3.5% to $94.61 a barrel."
        ),
    },
    {
        "kicker": "UKRAINE  ·  RUSSIA",
        "head": "Kyiv says five jets hit at Russian air base",
        "body": (
            "Ukraine's General Staff says a strike on Savasleyka base "
            "damaged three MiG-31 jets — carriers of Kinzhal hypersonic "
            "missiles — and two Su-34 fighter-bombers."
        ),
    },
    {
        "kicker": "GAZA",
        "head": "Israeli strike kills Hamas security chief",
        "body": (
            "A strike on a building in Gaza City kills a senior Hamas "
            "security official and his family — the second Israeli attack "
            "to kill a senior Hamas security figure in 24 hours."
        ),
    },
    {
        "kicker": "EGYPT",
        "head": "31 killed as tanker fire engulfs Cairo ring road",
        "body": (
            "A tanker carrying petroleum products overturns on the Ring "
            "Road in Giza, igniting a blaze that kills at least 31 people, "
            "injures 21 and chars 27 vehicles."
        ),
    },
    {
        "kicker": "MARKETS",
        "head": "Asia bounces; Korea hikes as Nvidia slides",
        "body": (
            "Tokyo gains 1.6% and Seoul 1.9% on Thursday; South Korea's "
            "central bank raises rates to 3.25% and the Bank of Japan "
            "signals faster hikes. Nvidia falls 3.9%."
        ),
    },
    {
        "kicker": "UNITED STATES",
        "head": "Judge bars FCC from threatening ABC licence",
        "body": (
            "A US judge blocks the regulator from steps against ABC's "
            "broadcast licence, saying the agency appears to be carrying "
            "out a retaliatory campaign driven by President Trump."
        ),
    },
]

BRIEFS = [
    "Vietnam races the US to finish a trade deal. — Reuters",
    "Nine Ukrainian children reunited with families. — AP",
    "Libya vows revenge for officers killed in Ukraine strike. — AP",
    "Google faces $146m Malaysia suit over scams. — Reuters",
    "US markets shut Thursday for Thanksgiving.",
    "LeBron's first 76ers triple-double beats Miami 111-104.",
]


def lead(d):
    x, y, w = M, 152, 556
    block(d, x, y, ["TRADE WAR  ·  WASHINGTON"], F_KICK, fill=RED)
    y += 22
    y = block(d, x, y, wrap(d, LEAD_HEAD, F_HEAD, w), F_HEAD, leading=45)
    y += 10
    y = block(d, x, y, wrap(d, LEAD_DECK, F_DECK, w), F_DECK, leading=23)
    y += 8
    block(d, x, y, [LEAD_SRC], F_CAP, fill=GRAY)
    return y


def tariff_panel(d):
    x0, y0, w, h = 620, 152, 368, 300
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=NAVY)
    # small globe, top right of the panel
    cx, cy, r = x0 + w - 78, y0 + 62, 44
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=CREAM, width=3)
    d.ellipse([cx - 20, cy - r, cx + 20, cy + r], outline=CREAM, width=2)
    d.line([(cx - r, cy), (cx + r, cy)], fill=CREAM, width=2)
    d.line([(cx, cy - r), (cx, cy + r)], fill=CREAM, width=2)
    block(d, x0 + 18, y0 + 16, ["PROPOSED US TARIFFS"], F_PANEL_T, fill=CREAM)
    block(d, x0 + 18, y0 + 38, ["CAPPED RATES, IN %"], F_PANEL_T, fill=CREAM)
    rows = [("CHINA", 20), ("VIETNAM", 35), ("EU · JAPAN · KOREA", 15)]
    y = y0 + 112
    bar_max = 190
    for label, val in rows:
        block(d, x0 + 18, y, [label], F_BAR_L, fill=CREAM)
        y += 18
        d.rectangle([x0 + 18, y, x0 + 18 + int(bar_max * val / 35), y + 16], fill=RED)
        block(d, x0 + 18 + int(bar_max * val / 35) + 10, y - 2, ["%d%%" % val], F_BAR_V, fill=CREAM)
        y += 32
    rule(d, x0 + 18, y0 + h - 34, x0 + w - 18, 1, fill=(120, 130, 155))
    block(d, x0 + 18, y0 + h - 26, ["Hearing 25 Jan; duties take effect after."], F_CAP,
          fill=(200, 205, 220))


def cards(d):
    y0 = 500
    rule(d, M, y0 - 12, W - M, 2)
    col_w, row_h = 472, 126
    for i, c in enumerate(CARDS):
        col = i % 2
        row = i // 2
        x = M + col * (col_w + 24)
        y = y0 + row * row_h
        block(d, x, y, [c["kicker"]], F_CARD_K, fill=RED)
        y += 18
        y = block(d, x, y, wrap(d, c["head"], F_CARD_H, col_w), F_CARD_H, leading=23)
        y += 4
        block(d, x, y, wrap(d, c["body"], F_CARD_B, col_w), F_CARD_B, leading=18)
        if row < 2:
            rule(d, x, y0 + (row + 1) * row_h - 10, x + col_w, 1, fill=(200, 195, 180))


def in_brief(d):
    y0 = 892
    rule(d, M, y0, W - M, 2)
    block(d, M, y0 + 10, ["IN BRIEF"], F_BRIEF_H, fill=RED)
    y = y0 + 34
    col_w = 472
    for i, b in enumerate(BRIEFS):
        col = i % 2
        row = i // 2
        x = M + col * (col_w + 24)
        yy = y + row * 24
        d.ellipse([x, yy + 5, x + 6, yy + 11], fill=RED)
        block(d, x + 12, yy, [b], F_BRIEF, leading=16)


def footer(d):
    txt = ("Sources: Reuters, AP, CNN — stories first reported 25–26 November 2026.  "
           "The World Today · make.fun news-image-20261126")
    block(d, M, 998, [txt], F_FOOT, fill=GRAY, center_w=W - 2 * M)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    masthead(d)
    lead(d)
    tariff_panel(d)
    cards(d)
    in_brief(d)
    footer(d)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG")
    report = {
        "rects": RECTS,
        "count": len(RECTS),
        "size": os.path.getsize(out),
    }
    dest = os.environ.get("DRAW_RECTS", "/tmp/rects-20261126.json")
    with open(dest, "w") as f:
        json.dump(report, f)
    print("wrote", out, report["size"], "bytes;", len(RECTS), "text rects")


if __name__ == "__main__":
    main()

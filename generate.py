#!/usr/bin/env python3
"""Draw the front page for Saturday 5 December 2026 as a 1024x1024 PNG.

A newspaper front page, "THE WORLD IN ONE DAY": masthead and date on top,
the F-16 lead story with a small drawn illustration, then a two-column grid
of 32 short news items grouped by region, and a sources footer.

Deterministic: no network, no clock, no randomness. Running it twice
produces byte-identical output. Run: python3 generate.py
"""

import os

from PIL import Image, ImageDraw, ImageFont

WIDTH, HEIGHT = 1024, 1024
PAPER = (247, 242, 231)
INK = (20, 20, 20)
MUTED = (72, 72, 72)
RED = (139, 26, 26)
NAVY = (22, 50, 79)
SEA = (31, 78, 121)
SKY = (188, 214, 232)
JET = (45, 48, 52)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_BOLD = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")

F_TITLE = ImageFont.truetype(SERIF_BOLD, 54)
F_DATE = ImageFont.truetype(SANS_BOLD, 26)
F_KICKER = ImageFont.truetype(SANS_BOLD, 13)
F_LEAD_HEAD = ImageFont.truetype(SERIF_BOLD, 34)
F_DECK = ImageFont.truetype(SANS, 15)
F_SECTION = ImageFont.truetype(SANS_BOLD, 15)
F_HEAD = ImageFont.truetype(SANS_BOLD, 15)
F_SUMM = ImageFont.truetype(SANS, 13)
F_LABEL = ImageFont.truetype(SANS_BOLD, 13)
F_FOOTER = ImageFont.truetype(SANS, 13)

MARGIN = 16
COL_W = 488
ITEM_PITCH = 36

# (section name, [(headline, one-line summary), ...])
SECTIONS_LEFT = [
    ("MIDDLE EAST", [
        ("Hackers hit US prisons",
         "Iran-linked Handala stole jail inmate data and sent bomb threats."),
        ("Six killed near Syria zone",
         "Israeli forces killed six armed suspects near a security zone."),
        ("Christmas tree lit in Taybeh",
         "Village lit its tree days after settlers set fire to a church."),
        ("Qatar emir, Trump talk security",
         "The two leaders discussed maritime security and Gaza."),
        ("Rains flood Gaza camps",
         "Heavy rains flooded camps sheltering displaced families in Gaza."),
    ]),
    ("AMERICAS", [
        ("Bolton gets 6 months in prison",
         "Ex-Trump adviser sentenced for mishandling classified information."),
        ("Waltz named press secretary",
         "Trump picks UN Ambassador Mike Waltz as next press secretary."),
        ("Leaflets dropped over Cuba",
         "Leaflets dropped over Cuba in a reported US operation."),
        ("Man shot by ICE officer in Texas",
         "A man was shot by an ICE officer in Texas and is in hospital."),
        ("Judge blocks refugee detention",
         "Judge struck down a Trump policy on detaining lawful refugees."),
        ("Storm floods Southern California",
         "Emergency declared in Los Angeles and Ventura counties."),
        ("Democrats win 260 House seats",
         "Their most House seats since 1990."),
    ]),
    ("EUROPE", [
        ("Envoys head to Moscow, Dublin",
         "US envoys travel on after Abu Dhabi Ukraine talks end with no deal."),
        ("Kyiv mall strike kills 4",
         "Russian strike on a Kyiv mall killed 4 and injured 7 or more."),
        ("Germany summons Russian envoy",
         "Drone attack damaged the German embassy in Kyiv."),
        ("Blast kills 5 at Sarov centre",
         "Blast at a Russian nuclear weapons centre killed 5 employees."),
    ]),
]

SECTIONS_RIGHT = [
    ("ASIA-PACIFIC", [
        ("Papua unrest toll rises to 62",
         "Death toll rose after the independence anniversary unrest."),
        ("Tunnel fire kills 26 in China",
         "A fire in a Chinese traffic tunnel killed 26 people."),
        ("Hostages taken at Reko Diq mine",
         "Militants took foreign hostages at a Barrick mine in Pakistan."),
        ("Three guilty of Abby Choi murder",
         "Hong Kong jury convicted three men of murdering Abby Choi."),
        ("India raises key rate to 6%",
         "Central bank raised its key rate by 50 basis points."),
    ]),
    ("TECH & MARKETS", [
        ("US payrolls fell 6,000 in Nov.",
         "Jobs fell 6,000 in November, against a forecast rise of 90,000."),
        ("Nasdaq falls 2.37%",
         "Nasdaq dropped 2.37% and the S&P 500 fell 1.47%."),
        ("Nvidia delays quarterly filing",
         "Nvidia fell 7.8%, delayed its 10-Q and disclosed material weaknesses."),
        ("Bitcoin breaks below $50,000",
         "Bitcoin fell below $50,000 for the first time since August 2024."),
        ("TSMC pledges $100B more in US",
         "TSMC pledged $100B more US investment; Trump says US leads AI race."),
        ("King Charles sets out AI rules",
         "King Charles III and tech leaders unveiled principles on AI risks."),
    ]),
    ("WORLD", [
        ("UN seeks $2.8B for Horn of Africa",
         "UN appealed for aid as hunger and famine risk grow in the region."),
        ("El Nino may run into 2027",
         "WMO warned a powerful El Nino could continue into 2027."),
        ("Putin to skip Trump-hosted G20",
         "Putin will skip the Florida G20; Lavrov will lead the delegation."),
        ("Boat sinks off Tunisia, 23 dead",
         "Twenty-three African migrants died after their boat sank off Tunisia."),
        ("Duterte testifies at ICC",
         "Ex-president Rodrigo Duterte gave testimony at the ICC."),
    ]),
]

LEAD_DECK = (
    "A US fighter jet crashed near the Strait of Hormuz on Saturday. "
    "The pilot was rescued by a US drone boat and is in good shape, "
    "President Trump confirmed. The cause of the crash has not been confirmed."
)


def fit_text(draw, text, font, max_w):
    """Shorten text with an ellipsis so it fits max_w pixels on one line."""
    if draw.textlength(text, font=font) <= max_w:
        return text
    ell = "..."
    while text and draw.textlength(text + ell, font=font) > max_w:
        text = text[:-1]
    return text + ell


def wrap_text(draw, text, font, max_w):
    """Wrap text into lines no wider than max_w pixels."""
    lines = []
    current = ""
    for word in text.split(" "):
        trial = (current + " " + word).strip()
        if draw.textlength(trial, font=font) <= max_w:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def centred(draw, y, text, font, fill, cx=WIDTH // 2):
    w = draw.textlength(text, font=font)
    draw.text((cx - w / 2, y), text, font=font, fill=fill)


def draw_masthead(draw):
    centred(draw, 6, "THE WORLD IN ONE DAY", F_TITLE, INK)
    draw.line([(MARGIN, 68), (WIDTH - MARGIN, 68)], fill=INK, width=2)
    draw.line([(MARGIN, 72), (WIDTH - MARGIN, 72)], fill=INK, width=1)
    centred(draw, 78, "SATURDAY, 5 DECEMBER 2026", F_DATE, RED)
    draw.line([(MARGIN, 110), (WIDTH - MARGIN, 110)], fill=INK, width=2)


def draw_illustration(draw, x0, y0, x1, y1):
    """Simple geometric scene: sky, jet, sea and a drone boat."""
    draw.rectangle([x0, y0, x1, y0 + 110], fill=SKY)
    draw.ellipse([x0 + 34, y0 + 24, x0 + 104, y0 + 42], fill=(255, 255, 255))
    draw.ellipse([x0 + 164, y0 + 12, x0 + 234, y0 + 30], fill=(255, 255, 255))
    draw.ellipse([x0 + 280, y0 + 28, x0 + 306, y0 + 54], fill=(242, 208, 107))
    # Jet silhouette, nose to the right, with a short smoke trail.
    draw.line([(x0 + 8, y0 + 82), (x0 + 38, y0 + 76)], fill=(150, 150, 150), width=3)
    jet = [
        (x0 + 184, y0 + 66), (x0 + 44, y0 + 56), (x0 + 52, y0 + 42),
        (x0 + 62, y0 + 56), (x0 + 44, y0 + 60), (x0 + 44, y0 + 84),
        (x0 + 116, y0 + 90), (x0 + 174, y0 + 74),
    ]
    draw.polygon(jet, fill=JET)
    # Sea with wave lines.
    draw.rectangle([x0, y0 + 111, x1, y0 + 151], fill=SEA)
    for wy in (y0 + 122, y0 + 134, y0 + 146):
        draw.arc([x0 + 12, wy, x0 + 92, wy + 14], 180, 360,
                 fill=(255, 255, 255), width=2)
        draw.arc([x0 + 200, wy, x0 + 280, wy + 14], 180, 360,
                 fill=(255, 255, 255), width=2)
    # Drone boat: low hull, cabin, mast and wake.
    draw.polygon([(x0 + 212, y0 + 124), (x0 + 320, y0 + 124),
                  (x0 + 312, y0 + 140), (x0 + 220, y0 + 140)], fill=(30, 30, 34))
    draw.rectangle([x0 + 256, y0 + 112, x0 + 280, y0 + 124], fill=(30, 30, 34))
    draw.line([(x0 + 268, y0 + 112), (x0 + 268, y0 + 98)], fill=(30, 30, 34), width=3)
    draw.line([(x0 + 258, y0 + 98), (x0 + 278, y0 + 98)], fill=(30, 30, 34), width=3)
    draw.line([(x0 + 196, y0 + 132), (x0 + 212, y0 + 130)], fill=(255, 255, 255), width=2)
    draw.line([(x0 + 196, y0 + 138), (x0 + 212, y0 + 136)], fill=(255, 255, 255), width=2)
    # Caption strip.
    draw.rectangle([x0, y0 + 152, x1, y1], fill=NAVY)
    centred(draw, y0 + 157, "THE STRAIT OF HORMUZ", F_LABEL,
            (255, 255, 255), cx=(x0 + x1) // 2)
    draw.rectangle([x0, y0, x1, y1], outline=INK, width=2)


def draw_lead(draw):
    draw.text((MARGIN, 120), "LEAD STORY", font=F_KICKER, fill=RED)
    draw.text((MARGIN, 138), "F-16 GOES DOWN NEAR", font=F_LEAD_HEAD, fill=INK)
    draw.text((MARGIN, 176), "STRAIT OF HORMUZ", font=F_LEAD_HEAD, fill=INK)
    lines = wrap_text(draw, LEAD_DECK, F_DECK, 624)
    y = 222
    for line in lines:
        draw.text((MARGIN, y), line, font=F_DECK, fill=INK)
        y += 19
    draw_illustration(draw, 656, 116, 1008, 292)
    draw.line([(MARGIN, 300), (WIDTH - MARGIN, 300)], fill=INK, width=1)


def draw_column(draw, x, y, sections):
    # Layout budget per column: 3 section headers (24 px + 5 px gap each),
    # items at a 36 px pitch (15 px headline + 13 px summary), 8 px between
    # sections. All headlines and summaries were sized to fit one line at
    # COL_W - 12 px; fit_text only guards against an over-long string.
    for name, items in sections:
        draw.rectangle([x, y, x + COL_W, y + 24], fill=NAVY)
        draw.text((x + 10, y + 4), name, font=F_SECTION, fill=(255, 255, 255))
        y += 24 + 5
        for head, summ in items:
            draw.rectangle([x, y + 6, x + 6, y + 12], fill=RED)
            draw.text((x + 12, y),
                      fit_text(draw, head, F_HEAD, COL_W - 12),
                      font=F_HEAD, fill=INK)
            draw.text((x + 12, y + 17),
                      fit_text(draw, summ, F_SUMM, COL_W - 12),
                      font=F_SUMM, fill=MUTED)
            y += ITEM_PITCH
        y += 8
    return y


def draw_grid(draw):
    draw_column(draw, MARGIN, 302, SECTIONS_LEFT)
    draw_column(draw, 520, 302, SECTIONS_RIGHT)


def draw_footer(draw):
    draw.line([(MARGIN, 988), (WIDTH - MARGIN, 988)], fill=INK, width=1)
    centred(draw, 996,
            "Sources: Reuters, AP, Al Jazeera, BBC - reported 5 December 2026",
            F_FOOTER, MUTED)


def main():
    img = Image.new("RGB", (WIDTH, HEIGHT), PAPER)
    draw = ImageDraw.Draw(img)
    draw_masthead(draw)
    draw_lead(draw)
    draw_grid(draw)
    draw_footer(draw)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, format="PNG")
    print("wrote " + out)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Render the 28 Nov 2026 world-news front page as a 1024x1024 PNG (deterministic)."""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (246, 241, 231)
INK = (26, 26, 26)
RED = (138, 31, 31)
BLUE = (31, 58, 95)
GREY = (51, 51, 51)
RULE = (185, 178, 162)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def text_w(draw, s, f):
    return draw.textlength(s, font=f)

def wrap(draw, s, f, max_w):
    words = s.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=f) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def draw_spaced(draw, cx, y, s, f, fill, spacing=4):
    """Draw letter-spaced text centred at cx."""
    widths = [draw.textlength(ch, font=f) for ch in s]
    total = sum(widths) + spacing * (len(s) - 1)
    x = cx - total / 2
    for ch, w in zip(s, widths):
        draw.text((x, y), ch, font=f, fill=fill)
        x += w + spacing

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
MX = 36  # side margin

# ---- Masthead ----
y = 30
draw_spaced(d, W // 2, y, "THE WORLD IN ONE PAGE", font(SANS_B, 15), RED, spacing=5)
y += 26
f_title = font(SERIF_B, 76)
d.text((W // 2, y), "WORLD NEWS", font=f_title, fill=INK, anchor="ma")
y += 88
f_date = font(SERIF, 22)
d.text((W // 2, y), "SATURDAY  28 NOVEMBER 2026", font=f_date, fill=INK, anchor="ma")
y += 36
d.line([(MX, y), (W - MX, y)], fill=INK, width=2)
d.line([(MX, y + 5), (W - MX, y + 5)], fill=INK, width=1)
y += 14

# ---- Lead story ----
lead_top = y
num_x = MX
d.text((num_x + 62, lead_top + 8), "7+", font=font(SERIF_B, 96), fill=RED, anchor="ma")
d.text((num_x + 62, lead_top + 118), "KILLED", font=font(SANS_B, 14), fill=INK, anchor="ma")
d.text((num_x + 62, lead_top + 140), "~100 HURT", font=font(SANS_B, 14), fill=INK, anchor="ma")
d.line([(num_x + 132, lead_top + 6), (num_x + 132, lead_top + 168)], fill=RULE, width=1)
bx = MX + 152
bw = W - MX - bx
# tag chip
tag = "LEAD STORY  ·  AFGHANISTAN"
tf = font(SANS_B, 13)
tw = d.textlength(tag, font=tf) + 18
d.rectangle([bx, lead_top + 2, bx + tw, lead_top + 26], fill=RED)
d.text((bx + 9, lead_top + 6), tag, font=tf, fill=(255, 255, 255))
hy = lead_top + 34
hl = "Blast beside a school in Kunar kills at least seven"
for i, ln in enumerate(wrap(d, hl, font(SERIF_B, 44), bw)):
    d.text((bx, hy + i * 50), ln, font=font(SERIF_B, 44), fill=INK)
    hy += 0
hy = lead_top + 34 + 2 * 50 + 6
lead_sum = ("An explosion at an explosives depot beside a school in Asadabad, eastern "
            "Afghanistan, killed at least seven people and wounded about 100 on Saturday, "
            "provincial officials said.")
for i, ln in enumerate(wrap(d, lead_sum, font(SERIF, 19), bw)):
    d.text((bx, hy + i * 27), ln, font=font(SERIF, 19), fill=GREY)
y = lead_top + 218
d.line([(MX, y), (W - MX, y)], fill=INK, width=2)
y += 12

# ---- Story grid: 2 cols x 4 rows ----
cards = [
    ("TAIPEI  ·  TAIWAN",
     "Opposition holds Taipei as Taiwan votes in local elections",
     "The Kuomintang kept Taipei and New Taipei on Saturday, while the ruling party gained seats elsewhere."),
    ("MYANMAR  ·  CONFLICT",
     "Airstrike on a wedding venue kills about 20",
     "Witnesses said about 20 people, including children, died when an air strike hit a wedding in a conflict area."),
    ("FALKLAND ISLANDS  ·  LAW",
     "Tribunal rejects Argentina\u2019s bid to halt Falklands oil drilling",
     "The tribunal voted 18 to 3 against Argentina\u2019s request to stop oil drilling off the Falkland Islands."),
    ("GULF OF OMAN  ·  IRAN",
     "US disables ship it says breached Iran blockade",
     "Aircraft struck the Palau-flagged Pacific Archer with precision munitions, disabling its propulsion."),
    ("KYIV  ·  UKRAINE",
     "Russia says it downed 1,246 Ukrainian drones overnight",
     "Moscow called it among the highest counts of the war. Ukraine reported at least nine civilians killed."),
    ("MADRID  ·  SPAIN",
     "Spain votes in snap election as the right leads polls",
     "Spaniards vote on Sunday in a snap election; polls suggest the People\u2019s Party and Vox could win a majority."),
    ("JERUSALEM  ·  ISRAEL",
     "Netanyahu offers rival Eisenkot first turn as premier",
     "Netanyahu offered Gadi Eisenkot the first turn in a rotation deal; Eisenkot invited him to immediate talks."),
    ("UNITED STATES  ·  WEATHER",
     "Storm disrupts Thanksgiving along the East Coast",
     "Severe weather snarled holiday travel and left nearly a million customers without power on the East Coast."),
]
col_w = (W - 2 * MX - 26) // 2
row_h = 116
for idx, (place, head, summ) in enumerate(cards):
    col = idx % 2
    row = idx // 2
    x0 = MX + col * (col_w + 26)
    y0 = y + row * row_h
    d.text((x0, y0), place, font=font(SANS_B, 12), fill=RED)
    hh = y0 + 20
    for i, ln in enumerate(wrap(d, head, font(SERIF_B, 24), col_w)):
        d.text((x0, hh + i * 28), ln, font=font(SERIF_B, 24), fill=INK)
    sh = hh + 2 * 28 + 4
    for i, ln in enumerate(wrap(d, summ, font(SERIF, 15), col_w)[:2]):
        d.text((x0, sh + i * 20), ln, font=font(SERIF, 15), fill=GREY)
y = y + 4 * row_h + 2

# ---- Also strip ----
also = ("ALSO ON 28 NOVEMBER:  Labor loses Victoria after 12 years in office  ·  "
        "Two American Airlines jets clip wings at Reagan National airport  ·  "
        "Eight found dead on a migrant boat off the Canary Islands  ·  "
        "EU defers \u20ac45bn Ukraine aid to year\u2019s end.")
ay = y
d.text((MX, ay), "ALSO ON 28 NOVEMBER:", font=font(SANS_B, 13), fill=RED)
rest = ("Labor loses Victoria after 12 years in office  ·  Two American Airlines jets clip wings "
        "at Reagan National airport  ·  Eight found dead on a migrant boat off the Canary Islands  ·  "
        "EU defers \u20ac45bn Ukraine aid to year\u2019s end.")
for i, ln in enumerate(wrap(d, rest, font(SERIF, 16), W - 2 * MX)):
    d.text((MX, ay + 20 + i * 22), ln, font=font(SERIF, 16), fill=INK)
fy = ay + 20 + 2 * 22 + 12
d.line([(MX, fy), (W - MX, fy)], fill=INK, width=2)
d.line([(MX, fy + 5), (W - MX, fy + 5)], fill=INK, width=1)
d.text((MX, fy + 12), "All events reported on Saturday 28 November 2026", font=font(SERIF, 13), fill=(85, 85, 85))
d.text((W - MX, fy + 12), "One day · one image", font=font(SERIF, 13), fill=(85, 85, 85), anchor="ra")

img.save("entry.png", optimize=True)
print("saved entry.png")

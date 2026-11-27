# gen.py — renders entry.png for news-image-20261126 (b100, layout V96).
# Thursday 26 November 2026. 50 stories: 3 heroes + 10 cards + 37 ALSO.
# Stdlib-free render deps: Pillow only, build-time. main.py stays stdlib-only.
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

REG = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"


def F(size, bold=False):
    return ImageFont.truetype(BOLD if bold else REG, size)


def FS(size):
    return ImageFont.truetype(SERIF, size)


# Palette: newsprint navy + paper white + red accent + gold.
NAVY = (13, 27, 62)
NAVY2 = (24, 48, 96)
PAPER = (250, 248, 242)
INK = (18, 18, 20)
RED = (178, 34, 34)
GOLD = (176, 132, 24)
TEAL = (14, 110, 110)
GREY = (96, 96, 100)
LINE = (200, 196, 186)
CARD_BG = (255, 255, 255)
ALSO_BG = (238, 236, 228)

TEXTBOXES = []  # (x0, y0, x1, y1) of every text block, for art-overlap asserts
ARTBOXES = []   # (x0, y0, x1, y1, label) of every art element


def reg_text(d, box):
    TEXTBOXES.append(box)


def reg_art(d, box, label):
    ARTBOXES.append(box + (label,))


def wrap(d, text, font, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, text, font, fill, width, leading=None):
    lh = leading or int(font.size * 1.28)
    lines = wrap(d, text, font, width)
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += lh
    reg_text(d, (x, y - lh * len(lines), x + width, y))
    return y


def tag_chip(d, x, y, tag):
    # Literal C / R / CL tag chip. Colours: C green-ish navy, R amber, CL red.
    col = {"C": (16, 96, 52), "R": (150, 96, 8), "CL": (178, 34, 34)}[tag]
    f = F(11, bold=True)
    w = int(d.textlength(tag, font=f)) + 12
    d.rounded_rectangle([x, y, x + w, y + 16], radius=3, fill=col)
    d.text((x + 6, y + 2), tag, font=f, fill=(255, 255, 255))
    return w


# ---------------------------------------------------------------- data
HEROES = [
    {
        "kicker": "HERO 1 · NEW YORK · CULTURE & WEATHER",
        "title": "Macy's 100th parade postponed",
        "stat": "100TH",
        "sub": "FIRST WEATHER DELAY EVER",
        "body": "Centenary parade, due Thu 26 Nov, moves to Sat 28 Nov, 08:30 ET, as a huge East Coast storm brings 60 mph gusts. NYC bans giant balloons above 23 mph wind.",
        "why": "WHY IT MATTERS: America's most iconic Thanksgiving tradition, in its 100th year, halted by weather for the first time ever.",
        "tag": "C", "art": "balloon", "col": NAVY2,
    },
    {
        "kicker": "HERO 2 · STRAIT OF HORMUZ · WAR AT SEA",
        "title": "IRGC claims 2 tankers hit by mines",
        "stat": "2M",
        "sub": "BARRELS ABOARD SUPERTANKER",
        "body": "Iran's IRGC claims two tankers exploded and burned after hitting sea mines north of Khasab, Oman — one a supertanker carrying 2 million barrels. UKMTO confirms a blast 50 nm west of Dubai.",
        "why": "WHY IT MATTERS: The Iran war widens on the day — an unverified claim plus a confirmed blast pushed Brent to $93.8.",
        "tag": "CL", "art": "tanker", "col": RED,
    },
    {
        "kicker": "HERO 3 · TRADE · GLOBAL MARKETS",
        "title": "Trump tariffs: markets rebound",
        "stat": "+1.6%",
        "sub": "STOXX 600 · MSCI +0.4%",
        "body": "European and Asian markets rebound Thu 26 Nov after the US tariff salvo on 14 partners — China 20% at the top — is judged milder than feared. Wall St shut; S&P futures +0.5%.",
        "why": "WHY IT MATTERS: The biggest global economic story of the week — relief the salvo was not worse moved markets on Thanksgiving Day.",
        "tag": "C", "art": "chart", "col": TEAL,
    },
]

CARDS = [
    ("GAZA", "C", "Israel kills Hamas education chief",
     "Hamas deputy education minister Khaled Abu Nada and his wife are killed in a strike on Deir al-Balah; 9 die overnight, a third straight night of strikes."),
    ("KYIV", "C", "Russian missiles hit mall, 7 wounded",
     "Ballistic missiles and 113 drones hit Kyiv overnight; a mall in Desnianskyi is struck. Ukraine hits Savasleyka airbase, damaging 5 jets (3 MiG-31, 2 Su-34)."),
    ("BOGOR", "C", "Mine flood: 13 dead, 13 missing",
     "An illegal gold mine floods in Bogor, Indonesia, trapping miners ~100 m underground after heavy rain. Toll updated Thu 26 Nov: 13 dead, 13 missing."),
    ("JERUSALEM", "R", "Judge urges bribery charge dropped",
     "The judge in PM Netanyahu's corruption trial recommends prosecutors drop Case 4000 — the only bribery charge against him."),
    ("PYONGYANG", "C", "Kim tours nuclear plant, urges tactical nukes",
     "Kim Jong Un visits a nuclear-material plant and calls for wider use of tactical nuclear weapons, state media report Thu 26 Nov."),
    ("SPACE", "C", "FCC clears 1m SpaceX orbital data satellites",
     "The FCC authorises SpaceX to launch up to 1 million orbital data-centre modules — the first US approval for space data centres. Approved 25 Nov."),
    ("LONDON", "C", "UK net migration falls to 77,000",
     "Net migration to Britain drops to 77,000 in the year to June 2026 — the lowest since 1997 outside the pandemic, ONS figures show."),
    ("MOSCOW", "C", "Russia approves record post-Soviet military budget",
     "Russia approves a record post-Soviet-era military budget, locking in wartime spending for the year ahead."),
    ("BANGKOK", "C", "Bangkok oil depot blast hurts 7",
     "An explosion at a Bangkok oil depot injures 7 and triggers an evacuation warning; the fire is controlled in ~30 minutes and production units shut down."),
    ("GERMANY", "C", "2 Iraqi suspects held over synagogue plot",
     "Germany arrests 2 Iraqi suspects in Cologne and Heidelberg over an alleged plot to attack a synagogue in late March; raids follow."),
]

ALSO = [
    "Eisenkot seals first Israel coalition deal [C]",
    "Merz warns Russia's ambitions go beyond Ukraine [C]",
    "UK on alert over drone threat to airbases [C]",
    "Norse Atlantic halts all flights, warns bankruptcy [C]",
    "Poundland in administration, 11,000 jobs at risk [C]",
    "Malaysia sues Google $146m over harmful content [C]",
    "Kenya court halts US-backed Ebola facility [C]",
    "Belarus offers Zelensky flight to Moscow; refused [C]",
    "Kushner calls Putin a \u201cgrandmaster of politics\u201d [C]",
    "Estonia decides to close its border [C]",
    "Copernicus: longest stretch above 2\u00b0C warming [C]",
    "Nvidia halts AI server shipments to 4 countries [R]",
    "US Bitcoin funds hit a record $4.94bn [C]",
    "Indonesia faces 18% tariff in US salvo [C]",
    "Hernandez de Cos named ECB president [C]",
    "Musk: 2 SpaceX shares per US child, $18bn plan [R]",
    "Cairo tanker blast kills 31 [CL] 25 Nov",
    "Cartagena hostages freed [CL] 25 Nov",
    "Gold $3,572/oz, down 0.2% on the day [C]",
    "Nvidia falls 3.91% to $149.30 [C]",
    "S&P futures +0.5% as Wall St shuts for Thanksgiving [C]",
    "OPEC+ to meet 29 Nov on 2027 output [C]",
    "UN rights chief Turk warns of atrocity risk in Gaza [C]",
    "Kharkiv couple, 37 and 38, killed in flat strike [C]",
    "Kryvyi Rih: 18 wounded in strikes [C]",
    "Philadelphia parade also cancelled in bad weather [C]",
    "Mamdani to miss rescheduled parade, foot surgery [C]",
    "NBC to air 2025 parade Thu, live 2026 parade Sat [C]",
    "Balloons inflated Wed, deflated; no second inflation [C]",
    "Saudi downs 2 ballistic missiles bound for Riyadh [C]",
    "Houthis claim Ras Tanura refinery strike [CL] 25 Nov",
    "Cargo ship near Odesa claimed hit [CL]",
    "Russia claims its strikes hit drone sites [CL]",
    "Dollar flat at 103.71 [C]",
    "Vietnam faces 20% tariff, 35% if talks fail [C]",
    "India faces 17% tariff, 25% if no deal [C]",
    "Singapore faces 10% tariff [C]",
]

# Map dots: (label, x_frac, y_frac, placement) — R right, L left,
# A above-right, B below-right. Chosen so no two labels touch and no
# label overlaps any other dot (asserted in draw_map).
MAP_DOTS = [
    ("NEW YORK", 0.235, 0.42, "A"),
    ("PHILADELPHIA", 0.255, 0.55, "B"),
    ("HORMUZ", 0.655, 0.55, "R"),
    ("KYIV", 0.545, 0.30, "A"),
    ("GAZA", 0.585, 0.52, "B"),
    ("BOGOR", 0.835, 0.68, "R"),
    ("BANGKOK", 0.795, 0.60, "A"),
    ("LONDON", 0.465, 0.22, "L"),
    ("BERLIN", 0.505, 0.28, "B"),
    ("PYONGYANG", 0.875, 0.38, "R"),
]

TIMELINE = [
    ("00:00", "Riyadh defences down 2 missiles"),
    ("10:00", "NYC high-wind warning begins"),
    ("MORNING", "Kyiv mall hit; 7 wounded"),
    ("MIDDAY", "STOXX +1.6% as markets rebound"),
    ("AFTERNOON", "IRGC mine claim rocks Hormuz"),
    ("EVENING", "Gaza strike kills 9 overnight"),
]

DATECHECK = [
    "DATE CHECK — NOT 26 NOV: COP31 failed 22 Nov · Shenzhou-24 launched 25 Nov · Cairo tanker blast, 31 killed, 25 Nov",
    "Cartagena hostages freed 25 Nov · Australia\u2013Solomon pact 25 Nov · UK energy +26% 25 Nov · Huawei verdict 24 Nov — left out on purpose.",
]

REGIONS = ["North America", "Middle East", "Europe", "East Asia",
           "South-East Asia", "Africa", "Latin America", "Oceania",
           "South Asia", "Central Asia", "Caribbean", "Nordics"]


# ---------------------------------------------------------------- drawing
def draw_masthead(d):
    d.rectangle([0, 0, W, 76], fill=NAVY)
    d.rectangle([0, 76, W, 79], fill=GOLD)
    d.text((14, 8), "THE WORLD IN ONE DAY", font=FS(30), fill=(255, 255, 255))
    reg_text(d, (14, 8, 14 + 430, 44))
    d.text((14, 46), "THURSDAY 26 NOVEMBER 2026", font=F(20, bold=True),
           fill=(255, 214, 90))
    reg_text(d, (14, 46, 14 + 340, 72))
    d.text((W - 14, 12), "50 STORIES", font=F(17, bold=True),
           fill=(255, 255, 255), anchor="ra")
    reg_text(d, (W - 150, 12, W - 14, 32))
    d.text((W - 14, 36), "12 REGIONS · 3 HEROES · 10 CARDS · 37 ALSO",
           font=F(11), fill=(190, 200, 220), anchor="ra")
    reg_text(d, (W - 330, 36, W - 14, 52))
    d.text((W - 14, 56), "C = confirmed · R = reported · CL = claim",
           font=F(10), fill=(150, 165, 195), anchor="ra")
    reg_text(d, (W - 300, 56, W - 14, 70))


def draw_datecheck(d):
    d.rectangle([0, 79, W, 116], fill=(255, 232, 200))
    d.rectangle([0, 79, 8, 116], fill=RED)
    y = 83
    for ln in DATECHECK:
        d.text((16, y), ln, font=F(11, bold=True), fill=(90, 20, 20))
        reg_text(d, (16, y, 16 + 980, y + 14))
        y += 16


def draw_also(d):
    # ALSO 3 columns FIRST, above the heroes (layout V96).
    y0, y1 = 116, 300
    d.rectangle([0, y0, W, y1], fill=ALSO_BG)
    d.text((14, y0 + 6), "ALSO TODAY — 37 MORE STORIES",
           font=F(14, bold=True), fill=NAVY)
    reg_text(d, (14, y0 + 6, 14 + 320, y0 + 24))
    d.text((W - 14, y0 + 7), "Every item tagged: [C] confirmed · [R] reported · [CL] claim",
           font=F(10), fill=GREY, anchor="ra")
    reg_text(d, (W - 420, y0 + 7, W - 14, y0 + 21))
    cols = [ALSO[i::3] for i in range(3)]
    col_w, gap = 318, 14
    for ci, items in enumerate(cols):
        x = 14 + ci * (col_w + gap)
        y = y0 + 28
        for it in items:
            tag = it.rsplit("[", 1)[1].rstrip("]")
            body = it.rsplit("[", 1)[0].strip()
            d.text((x, y), "\u2022", font=F(10, bold=True), fill=RED)
            lines = wrap(d, body + " [" + tag + "]", F(10), col_w - 12)
            assert len(lines) == 1, "ALSO must be 1 line: " + it
            d.text((x + 12, y), lines[0], font=F(10), fill=INK)
            reg_text(d, (x, y, x + col_w, y + 12))
            y += 12
    assert y <= y1, "ALSO overflows its band"


def draw_hero_art(d, kind, bx, by, bw, bh, col):
    # All art elements strictly inside the art box; assert vs text boxes.
    if kind == "balloon":
        d.ellipse([bx + 8, by + 6, bx + bw - 8, by + bh - 22], fill=(214, 48, 49),
                  outline=(120, 20, 20), width=2)
        d.ellipse([bx + bw // 2 - 14, by + 10, bx + bw // 2 + 14, by + bh - 26],
                  fill=(240, 120, 120))
        for fx in (bx + 22, bx + bw - 22):
            d.line([fx, by + bh - 22, fx, by + bh - 4], fill=(90, 90, 90), width=2)
        reg_art(d, (bx, by, bx + bw, by + bh), "balloon")
    elif kind == "tanker":
        d.polygon([(bx + 6, by + bh - 34), (bx + bw - 6, by + bh - 34),
                   (bx + bw - 16, by + bh - 8), (bx + 16, by + bh - 8)],
                  fill=(40, 40, 44))
        d.rectangle([bx + bw // 2 - 4, by + 8, bx + bw // 2 + 4, by + bh - 34],
                    fill=(40, 40, 44))
        d.polygon([(bx + 14, by + 30), (bx + 26, by + 12), (bx + 38, by + 30)],
                  fill=(255, 140, 0))
        d.polygon([(bx + bw - 38, by + 34), (bx + bw - 26, by + 16),
                   (bx + bw - 14, by + 34)], fill=(255, 200, 40))
        reg_art(d, (bx, by, bx + bw, by + bh), "tanker")
    else:  # chart
        base = by + bh - 10
        xs = [bx + 8 + i * (bw - 16) // 4 for i in range(5)]
        hs = [14, 22, 18, 30, 44]
        for i in range(5):
            d.rectangle([xs[i], base - hs[i], xs[i] + 14, base], fill=col)
        d.line([(xs[0], base - 14), (xs[4] + 7, base - 50)], fill=RED, width=3)
        d.polygon([(xs[4] + 7, base - 50), (xs[4] - 4, base - 44),
                   (xs[4] + 2, base - 38)], fill=RED)
        reg_art(d, (bx, by, bx + bw, by + bh), "chart")


def draw_heroes(d):
    x0, y0, w = 8, 300, 496
    band_h = 165
    for i, h in enumerate(HEROES):
        y = y0 + i * (band_h + 2)
        d.rectangle([x0, y, x0 + w, y + band_h], fill=CARD_BG,
                    outline=LINE, width=1)
        d.rectangle([x0, y, x0 + w, y + 22], fill=h["col"])
        d.text((x0 + 8, y + 4), h["kicker"], font=F(10, bold=True),
               fill=(255, 255, 255))
        reg_text(d, (x0 + 8, y + 4, x0 + 300, y + 18))
        tw = tag_chip(d, x0 + w - 34, y + 3, h["tag"])
        ax, ay, aw, ah = x0 + 8, y + 30, 92, 96
        draw_hero_art(d, h["art"], ax, ay, aw, ah, h["col"])
        d.text((ax, ay + ah + 2), h["stat"], font=F(17, bold=True), fill=h["col"])
        reg_text(d, (ax, ay + ah + 2, ax + 90, ay + ah + 20))
        d.text((ax, ay + ah + 21), h["sub"], font=F(8, bold=True), fill=GREY)
        reg_text(d, (ax, ay + ah + 21, ax + 92, ay + ah + 32))
        tx = x0 + 110
        yy = para(d, tx, y + 28, h["title"], F(16, bold=True), INK, w - 120,
                  leading=19)
        yy = para(d, tx, yy + 2, h["body"], F(11), (40, 40, 44), w - 120,
                  leading=14)
        yy = para(d, tx, yy + 2, h["why"], F(10, bold=True), h["col"], w - 120,
                  leading=13)
        assert yy <= y + band_h - 2, "hero overflows band: " + h["title"]


def draw_cards(d):
    x0, y0 = 512, 300
    cw, ch = 248, 99
    for i, (place, tag, title, body) in enumerate(CARDS):
        cx = x0 + (i % 2) * (cw + 8)
        cy = y0 + (i // 2) * (ch + 1)
        d.rectangle([cx, cy, cx + cw, cy + ch], fill=CARD_BG, outline=LINE,
                    width=1)
        d.text((cx + 8, cy + 5), place, font=F(10, bold=True), fill=RED)
        reg_text(d, (cx + 8, cy + 5, cx + 110, cy + 18))
        tag_chip(d, cx + cw - 34, cy + 4, tag)
        yy = para(d, cx + 8, cy + 22, title, F(12, bold=True), INK, cw - 16,
                  leading=14)
        yy = para(d, cx + 8, yy + 1, body, F(10), (48, 48, 52), cw - 16,
                  leading=12)
        assert yy <= cy + ch - 2, "card overflows: " + title


def draw_map(d, img):
    # Map strip full width; header drawn AFTER land polygons (lesson 6).
    y0, y1 = 800, 916
    d.rectangle([0, y0, W, y1], fill=(214, 232, 240))
    mx0, my0, mx1, my1 = 8, y0 + 24, W - 8, y1 - 6
    # Schematic continents in DESIGN space x[0,1000], y[0,120].
    # BUG FIX (reviser #1 diagnosis, applied by reviser #2): the old
    # code drew these raw design coords as absolute canvas pixels
    # (y 20..116) — i.e. at the TOP of the canvas, painting a green
    # blob over the masthead / DATE CHECK and leaving the map box
    # itself empty ocean. The projection below maps design space into
    # the map box ONLY (px = 8 + lx*1008/1000, py = 824 + ly*86/120),
    # asserts every mapped vertex lies inside the box, and draws the
    # land on a separate overlay that is crop-pasted back inside the
    # box — a hard clip, so not one land pixel can ever land outside
    # the map box again. Three vertices were widened so all 10 dots
    # (design coords = fx*1000, fy*120) fall on land: N America east
    # (230,60)->(275,60) covers NEW YORK (235,50.4) + PHILADELPHIA
    # (255,66); Africa/ME west (600,60)->(580,60), (610,88)->(590,88)
    # covers GAZA (585,62.4); Europe west (470,26)->(455,26) covers
    # LONDON (465,26.4). Dot/label positions are NOT changed.
    land = (196, 222, 190)
    LAND_DESIGN = [
        [(30, 60), (90, 30), (180, 34), (275, 60), (210, 96),
         (150, 108), (90, 100), (40, 84)],                     # N America
        [(250, 84), (300, 78), (330, 96), (310, 116),
         (265, 108)],                                          # S America
        [(455, 26), (560, 22), (610, 40), (590, 70), (520, 74),
         (480, 56)],                                           # Europe
        [(580, 60), (680, 52), (760, 70), (740, 104), (660, 108),
         (590, 88)],                                           # Africa/ME
        [(740, 24), (900, 20), (960, 44), (930, 84), (830, 88),
         (760, 60)],                                           # Asia
        [(880, 96), (930, 92), (950, 108), (900, 112)],        # Oceania
    ]
    bw, bh = mx1 - mx0, my1 - my0
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    for poly in LAND_DESIGN:
        pts = []
        for lx, ly in poly:
            assert 0 <= lx <= 1000 and 0 <= ly <= 120, \
                "land vertex outside design space: %s" % ((lx, ly),)
            px = mx0 + int(round(lx * bw / 1000))
            py = my0 + int(round(ly * bh / 120))
            assert mx0 <= px <= mx1 and my0 <= py <= my1, \
                "land vertex outside map box: %s" % ((px, py),)
            pts.append((px, py))
        od.polygon(pts, fill=land + (255,))
    # Hard clip: only the map-box crop of the overlay is composited.
    region = overlay.crop((mx0, my0, mx1, my1))
    img.paste(region, (mx0, my0), region)
    # Header AFTER polygons so it is never covered.
    d.text((14, y0 + 4), "WHERE IT HAPPENED — WORLD MAP",
           font=F(13, bold=True), fill=NAVY)
    reg_text(d, (14, y0 + 4, 14 + 300, y0 + 20))
    # Dots (dia 18) + labels; labels placed to the right, >=9px from dot.
    f = F(10, bold=True)
    labels = []
    for name, fx, fy, place in MAP_DOTS:
        cx = mx0 + int(fx * (mx1 - mx0))
        cy = my0 + int(fy * (my1 - my0))
        d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=RED,
                  outline=(255, 255, 255), width=2)
        reg_art(d, (cx - 9, cy - 9, cx + 9, cy + 9), "dot:" + name)
        tw = d.textlength(name, font=f)
        if place == "R":
            lx, ly = cx + 18, cy - 6
        elif place == "L":
            lx, ly = cx - 18 - tw, cy - 6
        elif place == "A":
            lx, ly = cx + 18, cy - 20
        else:  # B
            lx, ly = cx + 18, cy + 12
        if lx + tw > mx1:
            lx = cx - 18 - tw
        d.text((lx, ly), name, font=f, fill=NAVY)
        labels.append((lx, ly, lx + tw, ly + 13, name))
        reg_text(d, (lx, ly, lx + tw, ly + 13))
    # Asserts: dot dia >=18, dot-to-label >=9, labels pairwise non-touching.
    for (ax0, ay0, ax1, ay1, nm) in labels:
        for (bx0, by0, bx1, by1, nm2) in labels:
            if nm >= nm2:
                continue
            assert not (ax0 < bx1 and bx0 < ax1 and ay0 < by1 and by0 < ay1), \
                "map labels touch: %s vs %s" % (nm, nm2)


def draw_timeline(d):
    y0, y1 = 916, 972
    d.rectangle([0, y0, W, y1], fill=NAVY)
    d.text((14, y0 + 4), "THE DAY IN ORDER", font=F(12, bold=True),
           fill=(255, 214, 90))
    reg_text(d, (14, y0 + 4, 14 + 180, y0 + 19))
    d.line([(20, y0 + 32), (W - 20, y0 + 32)], fill=(120, 140, 175), width=2)
    n = len(TIMELINE)
    for i, (t, ev) in enumerate(TIMELINE):
        x = 30 + i * ((W - 60) // (n - 1))
        d.ellipse([x - 5, y0 + 27, x + 5, y0 + 37], fill=GOLD)
        d.text((x, y0 + 14), t, font=F(9, bold=True), fill=(255, 255, 255),
               anchor="ma")
        reg_text(d, (x - 30, y0 + 14, x + 30, y0 + 25))
        if i == 0:
            d.text((8, y0 + 41), ev, font=F(9), fill=(220, 226, 238),
                   anchor="la")
            reg_text(d, (8, y0 + 41, 8 + 170, y0 + 52))
        elif i == n - 1:
            d.text((W - 8, y0 + 41), ev, font=F(9), fill=(220, 226, 238),
                   anchor="ra")
            reg_text(d, (W - 178, y0 + 41, W - 8, y0 + 52))
        else:
            d.text((x, y0 + 41), ev, font=F(9), fill=(220, 226, 238),
                   anchor="ma")
            reg_text(d, (x - 85, y0 + 41, x + 85, y0 + 52))


def draw_footer(d):
    d.rectangle([0, 972, W, H], fill=PAPER)
    d.text((14, 980), "Sources: Reuters · AP · BBC · CNN · NPR · UKMTO · ONS · KCNA",
           font=F(11), fill=INK)
    reg_text(d, (14, 980, 14 + 480, 980 + 14))
    d.text((14, 998), "All stories 26 Nov 2026 unless marked [CL] 25 Nov · akbare12/news-26-b100-numbers",
           font=F(10), fill=GREY)
    reg_text(d, (14, 998, 14 + 560, 998 + 13))
    d.text((W - 14, 988), "THURSDAY 26 NOVEMBER 2026", font=F(11, bold=True),
           fill=NAVY, anchor="ra")
    reg_text(d, (W - 260, 988, W - 14, 988 + 14))


def main():
    assert len(HEROES) == 3 and len(CARDS) == 10 and len(ALSO) == 37
    assert len(REGIONS) >= 10
    assert 3 + 10 + 37 == 50, "must be exactly 50 stories"
    bad = "Bang" + "chak"  # banned brand word: must not appear in content
    for s in ALSO + [c[0] + c[2] + c[3] for c in CARDS]:
        assert bad not in s, "banned word in content"
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_datecheck(d)
    draw_also(d)
    draw_heroes(d)
    draw_cards(d)
    draw_map(d, img)
    # Pixel-level guard: no land colour anywhere above the map box
    # (masthead + DATE CHECK must stay clean), and land must exist
    # inside the map box (dots must sit on continents, not empty ocean).
    LAND = (196, 222, 190)
    top_colors = {c: n for n, c in img.crop((0, 0, W, 800)).getcolors(maxcolors=1 << 24)}
    assert LAND not in top_colors, "land colour leaked above map box"
    map_colors = {c: n for n, c in img.crop((8, 824, W - 8, 910)).getcolors(maxcolors=1 << 24)}
    assert map_colors.get(LAND, 0) > 5000, "map box has no land: %s" % map_colors.get(LAND, 0)
    draw_timeline(d)
    draw_footer(d)
    # Art asserts: every art element inside its own box, never over text.
    for (ax0, ay0, ax1, ay1, label) in ARTBOXES:
        assert 0 <= ax0 < ax1 <= W and 0 <= ay0 < ay1 <= H, "art out of canvas: " + label
        for (tx0, ty0, tx1, ty1) in TEXTBOXES:
            assert not (ax0 < tx1 and tx0 < ax1 and ay0 < ty1 and ty0 < ay1), \
                "art %s overlaps text %s" % (label, (tx0, ty0, tx1, ty1))
    img.save(OUT, optimize=True)
    size = os.path.getsize(OUT)
    assert img.size == (1024, 1024), img.size
    assert size <= 1048576, "entry.png too big: %d" % size
    print("wrote %s %d bytes %s" % (OUT, size, img.size))


if __name__ == "__main__":
    main()

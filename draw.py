"""Draw the 27 November 2026 news front page with PIL (build time only).

Reads nothing but system fonts; writes entry.png (1024x1024, PNG).
Run: python3 draw.py   (from this directory)
"""
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 236)
INK = (20, 20, 20)
RED = (176, 42, 32)
NAVY = (31, 78, 121)
TEAL = (15, 107, 92)
PURPLE = (91, 45, 142)
BROWN = (122, 74, 18)
GREEN = (31, 102, 52)
SLATE = (70, 80, 95)
MAROON = (128, 32, 64)
GREY = (110, 105, 95)
RULE = (180, 172, 155)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    path = os.path.join(FONT_DIR, name)
    return ImageFont.truetype(path, size)


F_MAST = font("DejaVuSerif-Bold.ttf", 66)
F_DATE = font("DejaVuSans-Bold.ttf", 22)
F_KICK = font("DejaVuSans-Bold.ttf", 14)
F_LEAD = font("DejaVuSans-Bold.ttf", 33)
F_DECK = font("DejaVuSans.ttf", 16)
F_SKICK = font("DejaVuSans-Bold.ttf", 10)
F_SHED = font("DejaVuSans-Bold.ttf", 13)
F_SDECK = font("DejaVuSans.ttf", 11)
F_FOOT = font("DejaVuSans.ttf", 10)

CAT_COLOR = {
    "MIDDLE EAST": RED,
    "AMERICAS": NAVY,
    "EUROPE": TEAL,
    "ASIA": PURPLE,
    "MARKETS": BROWN,
    "SPORT": GREEN,
    "TECH": SLATE,
    "CULTURE": MAROON,
    "WORLD": RED,
}

# (category, headline, deck) — every fact checked against 27 Nov 2026 reporting.
STORIES = [
    ("AMERICAS", "Thanksgiving storm batters US East",
     "400 flights axed, 724,000 lose power; Macy's parade put off."),
    ("MARKETS", "Trump plans 25% tariff on India",
     "Duties of up to 20% also proposed for China, the EU and 12 others."),
    ("MARKETS", "Nasdaq nears bear market",
     "Tech rout deepens: index down 20% from its October peak."),
    ("EUROPE", "Zelensky warns of new mass strike",
     "Russia pounds the power grid; five killed in latest attacks."),
    ("EUROPE", "EU splits over \u20ac1.6tn budget",
     "Leaders weigh a $49bn loan to keep Ukraine funded."),
    ("EUROPE", "UK migration falls to 30-year low",
     "Net arrivals at their lowest since the 1990s, outside Covid."),
    ("ASIA", "Kim vows to expand nuclear arsenal",
     "Pyongyang defies Trump's diplomatic overture."),
    ("MIDDLE EAST", "31 killed in Cairo tanker fire",
     "A fuel tanker crash sets a highway ablaze."),
    ("ASIA", "Blast rocks Bangkok oil depot",
     "Seven hurt, four critical; Bangchak shuts all its units."),
    ("EUROPE", "Diesel tanker sinks off Ibiza",
     "One crew member dead; up to 7,000 tonnes of fuel aboard."),
    ("AMERICAS", "All hostages freed in Colombia",
     "A 16-hour supermarket siege ends without more bloodshed."),
    ("EUROPE", "Kyiv and Moscow swap war dead",
     "The two sides exchange the remains of fallen soldiers."),
    ("TECH", "SpaceX cleared for a million satellites",
     "US regulators approve orbital data centres \u2014 a first."),
    ("TECH", "Musk: two SpaceX shares for every US child",
     "The giveaway is put at about $18bn."),
    ("SPORT", "Gukesh and Sindarov draw again",
     "Game 3 of the world title match ends level after a marathon."),
    ("SPORT", "New Zealand 77\u20131 at lunch",
     "Debutant Gurnoor Brar strikes on day one of the second Test."),
    ("ASIA", "Delhi police free 164 in cyber-slavery raid",
     "92 Indonesians and 72 Malaysians rescued."),
    ("CULTURE", "Marie-Antoinette bowl sells for $3.1m",
     "The \u2018nipple bowl\u2019 sets a record at auction."),
    ("MIDDLE EAST", "Israeli strike kills Hamas official",
     "Hamas weighs its response after 10 die in Gaza."),
    ("EUROPE", "Ex-Spain bank chief to run ECB",
     "Named as the next president of the European Central Bank."),
    ("EUROPE", "Germany pays Syrians more to go home",
     "Expanded return plan offers higher cash bonuses."),
    ("ASIA", "Opposition marches over \u2018vote theft\u2019",
     "Nationwide protests in India allege electoral irregularities."),
    ("ASIA", "213 missing in floods presumed dead",
     "Nepal starts the process after the August deluge."),
    ("TECH", "IBM ends visa sponsorship",
     "US workers face an 80% pay cut or losing their jobs."),
    ("AMERICAS", "Senators grill Hegseth on Iran war",
     "Fiery hearing over army firings and the Gulf conflict."),
    ("AMERICAS", "\u2018Ghost daycares\u2019 rock House hearing",
     "Minnesota Somali fraud claims aired in Congress."),
    ("MARKETS", "Tokyo inflation stays hot at 2.9%",
     "Core prices beat the Bank of Japan\u2019s target again."),
    ("MARKETS", "US growth revised up to 4.3%",
     "Third-quarter GDP beats hopes; core inflation 3.3%."),
    ("MARKETS", "Oil climbs as Gulf fears grow",
     "Brent $94.81 as Houthis hit a Saudi refinery."),
    ("TECH", "Nvidia halts server shipments",
     "Four South-East Asian states hit by the freeze."),
    ("ASIA", "India marks 18 years since 26/11",
     "Mumbai attacks remembered; Shah hails terror fight."),
    ("CULTURE", "GTA staff vote against union",
     "Rockstar\u2019s UK workers reject recognition."),
    ("ASIA", "Myanmar rejects parts of ICJ ruling",
     "The junta says it will not comply."),
    ("ASIA", "HK warns on fire anniversary",
     "Police caution against \u2018disorder\u2019 a year after the blaze."),
    ("MIDDLE EAST", "Saudis shoot down missiles over Riyadh",
     "Houthi attacks on the kingdom continue."),
    ("ASIA", "Japan warns Chinese ships off islands",
     "Tokyo tells Beijing\u2019s vessels to leave disputed waters."),
    ("EUROPE", "Lithuania in Taiwan office row",
     "Vilnius may strip the mission\u2019s status to mend China ties."),
    ("ASIA", "Death toll rises in mine search",
     "13 confirmed dead in the illegal Indonesian gold mine."),
    ("CULTURE", "Pope launches prison ministry drive",
     "New initiative to coordinate the Church\u2019s jail work."),
    ("TECH", "Claude turns artifacts into apps",
     "Anthropic\u2019s update lets chatbots become software."),
    ("TECH", "WhatsApp messages can now be timed",
     "Send-it-later arrives after years of waiting."),
    ("ASIA", "Parliament recalled from 30 Nov",
     "Delimitation and women\u2019s quota on the agenda."),
    ("MARKETS", "Altria eyes Imperial Brands bid",
     "Imperial shares jump 13.8% on takeover talk."),
    ("AMERICAS", "King tides flood California coast",
     "El Ni\u00f1o swells batter beaches on Thanksgiving."),
    ("MARKETS", "Rupee slides to 92.44 to the dollar",
     "India\u2019s currency hits a new low."),
]


def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lead_art(d):
    """Schematic Gulf panel: sea, land, Kuwait, tankers, drone."""
    x0, y0, x1, y1 = 655, 158, 996, 330
    d.rectangle([x0, y0, x1, y1], fill=(18, 50, 77))
    # land mass (upper left)
    d.polygon([(x0, y0), (x0 + 190, y0), (x0 + 150, y0 + 100),
               (x0 + 90, y0 + 125), (x0, y0 + 110)], fill=(217, 201, 163))
    d.polygon([(x0 + 190, y0), (x1, y0), (x1, y0 + 50),
               (x0 + 260, y0 + 75), (x0 + 150, y0 + 100)], fill=(198, 180, 138))
    # Kuwait marker + blast
    kx, ky = x0 + 118, y0 + 62
    for r, col in ((26, (255, 190, 60)), (18, (255, 140, 40)), (10, (255, 90, 30))):
        d.ellipse([kx - r, ky - r, kx + r, ky + r], fill=col)
    d.ellipse([kx - 4, ky - 4, kx + 4, ky + 4], fill=(255, 255, 255))
    d.rectangle([kx + 12, ky - 24, kx + 86, ky + 2], fill=(255, 255, 255))
    d.text((kx + 16, ky - 22), "KUWAIT", font=F_SKICK, fill=RED)
    d.text((kx + 16, ky - 9), "2 dead", font=F_SKICK, fill=INK)
    # quadcopter drone top right with dashed path
    dx, dy = x1 - 70, y0 + 38
    d.line([dx - 20, dy - 12, dx + 20, dy + 12], fill=(255, 255, 255), width=2)
    d.line([dx - 20, dy + 12, dx + 20, dy - 12], fill=(255, 255, 255), width=2)
    for ox, oy in ((-20, -12), (20, -12), (-20, 12), (20, 12)):
        d.ellipse([dx + ox - 7, dy + oy - 4, dx + ox + 7, dy + oy + 4],
                  outline=(255, 255, 255), width=2)
    d.rectangle([dx - 8, dy - 5, dx + 8, dy + 5], fill=(255, 255, 255))
    for i in range(4):
        yy = dy + 24 + i * 9
        d.line([dx - 2, yy, dx + 2, yy], fill=(255, 255, 255), width=2)
    # tankers + flames bottom right
    for i, tx in enumerate((x0 + 195, x0 + 245, x0 + 292)):
        ty = y1 - 52
        d.rectangle([tx, ty, tx + 34, ty + 12], fill=(120, 120, 120))
        d.rectangle([tx + 22, ty - 8, tx + 34, ty], fill=(120, 120, 120))
        d.polygon([(tx + 6, ty - 2), (tx + 14, ty - 20), (tx + 22, ty - 2)],
                  fill=(255, 170, 40))
        d.polygon([(tx + 10, ty - 2), (tx + 14, ty - 12), (tx + 18, ty - 2)],
                  fill=(255, 230, 90))
    d.text((x0 + 12, y1 - 30), "STRAIT OF HORMUZ \u2014 3 TANKERS ON FIRE",
           font=F_SKICK, fill=(255, 220, 120))
    d.text((x0 + 12, y0 + 8), "THE GULF", font=F_SKICK, fill=(40, 40, 40))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=2)

    # masthead
    title = "THE WORLD"
    tw = d.textlength(title, font=F_MAST)
    d.text(((W - tw) / 2, 16), title, font=F_MAST, fill=INK)
    d.line([28, 96, W - 28, 96], fill=RED, width=3)
    date = "FRIDAY 27 NOVEMBER 2026"
    dw = d.textlength(date, font=F_DATE)
    d.text(((W - dw) / 2, 104), date, font=F_DATE, fill=RED)
    sub = "The day\u2019s news in one picture"
    sw = d.textlength(sub, font=F_FOOT)
    d.text(((W - sw) / 2, 132), sub, font=F_FOOT, fill=GREY)

    # lead story
    d.text((28, 158), "MIDDLE EAST \u2014 GULF WAR WIDENS", font=F_KICK, fill=RED)
    head = "Drone strike in Kuwait kills two Italians"
    lines = wrap(d, head, F_LEAD, 610)
    y = 182
    for ln in lines:
        d.text((28, y), ln, font=F_LEAD, fill=INK)
        y += 38
    deck = ("Iran blamed for the attack on an air-defence site; Tehran denies "
            "any role. Three tankers burn in the Strait of Hormuz as the "
            "Gulf war widens.")
    for ln in wrap(d, deck, F_DECK, 610):
        d.text((28, y + 4), ln, font=F_DECK, fill=(50, 50, 50))
        y += 21
    draw_lead_art(d)
    d.line([28, 344, W - 28, 344], fill=RULE, width=2)

    # three columns of stories
    cols = [(28, 346), (362, 346), (696, 346)]
    col_w = 310
    col_bottom = 988
    idx = 0
    placed = 0
    for cx, cy in cols:
        y = cy
        while idx < len(STORIES) and y < col_bottom - 40:
            cat, head, deck = STORIES[idx]
            color = CAT_COLOR.get(cat, INK)
            hlines = wrap(d, head, F_SHED, col_w)
            dlines = wrap(d, deck, F_SDECK, col_w)
            need = 13 + 4 + len(hlines) * 15 + len(dlines) * 13 + 6
            if y + need > col_bottom:
                break
            d.text((cx, y), cat, font=F_SKICK, fill=color)
            yy = y + 13
            for ln in hlines:
                d.text((cx, yy), ln, font=F_SHED, fill=INK)
                yy += 15
            for ln in dlines:
                d.text((cx, yy), ln, font=F_SDECK, fill=(70, 70, 70))
                yy += 13
            y = yy + 6
            d.line([cx, y - 3, cx + col_w, y - 3], fill=RULE, width=1)
            idx += 1
            placed += 1
    print("placed stories:", placed, "of", len(STORIES))

    # footer
    foot = "All stories reported on Friday 27 November 2026  \u00b7  Reuters \u00b7 BBC \u00b7 CNN \u00b7 WSJ \u00b7 NDTV"
    fw = d.textlength(foot, font=F_FOOT)
    d.text(((W - fw) / 2, 996), foot, font=F_FOOT, fill=GREY)

    img.save("entry.png", optimize=True)
    print("saved entry.png", os.path.getsize("entry.png"), "bytes")


if __name__ == "__main__":
    main()

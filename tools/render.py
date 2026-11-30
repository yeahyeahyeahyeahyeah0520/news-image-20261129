#!/usr/bin/env python3
"""Render entry.png for make.fun news-image-20261129.

32 stories, all happened or first reported on Sunday 29 November 2026
in some timezone. Sources are in SOURCES.md next to this file.
Output is a deterministic 1024x1024 PNG, flat colours, no randomness.
Run from the repo root: python3 tools/render.py  -> writes entry.png
"""
import os
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"  # run from the repo root; build copy lives in repo/tools/

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

# (region, headline, summary, source)
STORIES = [
    ("EUROPE", "PP wins Spain election; Sánchez concedes",
     "PP 134 seats, PSOE 115, Vox 53; right bloc clears 176-seat majority.", "Reuters"),
    ("EUROPE", "Albania police clash with protesters",
     "Thousands rally against the government in Tirana; police and protesters clash.", "Qatar Tribune"),
    ("EUROPE", "Putin commissions nuclear submarine",
     "Russia's president commissions a new nuclear-powered submarine.", "Qatar Tribune"),
    ("EUROPE", "OPEC+ ministers meet today",
     "Producers meet on Sunday; output targets for Q1 2027 expected to be held steady.", "Reuters"),
    ("EUROPE", "Kazakhstan holds local elections",
     "Voters elect local councils across Kazakhstan on Sunday.", "World Elections"),
    ("MIDDLE EAST", "Iran navy chief: blockade breakout 'underway'",
     "Tehran says messages with Washington are passing via Qatar and Pakistan.", "State TV"),
    ("MIDDLE EAST", "Two more tankers hit mines off Hormuz",
     "Tankers catch fire after hitting mines near Khasab, Oman, the IRGC Navy says.", "IRGC / Reuters"),
    ("MIDDLE EAST", "US disabled blockade-runner in Gulf of Oman",
     "CENTCOM struck the Pacific Archer's stern; it rebuts Iran's claims about its navy.", "CENTCOM"),
    ("MIDDLE EAST", "Houthi missile aimed at Riyadh intercepted",
     "Saudi coalition downs a cruise missile; Saudi and Houthi strikes trade on capitals.", "AFP"),
    ("MIDDLE EAST", "Armed men seize cargo ship off Yemen",
     "UKMTO: boarders take control 64 nautical miles south-west of Balhaf.", "UKMTO"),
    ("MIDDLE EAST", "Kuwait summons Iran envoy",
     "After a drone strike killed two Italian technicians at a Kuwaiti military site.", "Reuters"),
    ("MIDDLE EAST", "Gaza funerals for two MSF watchmen",
     "Killed outside an MSF clinic on Friday night; MSF staff killed in Gaza now number 17.", "MSF"),
    ("ASIA-PACIFIC", "Taiwan: KMT wins local elections",
     "Opposition takes 11 of 22 mayor and county posts; holds Taipei and New Taipei.", "DW"),
    ("ASIA-PACIFIC", "Taiwan referendum ends nuclear phase-out",
     "Voters overturn the government's nuclear phase-out policy.", "DW"),
    ("ASIA-PACIFIC", "33 Chinese aircraft around Taiwan",
     "Eight warships also tracked near the island on election day.", "Helios"),
    ("ASIA-PACIFIC", "Blast beside Afghan school kills 10",
     "Explosion at a mining-explosives depot in Kunar wounds 110, most of them children.", "AFP"),
    ("ASIA-PACIFIC", "11 dead in Pakistan building collapse",
     "Rescuers search the rubble after a building collapses in Pakistan.", "Qatar Tribune"),
    ("ASIA-PACIFIC", "Seoul watches for Kim Jong Un China visit",
     "South Korea monitors signs of a possible visit by North Korea's leader to China.", "Manila Times"),
    ("AFRICA", "Ethiopia fighting intensifies near Eritrea",
     "Federal forces and Tigrayan troops clash near the Eritrean border.", "Ethiopia Observer"),
    ("AFRICA", "Sudan drone attacks kill four near Khartoum",
     "RSF drones damage a UN building; Sudan's army intercepts drones early on Sunday.", "Al Jazeera"),
    ("AFRICA", "14 migrants die reaching Canary Islands",
     "At least 14 people die trying to reach Spain's Canary Islands by boat.", "Qatar Tribune"),
    ("AMERICAS", "M5.0 earthquake rattles Los Angeles",
     "Temblor off Manhattan Beach triggers the fire department's earthquake mode.", "AFP"),
    ("AMERICAS", "Macy's 100th parade steps off at last",
     "After its first-ever postponement for a Thanksgiving storm, the parade marches on Saturday.", "AP"),
    ("AMERICAS", "8 killed in Peru helicopter crash",
     "Military helicopter crashes over a jungle valley in Peru's main coca-growing area.", "AFP"),
    ("AMERICAS", "El Nino floods swamp Peru and Ecuador",
     "Heavy rains flood cities in Peru and Ecuador, linked to El Nino.", "EIN"),
    ("AMERICAS", "Colombia frees 76 supermarket hostages",
     "Police storm a Cartagena supermarket after gunmen held 76 people for 17 hours.", "Sumi"),
    ("AMERICAS", "Argentina loses Falklands oil bid",
     "A tribunal rejects Argentina's request to stop UK oil activity off the Falklands.", "WH News"),
    ("AMERICAS", "Hackers breached US Air Force cloud",
     "Reuters: Cloud One, the Air Force's flagship cloud, was breached; Pentagon says systems secure.", "Reuters"),
    ("SPORT", "Italy beat Spain to win 4th straight Davis Cup",
     "Italy win 2-1 in Bologna; Musetti/Vavassori take the deciding doubles 6-2, 7-5.", "Reuters"),
    ("SPORT", "Real Madrid lose; Man Utd thrashed 4-0",
     "Alaves beat Real 2-1, Bellingham sent off for diving; Brentford rout Man Utd 4-0.", "NDTV"),
    ("SPORT", "India struggle in 2nd Test v New Zealand",
     "Day 3: India seven down in the second Test against New Zealand.", "NDTV"),
    ("TECH", "42 states move to block Character.AI sale",
     "Attorneys general seek to stop the sale of 21m users' chat logs before the Dec 1 auction.", "Illinois AG"),
]

assert len(STORIES) == 32, len(STORIES)

REGION_COLOR = {
    "EUROPE": (11, 42, 74),
    "MIDDLE EAST": (146, 28, 28),
    "ASIA-PACIFIC": (20, 90, 70),
    "AFRICA": (150, 100, 10),
    "AMERICAS": (40, 70, 140),
    "SPORT": (90, 40, 110),
    "TECH": (70, 70, 70),
}

def wrap(draw, text, fnt, width):
    """Wrap text to fit width, using PIL textlength."""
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

def main():
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    mx = 28
    # Masthead
    d.rectangle([0, 0, W, 100], fill=(11, 42, 74))
    d.text((mx, 12), "THE WORLD IN ONE DAY", font=font(SERIF_B, 42), fill="white")
    d.text((mx, 62), "SUNDAY, 29 NOVEMBER 2026  •  32 STORIES  •  7 REGIONS",
           font=font(SANS_B, 15), fill=(255, 210, 90))
    # Lead story: Spain
    y = 110
    d.rectangle([mx, y, W - mx, y + 70], fill=(255, 248, 220), outline=(180, 140, 40), width=2)
    d.text((mx + 12, y + 6), "LEAD  •  EUROPE", font=font(SANS_B, 11), fill=(146, 28, 28))
    d.text((mx + 12, y + 22), "PP wins Spain's snap election; Sánchez concedes",
           font=font(SANS_B, 20), fill=(11, 42, 74))
    d.text((mx + 12, y + 48), "PP 134 seats, PSOE 115, Vox 53 — PP and Vox clear the 176-seat majority; Feijóo set to be prime minister.",
           font=font(SANS, 11), fill=(40, 40, 40))
    y += 82
    # Columns: whole regions per column, balanced by count.
    # Col 1: Europe (rest) + Middle East (11 stories)
    # Col 2: Asia-Pacific + Africa (9 stories)
    # Col 3: Americas + Sport + Tech (11 stories)
    rest = STORIES[1:]
    by_region = {}
    for s in rest:
        by_region.setdefault(s[0], []).append(s)
    cols = [
        by_region["EUROPE"] + by_region["MIDDLE EAST"],
        by_region["ASIA-PACIFIC"] + by_region["AFRICA"],
        by_region["AMERICAS"] + by_region["SPORT"] + by_region["TECH"],
    ]
    col_w = (W - 2 * mx - 2 * 18) // 3
    col_x = [mx, mx + col_w + 18, mx + 2 * (col_w + 18)]
    f_head = font(SANS_B, 15)
    f_sum = font(SANS, 11)
    f_tag = font(SANS_B, 11)
    max_cy = y
    for ci, stories in enumerate(cols):
        x = col_x[ci]
        cy = y
        last_region = None
        for region, headline, summary, source in stories:
            if region != last_region:
                d.rectangle([x, cy, x + col_w, cy + 22], fill=REGION_COLOR[region])
                d.text((x + 6, cy + 5), region, font=f_tag, fill="white")
                cy += 26
                last_region = region
            head_lines = wrap(d, headline, f_head, col_w - 4)[:2]
            for ln in head_lines:
                d.text((x, cy), ln, font=f_head, fill=(20, 20, 20))
                cy += 18
            sum_lines = wrap(d, summary + "  (" + source + ")", f_sum, col_w - 4)[:2]
            for ln in sum_lines:
                d.text((x, cy), ln, font=f_sum, fill=(70, 70, 70))
                cy += 13
            cy += 7
            d.line([x, cy - 4, x + col_w, cy - 4], fill=(220, 220, 220), width=1)
        max_cy = max(max_cy, cy)
        # end column
    # Footer
    fy = H - 26
    d.rectangle([0, fy, W, H], fill=(11, 42, 74))
    d.text((mx, fy + 6), "Every story happened or was first reported on 29 November 2026, in some time zone.",
           font=font(SANS, 11), fill="white")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, "PNG", optimize=True)
    print(f"wrote {OUT} {img.size} max_column_y={max_cy}")

if __name__ == "__main__":
    main()

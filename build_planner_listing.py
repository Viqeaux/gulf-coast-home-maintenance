#!/usr/bin/env python3
"""
Frame Etsy listing images for the reserve planner from real screenshots.

The other listing builders render pages that already exist as HTML. The
planner is an .xlsx, so there is nothing to render: Etsy photos have to be
screenshots of the real workbook, because Etsy requires listing photos to
represent the actual item and a spreadsheet buyer scrolls specifically to
check the thing is real.

So this script does the half that can be automated. Take the raw captures
from the Google Sheets import (light theme, 100 percent zoom, browser chrome
cropped out) and drop them into product/listing-planner/raw/ under the names
printed by --wanted, which are also tabled in
product/etsy-listing-planner.md. This script then frames everything present
onto brand backgrounds at Etsy's 4:3 grid size: a composed hero and nine
captioned frames, numbered in the order the listing doc wants them uploaded.

Run:  python build_planner_listing.py           frames everything present
      python build_planner_listing.py --wanted  lists the raw files it wants
Out:  product/listing-planner/*.png   (gitignored, rebuilt in seconds)
"""

import base64
import os
import sys
import tempfile

from build_listing_images import HERO_H, HERO_SCALE, HERO_W, find_chrome, shot
from build_printables import OUT_DIR

LISTING_DIR = os.path.join(OUT_DIR, "listing-planner")
RAW_DIR = os.path.join(LISTING_DIR, "raw")

# The composed 4:3 hero: brand background, the pitch in type, and one real
# screenshot inset. For the planner the inset is the forecast chart with the
# reserve line dipping negative, which is the picture of the problem the
# buyer already suspects they have.
HERO = {
    "raw": "hero-chart.png",
    "kicker": "GULF COAST HOME MAINTENANCE",
    "line1": "49 systems. 30 years.",
    "line2": "One number a month.",
    "badge": "EXCEL + GOOGLE SHEETS \u00b7 NO MACROS",
}

# (output name, raw capture, caption under the frame). Order is the order a
# buyer should meet them; the reasoning lives in the listing doc. Nine plus
# the hero is ten, which is Etsy's maximum.
SHOTS = [
    ("02-dashboard", "dashboard.png",
     "The Dashboard: what is due, when, and the monthly set-aside"),
    ("03-register", "register.png",
     "The Systems Register: 49 systems, already priced, yours to override"),
    ("04-forecast", "forecast.png",
     "The 30-Year Forecast: every year's spending, and the reserve line"),
    ("05-quick-check", "quick-check.png",
     "Quick Check: twelve common systems, three plain answers each"),
    ("06-reference", "reference.png",
     "Reference Data: every cost with its published source named"),
    ("07-setup", "setup.png",
     "Setup: build year, region and inflation. Three minutes"),
    ("08-start-here", "start-here.png",
     "START HERE: three steps, written for non-spreadsheet people"),
    ("09-replacement-log", "replacement-log.png",
     "The Replacement Log: what you replaced, when, and what it really cost"),
    ("10-register-override", "register-override.png",
     "Your quote always wins: the override column, and everything follows it"),
]

CSS = """
  html, body { margin:0; padding:0; background:#f4efe4; }
  .frame {
    width:%(w)spx; height:%(h)spx; background:#f4efe4;
    display:flex; flex-direction:column; align-items:center;
    justify-content:center; gap:34px; box-sizing:border-box;
    padding:70px 80px; font-family: Georgia, serif;
  }
  .shotcard {
    max-width:100%%; max-height:78%%; display:flex;
    background:#ffffff; border:1px solid #d8d1c0;
    box-shadow:0 18px 44px rgba(60,50,30,.18);
    padding:14px; box-sizing:border-box;
  }
  .shotcard img {
    max-width:100%%; max-height:100%%; width:auto; height:auto;
    object-fit:contain; display:block; margin:auto;
  }
  .caption {
    font-size:44px; font-style:italic; color:#4a4336; text-align:center;
    max-width:86%%; line-height:1.3;
  }
  .hero { flex-direction:row; gap:64px; padding:90px; }
  .hero .text { flex:0 1 44%%; display:flex; flex-direction:column; gap:30px; }
  .hero .shotcard { flex:1 1 52%%; max-height:100%%; }
  .kicker { font-size:30px; letter-spacing:.24em; color:#8a7f66; }
  .line { font-size:88px; line-height:1.12; color:#2e2a22; }
  .badge {
    font-size:30px; letter-spacing:.12em; color:#4a4336;
    border-top:2px solid #c9c0ab; padding-top:26px;
  }
""" % {"w": HERO_W, "h": HERO_H}

PAGE_HTML = """<!doctype html><html><head><meta charset="utf-8"><style>
%(css)s
</style></head><body>
<div class="frame">
  <div class="shotcard"><img src="%(src)s"></div>
  <div class="caption">%(caption)s</div>
</div>
</body></html>"""

HERO_HTML = """<!doctype html><html><head><meta charset="utf-8"><style>
%(css)s
</style></head><body>
<div class="frame hero">
  <div class="text">
    <div class="kicker">%(kicker)s</div>
    <div class="line">%(line1)s<br>%(line2)s</div>
    <div class="badge">%(badge)s</div>
  </div>
  <div class="shotcard"><img src="%(src)s"></div>
</div>
</body></html>"""


def data_uri(path):
    """Embed the capture so the temp page needs no file access flags."""
    with open(path, "rb") as f:
        return "data:image/png;base64," + base64.b64encode(f.read()).decode()


def print_wanted(hero, shots, raw_dir):
    print("Raw captures wanted in %s\\:" % raw_dir)
    rows = [(hero["raw"], "the hero inset")] + [(r, c) for _, r, c in shots]
    for raw, what in rows:
        mark = "ok  " if os.path.exists(os.path.join(raw_dir, raw)) else "    "
        print("  %s%-24s %s" % (mark, raw, what))


def compose(listing_dir, raw_dir, hero, shots, hero_name="01-hero"):
    """Frame every capture present. Returns the list of missing raw files."""
    chrome = find_chrome()
    if not chrome:
        print("No Chrome or Edge found.")
        sys.exit(1)
    os.makedirs(raw_dir, exist_ok=True)

    jobs = [(hero_name, hero["raw"], None)] + list(shots)
    missing = [raw for _, raw, _ in jobs
               if not os.path.exists(os.path.join(raw_dir, raw))]

    with tempfile.TemporaryDirectory() as tmp:
        for name, raw, caption in jobs:
            raw_path = os.path.join(raw_dir, raw)
            if not os.path.exists(raw_path):
                continue
            if caption is None:
                html = HERO_HTML % dict(css=CSS, src=data_uri(raw_path), **hero)
            else:
                html = PAGE_HTML % dict(css=CSS, src=data_uri(raw_path),
                                        caption=caption)
            html_path = os.path.join(tmp, name + ".html")
            with open(html_path, "w", encoding="utf-8") as f:
                f.write(html)
            out = os.path.join(listing_dir, name + ".png")
            shot(chrome, html_path, out, HERO_W, HERO_H, HERO_SCALE)
            print("wrote %s" % out)

    return missing


def main(listing_dir=LISTING_DIR, raw_dir=RAW_DIR, hero=HERO, shots=SHOTS):
    if "--wanted" in sys.argv:
        print_wanted(hero, shots, raw_dir)
        return
    missing = compose(listing_dir, raw_dir, hero, shots)
    if missing:
        print("\nStill missing from %s\\:" % raw_dir)
        for raw in missing:
            print("  %s" % raw)
        print("Capture these from the Google Sheets import, then rerun.")
        sys.exit(1)
    print("\nAll ten framed into %s" % listing_dir)


if __name__ == "__main__":
    main()

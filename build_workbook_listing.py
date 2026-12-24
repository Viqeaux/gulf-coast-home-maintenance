#!/usr/bin/env python3
"""
Frame Etsy listing images for the storm workbook from real screenshots.

Same situation and same machinery as build_planner_listing.py, which holds
the shared framing code: the workbook is an .xlsx, so the photos have to be
screenshots of the real thing. Take the raw captures from the Google Sheets
import (light theme, 100 percent zoom, browser chrome cropped out), drop
them into product/listing-workbook/raw/ under the names printed by
--wanted, and this frames everything present at Etsy's 4:3 grid size.

The hero inset is the money screenshot: Coverage & Deductibles with a
$400,000 dwelling limit and a 2 percent wind deductible resolving to
$8,000. That one image is the pitch, and QA case 2 asserts the number.

Run:  python build_workbook_listing.py           frames everything present
      python build_workbook_listing.py --wanted  lists the raw files it wants
Out:  product/listing-workbook/*.png   (gitignored, rebuilt in seconds)
"""

import os

from build_planner_listing import main
from build_printables import OUT_DIR

LISTING_DIR = os.path.join(OUT_DIR, "listing-workbook")
RAW_DIR = os.path.join(LISTING_DIR, "raw")

HERO = {
    "raw": "hero-coverage.png",
    "kicker": "GULF COAST HOME MAINTENANCE",
    "line1": "A 2% wind deductible",
    "line2": "is not a small number.",
    "badge": "EXCEL + GOOGLE SHEETS \u00b7 NO MACROS",
}

# (output name, raw capture, caption under the frame). Order is the order a
# buyer should meet them; the reasoning lives in the listing doc. Nine plus
# the hero is ten, which is Etsy's maximum.
SHOTS = [
    ("02-dashboard", "dashboard.png",
     "The Dashboard: your real out-of-pocket, proved inventory, and the claim"),
    ("03-coverage", "coverage.png",
     "Coverage & Deductibles: every percentage resolved into dollars"),
    ("04-inventory", "inventory.png",
     "The Home Inventory: 500 rows, with the sub-limit warnings"),
    ("05-supplies", "supplies.png",
     "The Supply Calculator: your household, your pets, your days"),
    ("06-damage-log", "damage-log.png",
     "The Damage Log: wind and flood are different policies"),
    ("07-claim-log", "claim-log.png",
     "The Claim Call Log: who said what, and their direct number"),
    ("08-receipts", "receipts.png",
     "Receipts & Loss of Use: the two buckets insurers pay from"),
    ("09-contractors", "contractors.png",
     "Contractor Comparison: three bids, red flags scored"),
    ("10-start-here", "start-here.png",
     "START HERE: three steps, written for non-spreadsheet people"),
]


if __name__ == "__main__":
    main(listing_dir=LISTING_DIR, raw_dir=RAW_DIR, hero=HERO, shots=SHOTS)

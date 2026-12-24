# Etsy listing: the reserve planner

Everything to paste into a fourth listing on **etsy.com/shop/GulfCoastHomeCare**.

Nothing here is generated, so edit it freely. What it points at *is*
generated: run `python build_planner.py` and the workbook appears in
`product/gulf-coast-reserve-planner.xlsx`.

**This is the fourth paid product at $34.99.** The others are the personal kit
at $12.99 ([etsy-listing.md](etsy-listing.md)), the realtor edition at $39
([etsy-listing-realtor.md](etsy-listing-realtor.md)) and the storm binder at
$16.99 ([etsy-listing-binder.md](etsy-listing-binder.md)). The free products
are the calendar feeds and the replacement cost calculator on
gulfcoasthomemaintenance.com. Etsy field limits are noted where they bite.

---

## What makes this listing different: it is a spreadsheet

Everything else in the shop is a PDF you print. This is an .xlsx you type
into, and three things follow from that.

**The buyer is different.** The kit buyer wants to be told what to do in
March. This buyer wants a number: what the house will cost, in which year,
and what to put aside monthly so the roof year is boring. That is a
budgeting mindset, so the listing talks in dollars from the first line.

**The objection is different.** Printable buyers worry about page size.
Spreadsheet buyers worry about three things: will it work in Google Sheets,
will Excel throw a macro warning, and will I break it. The description
answers all three early, because the honest answers (yes, no macros at all,
and there is an override column so you cannot break the engine) are
genuinely better than the category's norm.

**The numbers have to be defensible.** A checklist can say "roofs wear out."
A planner that ships a dollar figure for 49 systems is making 49 claims. So
the costs were checked against published trade figures (HomeGuide's 2026
cost guides, Remodeling's Cost vs Value 2025, InterNACHI's life expectancy
charts) in December 2026, and the Reference Data tab names the source next
to every row. That is the credibility moat: nobody else in this category
shows their work.

**January is the window.** The kit sells to people being responsible in the
new year, and this is the same impulse with a bigger number attached. The
kit-plus-planner bundle is the January pairing (see Price).

## Listing type

**Digital, instant download.** Answer *yes* to "Is this a digital file?"
during setup. No shipping profile, no physical variant, no custom options
and no variations: nothing at checkout should promise anything that depends
on you being awake.

## Files to upload

One file. Etsy allows five; this is one workbook, far under the 20 MB cap.

| File | |
|---|---|
| `product/gulf-coast-reserve-planner.xlsx` | 9 tabs, 49 systems, 30-year forecast |

Not zipped, for the usual reason: a zip makes someone on a phone do work
before they can see what they bought. The .xlsx opens directly in Excel,
uploads directly to Google Sheets, and opens in LibreOffice.

## Title

*140 characters max, 14 words or fewer, no repeated words. This is 104 and 14.*

```
Home Maintenance Planner: Replacement Budget Spreadsheet, 49 Systems Tracker for Excel and Google Sheets
```

Search results truncate around 60 characters, so what most people see is
`Home Maintenance Planner: Replacement Budget Spreadsheet, 4...`. The two
head terms (`home maintenance planner`, `budget spreadsheet`) land inside
the visible half. `Excel` and `Google Sheets` sit past the cut on purpose:
they are match terms, not persuasion, and the format question is answered by
the photos before anyone reads word eleven.

## Description

Etsy shows only the first few lines before "expand", so the opening two
paragraphs carry the whole pitch and have to stand alone.

```
A three tab shingle roof on the Gulf Coast is a 12 year roof, and replacing it runs five figures. A water heater is a 9 year tank. An AC condenser in this heat is 11 years. None of that is a maintenance opinion: it is a schedule, and your house is already somewhere on it.

This is a home maintenance and replacement budget spreadsheet for Excel and Google Sheets. Enter what year things were installed, and it tells you what is due, in which year, roughly what it will cost in that year's dollars, and the one number most people want: what to put aside per month so the money exists before the roof does not. 49 systems, a 30 year forecast, and every default cost checked against published trade figures with the source named next to it.

HOW IT WORKS

Three steps, spelled out on the START HERE tab.

1. SETUP. Your home's build year, your region (seven regional cost factors, Gulf South is the baseline), and the inflation rate the forecast should assume.
2. THE SYSTEMS REGISTER. 49 systems are already listed with honest lifespans and installed costs. Mark what your house has, enter the install year where you know it, and your own quote in the override column where you have one. Do not know a year? Leave it and the planner still forecasts, it just says so honestly.
3. READ THE ANSWER. The Dashboard totals what is overdue, what is due in the next five years, and the monthly set aside. The 30 Year Forecast charts your reserve balance year by year, and the dip below zero is the year that is currently unfunded.

WHAT IS INSIDE

9 tabs, formulas only.

• START HERE: the three steps, and what the colors mean
• Setup: build year, region, inflation, reserve starting balance
• Quick Check: twelve common systems with three plain answers each, for a ten minute first pass before the full register
• Systems Register: all 49 systems, with status, install year, condition, your override, and what it changes
• Dashboard: the totals, the next five years, and the monthly number
• 30 Year Forecast: year by year spending and the reserve line, charted
• Replacement Log: a permanent record of what you replaced, when, and what it actually cost
• Reference Data: every lifespan, every cost, every range, and the published source for each row

THE PART THAT IS USUALLY MISSING

Every free template asks you to type in your own guesses. This one ships the numbers: 2026 installed costs for the Gulf South, each with a typical range, each adjusted by your regional factor, and each checked in December 2026 against published trade figures (HomeGuide cost guides, Remodeling's Cost vs Value report, InterNACHI's life expectancy charts). The Reference Data tab says which source backs which row, and 19 of the lifespans match the Big Ticket Watch List in this shop's maintenance kit, so the two products tell one story.

Every number is a starting point, not a quote. The register has an override column, your figure always wins, and the whole forecast follows it instantly.

THE FORMAT QUESTIONS, ANSWERED HONESTLY

Works in Excel, Google Sheets, and LibreOffice. To use Google Sheets: upload the file to Drive, open it, and go to File then Save as Google Sheets once. Everything, including the chart, survives the import.

No macros. Nothing to enable, no security warning, no code: plain formulas you can click on and read. The engine is validated by an automated test suite before every release.

You cannot break it. Enter anything in the input columns; the calculation columns are separate. Worst case, download the file again.

WHO IT IS FOR

Anyone who just bought a house and wants to know what they actually signed up for. Anyone whose house is past year ten, where the quiet years end. Anyone saving a lump sum against "whatever breaks next" and wondering if it is enough. And anyone doing a January money reset who wants the house line in the budget to be a real number instead of a guess.

WHAT YOU GET

One .xlsx workbook, 9 tabs, instant download the moment checkout completes. Nothing is mailed. Undated: the forecast runs 30 years from whatever year you open it.

HOW YOU MAY USE IT

Personal use license. Use it for your own household on as many of your own devices as you like, and make as many copies for yourself as you like. Please do not resell the file, share it as a file, or list it anywhere as your own. If someone wants a copy, send them the listing.

ALSO IN THE SHOP

The Gulf Coast Home Maintenance Calendar, a 27 page printable kit: twelve months of tasks, the Big Ticket Watch List, and the when and how for everything this planner prices. The planner tells you the year and the dollars; the kit tells you what to do every month so those years arrive on schedule and not early. They are built to be used together.

FREE FOR YOUR PHONE

Twelve months of Gulf Coast home maintenance are also available free as three subscribe-able calendars that drop into Google, Apple or Outlook and repeat every year. No purchase needed. Subscribe free at gulfcoasthomemaintenance.com.

If anything is wrong with your download, message me and I will fix it, and the fix reaches everyone rather than just you.

Planning guidance, not financial advice and not a quote. Real prices vary by home, access, materials and market: the planner exists to make the conversation with your contractor an informed one, and every figure in it can be overridden with your own.
```

## Tags

*13 tags, 20 characters each, max. Every one below is inside the limit.*

```
home maintenance
maintenance tracker
home repair budget
budget spreadsheet
excel template
google sheets
new homeowner gift
home planner
house spreadsheet
home budget planner
reserve fund
home systems
housewarming gift
```

Four describe the job (`home maintenance`, `maintenance tracker`, `home
repair budget`, `home systems`), four catch the format searchers (`budget
spreadsheet`, `excel template`, `google sheets`, `house spreadsheet`), two
catch the budget-reset searcher (`home budget planner`, `reserve fund`), and
two are the shop's proven gift terms (`new homeowner gift`, `housewarming
gift`), both genuinely true: this is the most useful closing gift in the
shop after the kit itself.

Deliberately absent: `home maintenance planner` (22 characters, over the
limit; the title carries it), and anything with `hurricane` (wrong buyer,
wrong season; the workbook and binder own those terms).

## Materials

Etsy's materials field is a second, weaker keyword surface. Reuse what the
tags could not fit.

```
home maintenance planner
replacement cost guide
capital expense plan
home reserve study
spreadsheet template
xlsx no macros
works in google sheets
```

## Photos

Etsy crops the search-grid thumbnail to **4:3**, so the first image is
composed at 4:3 rather than being a raw screenshot.

Put **49 SYSTEMS, 30 YEARS, EXCEL + GOOGLE SHEETS** on the hero, and make
the image itself the forecast chart: the reserve line dipping below zero is
the single most persuasive pixel in the product, because it is the picture
of the problem the buyer already suspects they have.

**Every image is a screenshot of the real workbook.** There are no page
renders to reuse here: take the screenshots from the Google Sheets import
(that is what most buyers will use, and it proves the import claim), light
theme, 100 percent zoom, browser chrome cropped out. Drop the raw captures
into `product/listing-planner/raw/` with the names below, then run
`python build_planner_listing.py`, which frames all ten onto brand
backgrounds at Etsy sizes, into `product/listing-planner/`.

| # | Raw file | What the capture shows |
|---|---|---|
| 1 | `hero-chart.png` | The 30-Year Forecast chart alone, reserve line dipping negative |
| 2 | `dashboard.png` | Dashboard, with a filled example so the totals are non-zero |
| 3 | `register.png` | Systems Register, top rows, a few install years and one override entered |
| 4 | `forecast.png` | 30-Year Forecast tab, table plus chart |
| 5 | `quick-check.png` | Quick Check, a few answers chosen |
| 6 | `reference.png` | Reference Data, source column in frame, the credibility shot |
| 7 | `setup.png` | Setup, filled with the worked example (build year 2005) |
| 8 | `start-here.png` | START HERE, the three steps |
| 9 | `replacement-log.png` | Replacement Log with one example row |
| 10 | `register-override.png` | Register scrolled to the override column, showing a figure winning |

Images 3 and 10 are a pair on purpose, same logic as the binder's inventory
pair: 3 shows the product doing its job, 10 shows that the buyer stays in
charge of the numbers. Do not substitute prettier tabs to make the grid look
busier; a spreadsheet buyer is checking whether the thing is real.

## Featured video

None at launch. The one worth making later is fifteen silent seconds of one
edit: type a roof quote into the override column and watch the Dashboard
monthly number and the forecast chart move. That is the whole product in one
cut, but it needs a screen recording of the real file, which is a Chad task,
not a build script.

## Category and attributes

- **Category:** Paper & Party Supplies, Paper, Calendars & Planners
  (same category the kit resolved to; Etsy has no better home for
  spreadsheets and search does the work anyway)
- **Type:** Digital download
- **Holiday / occasion:** leave empty
- **Renewal:** Automatic

## Price

**$34.99.**

Etsy takes roughly $0.20 to list, 6.5% of the sale, and about 3% plus $0.25
to process payment, so $34.99 nets about **$31.22**.

Top of the $20 to $35 range this product was specced at, for the same
reason the other listings price high in their ranges: the shop's constraint
is traffic, not conversion. At single digit visits a day, pricing at $24.99
instead would not create a buyer who otherwise balked; it would only hand
back ten dollars per buyer who was coming anyway. And the price sits next
to the product's own numbers: a buyer deciding whether $34.99 is worth it
has, on the same screen, just read that one roof is five figures.

Why not past $35: above that a digital file stops being an impulse and
starts being compared to real reserve study software, which is a comparison
this product does not need to invite.

**The January bundle.** Kit ($12.99) plus planner ($34.99) is $47.98 bought
separately. Worth creating as a third listing at **$44.99** ("the year,
planned and priced"): the kit's two PDFs plus the planner's .xlsx is three
files, inside Etsy's five file limit. January is the month both products
sell to the same impulse, and the bundle is the natural upsell from the
kit's own listing.

## Frequently asked questions

**Does it work in Google Sheets?**
Yes. Upload the .xlsx to Drive, open it, File, Save as Google Sheets, once.
Formulas, formatting, dropdowns and the forecast chart all survive the
import. It also works in Excel (2016 or later, and 365) and LibreOffice.

**Are there macros?**
No. Plain formulas only, nothing to enable, no security warning. Every
formula is visible and clickable.

**Where do the costs come from?**
They are 2026 installed costs for the Gulf South, adjusted by the regional
factor you pick on Setup, and checked in December 2026 against published
trade figures: HomeGuide's cost guides, Remodeling's Cost vs Value 2025
report, and InterNACHI's life expectancy charts. The Reference Data tab
names the source for every row. They are starting points, not quotes, and
your own figure in the override column always wins.

**My house is not on the Gulf Coast. Is this still useful?**
Yes. Setup has seven regional cost factors, and the lifespans are the
conservative coastal numbers, so elsewhere your systems should only outlast
the plan. The Gulf is the baseline because that is where this shop lives.

**I do not know what year my roof was installed. Can I still use it?**
Yes. Leave the year blank and the planner forecasts from a stated
assumption instead of pretending to know, and says so in the status column.
Your county appraisal record usually has the build year, and the kit in
this shop shows how to read the clues for the rest.

**What is the difference between this and the maintenance kit?**
The kit is the whole year on paper: what to do each month, the Watch List,
the how. This is the money: which year each system goes, what it costs, and
the monthly set aside. The lifespans agree with each other on purpose. Most
buyers who like one end up wanting both.

**Is it dated?**
No. The forecast runs 30 years from whatever year you open it, so the same
file works this year and every year after.

---

## After it is published

1. Copy the **listing** URL, `https://www.etsy.com/listing/<id>/<slug>`,
   not the shop URL.
2. **Flip the free calculator's buy slot.** `build_calculator.py` has a
   `BUNDLE_URL` constant waiting for exactly this URL. Set it, rebuild,
   and the calculator's empty slot becomes a buy button on the page that
   already walks its visitor through the planner's own math. That is the
   whole reason the free calculator exists, and it is a one line change
   plus a rebuild, commit and version.
3. Add a line to the kit's listing description pointing here, the way it
   already points at the realtor edition: the kit tells you what is on a
   clock, this prices the clock.
4. Create the kit-plus-planner bundle listing at $44.99 (see Price), in
   time for January.
5. Email the MailerLite list. A "what will the house cost this year"
   spreadsheet in the first week of January is exactly what that list was
   kept for.
6. Update HANDOFF.md's product table and cut a version.

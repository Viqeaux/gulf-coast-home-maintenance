# Handoff

Everything a fresh session needs to pick this up. Read this first, then
[README.md](README.md) for how the build works and [CHANGELOG.md](CHANGELOG.md)
for why things are the way they are.

Current version **v1.47.0**. Everything below is live unless marked otherwise.

---

## The products

| | What | Where | Price |
|---|---|---|---|
| **The calendar** | Three subscribe-able `.ics` feeds, one per tier, plus the site and the calendar contents page that hand them out | <https://gulfcoasthomemaintenance.com> | Free, and stays free |
| **The kit** | Every printable page, 27 of them, in two PDFs: print and fillable | Etsy only | $12.99 |
| **The agent edition** | The same 27 pages branded for a realtor, plus a 4 page leave-behind. Four PDFs, print and fillable of each | Etsy only | $39 |
| **The storm season binder** | 33 pages, mostly blanks: policies, room by room inventory, supply calculator, the countdown, shutdown, damage log, claim log, contractor vetting. Two PDFs, print and fillable | Etsy | $16.99 |
| **The reserve planner** | One spreadsheet, nine tabs. Quick Check, 49 systems, the IDK engine, a 30 year forecast and a funding dashboard. Built 2026-08-16, costs verified and listing written 2026-12-24, **not listed yet** | Etsy, plus a Sheets copy link | $34.99. See below |
| **The storm season workbook** | One spreadsheet, ten tabs. The companion to the binder: deductibles in dollars, a 500 row inventory against the contents limit, the supply calculator, the damage log subtotaled by policy side, receipts and loss of use, the claim log, four contractors scored. Built 2026-08-16, listing written 2026-12-24, **not listed yet** | Etsy, plus a Sheets copy link | $27.99. See below |
| **The free calculator** | Four systems of the forty-nine, on the site. The teaser for the planner, and the only page that gives before it asks | <https://gulfcoasthomemaintenance.com/calculator/> | Free, and stays free |

**The binder is a different buying moment from the kit, and that is the point.**
The kit is a calm January purchase by somebody being responsible. The binder is
bought in August with a cone on the television. Chad's call, 2026-08-15: peak of
season is September 10, so the listing is the thing standing between this and
the revenue, not the build.

The words matter and were confused once already. **"Calendar" means the feeds.
"Kit" means the printables.** A previous session built the printable as a free
download, which is the opposite arrangement, and unwinding that touched the buy
slot, the section labels, the README and the listing copy.

**The step-by-step detail is kit only.** Settled by Chad on 2026-08-15 in
1.10.0. `docs/guides/` used to print all of `STEPS`, the tools, the numbered
steps and the caution, free to anyone, which gave away the thing the kit is
sold on. It now lists the thirty-six jobs and the month each falls in, which is
what the `.ics` feeds publish anyway, and points at the kit for the method.
Read "What the site may publish" in [README.md](README.md) before adding
anything to that page, including structured data.

**Owner:** Chad. Bought his first house at forty-five, built the list for
himself before it was a product. That origin is in the Etsy About section and is
the strongest thing in the listing. Do not embellish it.

## Live things

- **Site:** <https://gulfcoasthomemaintenance.com> (GitHub Pages, custom domain,
  HTTPS enforced). The old `viqeaux.github.io/gulf-coast-home-maintenance`
  redirects, so anything already pointing there still works.
- **Repo:** <https://github.com/Viqeaux/gulf-coast-home-maintenance>, **public**.
- **Etsy shop:** GulfCoastHomeCare
- **Etsy listing, the kit:** <https://www.etsy.com/listing/4555777332/new-homeowner-gift-undated-gulf-coast>
- **Etsy listing, the agent edition:** <https://www.etsy.com/listing/4556335504/realtor-closing-gift-branded-gulf-coast>
- **Etsy listing, the storm binder:** <https://www.etsy.com/listing/4556502794/hurricane-prep-binder-printable-home>
  Published by Chad 2026-08-15, and on the site the same day in 1.11.0 as
  section 05.
- **Thermal report tool:** <https://thermal.gulfcoasthomemaintenance.com>,
  **not part of this site and not this repo.** It is a Next.js app in
  `C:\Users\ChadL\Documents\thermal-report-app` (own repo,
  <https://github.com/Viqeaux/thermal-report-app>), running on Chad's office PC
  and reached through a free Cloudflare tunnel. Password gated in `src/proxy.ts`
  and `noindex`. Two halves start at boot: the `cloudflared` Windows service and
  the scheduled task "Thermal Report Builder". The only thing this repo knows
  about it is `PRIVATE_TOOL` in `site_chrome.py`, which puts the footer link
  there. Set up 2026-09-30, verified end to end.
- **Email:** MailerLite, group **"General Signups"**, double opt-in on. It began
  as a waitlist for the kit and the buy button retired that job, so in 1.6.0 it
  became a general "hear about the next one" list living at the end of the free
  calendar section. The form endpoint is a form ID, so renaming the group did
  not move it and no code depends on the name.

## Build

**A full site build is four commands, and the order matters.**
`build_resource_pages.py` writes whole pages without chrome and must go first,
or `build_chrome.py` will inject into the old copies and the new ones will ship
bare. `build_chrome.py` then reads `site_chrome.py` and writes the bar and the
footer into the hand-written pages; the last two generate `/guides/` and
`/calculator/` and import the same functions, so the chrome cannot differ
between them. Getting this order wrong is silent: the build reports success and
four resource pages lose their navigation.

```bash
python build_resource_pages.py  # FIRST: the generated shelf pages, chrome-less
python build_chrome.py          # the shared bar and footer, into the hand-written pages
python build_calendars.py       # feeds + calendar contents page, into docs/
python build_printables.py      # the kit PDF, into product/
python build_fillable.py        # the fillable twin, needs the PDF above first
python build_listing_images.py  # nine Etsy photos from the real pages
python build_video.py           # the 14 second Etsy listing video
python build_agent_edition.py   # the realtor edition, four PDFs. --logo bakes one in
python build_agent_listing.py   # nine photos for the realtor listing
python build_video.py --agent   # the realtor cut of the video
python build_pins.py            # eight Pinterest pins, 1000x1500
python build_site_images.py     # shop covers + nine page previews, into docs/img/
python build_brand.py           # shop icon and banner
python check_links.py           # finds curated videos that have died
python optimize_images.py       # after replacing docs/img/hero.png

python build_planner.py                   # the reserve planner, one .xlsx, into product/
python qa_planner.py                      # builds it, calculates it, runs the eleven cases
python qa_planner.py --checklist          # the five checks to do by hand in Sheets
python build_planner_listing.py           # ten Etsy photos, framing screenshots from product/listing-planner/raw/
python build_planner_listing.py --wanted  # lists the raw captures still needed
python build_calculator.py                # the free calculator, into docs/calculator/

python build_storm_binder.py              # the binder, print PDF, into product/
python build_storm_binder.py --fillable   # both PDFs, 1,876 form fields
python build_storm_binder.py --fill-report  # lists pages with space going spare
python build_binder_listing.py            # ten Etsy photos for the binder
python build_video.py --binder            # the 14 second binder video

python build_workbook.py                  # the storm workbook, one .xlsx, into product/
python qa_workbook.py                     # builds it, calculates it, runs the fifteen cases
python qa_workbook.py --checklist         # the six checks to do by hand in Sheets
python build_workbook_listing.py          # ten Etsy photos, framing screenshots from product/listing-workbook/raw/
```

Content lives in six files: `build_calendars.py` holds the 36 tasks and the
`GUIDES` video table, which are the free half; `task_steps.py` holds the
step-by-step detail, `kit_sections.py` the seven conditional sections,
`binder_pages.py` all of the binder's writing, `planner_data.py` the planner's
49 systems with their lifespans and costs, and `workbook_data.py` the storm
workbook's lists and rule text, all five of which are **paid product only and
must not reach the site**.

**The planner needs `openpyxl`, the first dependency the project has had.**
`pip install openpyxl`. `qa_planner.py` also needs `formulas`, which is a test
dependency rather than a build one: nothing a buyer receives depends on it.

**The binder imports the kit's design system rather than copying it.**
`build_storm_binder.py` pulls `CSS`, `page()` and `esc()` out of
`build_printables.py`, and reuses `build_fillable.stamp()` for the fillable
twin. So the two products look like one shop, and a fix to the kit's type or
footer fixes the binder too. Only what the binder invents, the record blanks,
the log tables, the calculator, lives in its own `BINDER_CSS`.

**The binder build checks every page for overflow, and it is not optional.**
The kit learned the hard way that a page can run past its sheet invisibly and
come out truncated in the PDF. `--fill-report` also names pages using less than
85 percent of the sheet, which on a product made of blanks is writing space the
buyer paid for and did not get. Note that `.sheet` is `flex: 1`, so measuring
its own `scrollHeight` can never report short: the check measures how far the
content reaches instead.

**The site is six pages now, and three of them are hand-written.** (The count
predates the resource pages; there are eighteen HTML pages in `docs/` today.)

| Page | What it is for | Written how |
|---|---|---|
| `/` | Say what this is, prove it is Gulf specific, hand over one calendar | Hand-written `docs/index.html` |
| `/calendars/` | The four feeds one at a time, plus all the setup help | Hand-written `docs/calendars/index.html` |
| `/shop/` | Sell the three printables | Hand-written `docs/shop/index.html` |
| `/guides/` | The schedule, thirty-six jobs and their months | Generated by `build_calendars.py` |
| `/calculator/` | The free teaser for the reserve planner | Generated by `build_calculator.py` |
| `/resources/strengthen-mississippi-homes/` | First resource page: the roof grant, pointer form | Hand-written, prose layout like `privacy.html` |

**The 1.25.0 redesign, from an external design review Chad commissioned and
told a session to follow in full.** The review's frame, now the site's:
a Gulf Coast field guide, styled the way the product PDFs already are.
Newsreader and Inter from Google Fonts (stacks in `theme.css` as
`--font-serif`/`--font-sans`, full system fallbacks, fonts origins added to
every measured page's CSP, disclosed in `privacy.html`), the PDF palette in
`theme.css`, one nav bar on every hand-written page (Calendar, Storm prep,
Tools, Resources, Shop, plus the one filled free-calendar button), a
structured footer, and the home page rebuilt in the review's section order,
including a "this month" hero card and section filled from
`docs/month-tasks.js`, which `build_calendars.py` now generates from `TASKS`
(titles only, the free half by construction). The home page's phone-screen
counts in older notes predate this rebuild.

**Three of the review's ideas were adapted on purpose, not skipped by
accident.** Readable interior pages would reverse the 1.10.0 paid-content
line by the back door, so the "pages on a kitchen table" section uses the
existing protective crops, arranged rather than enlarged. The founder photo
waits on Chad supplying one. The nav's Tools and Resources entries list only
what exists.

**1.26.0 finished the job against visual mockups Chad approved** ("I like
this design"): dark topbar with the gold serif wordmark, the light split
hero with the photo as an object and the month card floating on it, the
five-row climate chart with the pressures as an icon row, chip tier cards,
View Details product cards, the benefits row under the fanned pages, the
calculator rebuilt as the mockup's tool (stepper, Check My House, per-system
cards with wear bars and status chips), and `/resources/` as a real index
page that the nav's Resources link now points at. **1.27.0 took the layout
full width on Chad's screenshot approval**: the wrap is 71rem everywhere, the
hero photo bleeds to the viewport edge with the month card floating on it,
and the text-column components (picker, month card, mini calculator, buy
cards, signup) carry their own width caps so they stay readable.

**1.28.0 finished the mockup set.** The two resource articles the mockups
kept showing with invented dates now exist for real: the flood insurance
30-day rule (attributed to FloodSmart, checked 2026-08-22) and wind
mitigation discounts (state facts attributed to IBHS's incentives directory,
LDI verified directly, checked 2026-08-22; tdi.texas.gov refused connections
at check time, so Texas carries no regulator link until one is verified).
`/storm/` is the Storm Season landing page the nav's Storm prep entry now
points at, four phases kept at the free-side level with the binder as the
system. The nav has real dropdowns under Tools and Resources, the This Month
section is four checklist columns fed by `month-tasks.js` (which now carries
the Monthly Rounds titles), and the calculator shows the kit's ranges beside
its verdicts with a build-time check that the planner figure sits inside the
kit range. The one mockup item still refused: 3D product cover renders,
because the real covers are the real product.

**1.29.0 is the final convergence, and it caught a real bug.** The hero is
photographic again, the home page halved (picker to /calendars/, signup to
the footer, This Month and an inline borrowed-time panel sharing one
two-panel section fed by `calc-widget.js`), and the nav gained a Guide item.
Moving the picker exposed that **every feed button on /calendars/ had handed
out 404 addresses since 1.22.0**: `calendar-buttons.js` built URLs from the
page's own directory. It now uses the site origin. Nobody had reported it in
the intervening versions, which is the traffic constraint stated as a bug
report. The mockup set's invented content (garden tasks, rewritten story,
fake products and stats) was not reproduced: the layout is theirs, the facts
are ours.

**The grants shelf went multi-state in 1.30.0**, on Chad's direction: Alabama
(strengthenalabamahomes.com verified directly) and Louisiana
(ldi.la.gov/fortifyhomes verified directly, including the parish list and the
rounds-closed status) joined Mississippi. **Florida shipped in 1.31.0** (mysafeflhome.com and its 2025-26 Program
Terms PDF verified directly) and **Texas completed the set in 1.32.0** (TDI
and TWIA verified directly once tdi.texas.gov came back reachable): the
honest page, since no statewide Texas FORTIFIED grant exists, mapping the
WPI-8 system instead. **The five-state grants shelf is complete.** The next
resource pages should come from Search Console query data once it
accumulates, not from guessing. The
Search Console verification file `docs/googlef6be8e2fccfd7d3c.html` must stay
in the repo forever: Google re-checks it, and removing it un-verifies the
property. The sitemap was submitted 2026-08-22; a first "Couldn't fetch"
status is a known Search Console lag quirk, confirmed not to be a real fetch
problem.

**Resource pages follow the pointer rule and carry a checked date.** See "The
direction" below before writing one. The sitemap is hand-maintained and a new
page goes in it in the same commit; `/shop/` and `/calendars/` were missing
from it from 1.22.0 until 1.24.0, which is the failure mode.

**Edit the Python for the generated two, not their output.** Everything in
`product/` is generated as well.

**The split happened in 1.22.0 and the reason is worth keeping.** On one page
the products sat between the argument and the free calendars, which put the
thing the site is named after at 77 percent scroll depth on a phone: screen
18.2 of 23.7, against the first buy button at 2.3. Split, the home page is 11.1
screens and the free calendars sit at 6.2.

**The home page carries the picker, not the four cards.** Chad's call,
2026-08-21: showing the individual feed cards and the picker together made the
reader choose between two ways of choosing. The picker answers the question
most people actually have, which is "just give me a calendar", so it is the
prominent one and the cards moved to `/calendars/` with the setup help.

**`docs/calendar-buttons.js` is shared by the home page and `/calendars/`.**
The feed buttons, the preview warning, the Android note, the clipboard handler
and the picker all live in it. Everything is guarded by an existence check, so
the file is safe on any page, and it returns immediately where there is no
`#calendars` section. Same reasoning as `site.css`: a thing two pages share
cannot live inside one of them.

**`docs/nav.css` is the top bar, and every page with a bar loads it.** Split
out of `site.css` in 1.32.2 so the generated calculator and guides pages,
which carry their own self-contained styles, could have the same navigation
without a second copy of the rules. Adding a page means linking theme.css,
nav.css, then the page's own styles, and pasting the bar markup with the
right relative depth. Do not reintroduce nav rules into `site.css`.
**`404.html` is the exception that must use absolute paths throughout**,
because Pages serves it for a missing address at any depth and a relative
href would resolve against the wrong directory. **`privacy.html` deliberately
loads no scripts and no fonts**, which its own text promises, so its copy of
the bar renders in fallback type; do not "fix" that by adding the font link.

**`docs/site.css` is shared by all the hand-written pages.** It was an 839 line
`<style>` block inside `index.html` until the shop needed the same look. Two
pages cannot each keep a copy, for the same reason `theme.css` and
`analytics.js` exist. Anything styling both pages belongs there.

**Live Pinterest pins point at `/#edition`, `/#agents` and `/#binder`**, which
were sections on the home page until 1.22.0. GitHub Pages cannot redirect, so a
small script at the top of `index.html` rewrites those three hashes to
`/shop/`. **Do not remove it.** Those pins are published, cannot be edited in
bulk, and Pinterest is one of the few traffic sources this shop has.
[product/pinterest.md](product/pinterest.md) still lists the old addresses; new
pins should use `/shop/#...` directly.

**`docs/img/cover-*.jpg` and `preview-*.jpg` are committed build outputs, and
that is deliberate.** `build_site_images.py` makes them from renders the listing
builders already produce, but those sources live under `product/`, which is
gitignored, so a fresh clone cannot rebuild them. Committing them is the only
way the site has images after a clone.

**The previews are crops, and the crop is the protection.** Each keeps only the
top slice of its page. On a month page the slice ends exactly where
[README.md](README.md) already draws the line: the task, the one-line
instruction and the "why" are above it and are free and already public in the
feeds, and the numbered steps start below it and never reach the image file at
all. Shrinking whole pages was tried first and does not work: at 420px wide the
body text of a month page is still legible.

**Adding an image, or raising a `keep_top` fraction, is a content decision.**
Read the header of `build_site_images.py` before either. If a preview looks
thin, change which page it shows rather than showing more of the same one.

**The hero's hurricane season countdown hardcodes three dates**, in the script
at the bottom of `docs/index.html`: June 1, September 10, November 30. The same
three appear in the hero stat strip and in `binder_pages.py`. If the season
framing ever changes they all move together. The line picks whichever of the
three is next rather than printing all of them, so every branch matters: it was
checked against all 365 days of a year, and the December branch rolls to the
following June.

## Rules that are not obvious

**The repo is public and the kit is the paid product.** Everything in
`product/` except `etsy-listing.md` is gitignored. Committing the PDF would
publish the thing being sold as a free download. Check `git status` before
committing anything under `product/`.

**No em dashes, anywhere.** Chad's explicit preference. 162 were removed once
already. Use commas for short asides, full stops for independent clauses, colons
for definitions. A blind swap to commas creates splices.

**American English.** Thirty-one Britishisms were fixed once: "stabiliser",
"vapour", "colour", "labelled", plus vocabulary a spellchecker misses, like
"torch" for flashlight, "tap" for faucet, "autumn" for fall. The product claims
local expertise, and this undercuts it. It is a recurring default, so watch for
it.

**Costs in the planner: defaults yes, quotes never.** The old note under next
products said not to hardcode replacement dollar amounts at all, because they go
stale, vary by market, and a wrong number in a sold product is a support
problem. That still holds, and the planner ships 49 of them anyway, which is a
deliberate change of position rather than an oversight. Chad's call,
2026-08-16. What makes it safe is the three things that note assumed would not
exist:

1. **An override column beside every default.** Put a real quote in column N and
   the entire workbook follows your number instead of ours. `START HERE` frames
   that as the expected path, not a fallback.
2. **A visible range next to every point figure**, on the reference tab and in
   the tab's own header text. A number with a range printed beside it does not
   read as a quote.
3. **A sourcing note per row**, one of `kit`, `consensus` or `estimate`. Anything
   marked `estimate` is ours and says so.

The rule that replaces it: **a default may ship if it carries a range, a source
note and an override.** A bare number may not. The same three apply to any
regional edition, and the region factors themselves are `estimate`.

**Lifespans are locked to the kit and the kit wins.** `check_against_kit()` in
`planner_data.py` maps 19 planner systems onto `WATCH_LIST` in
`build_printables.py` and fails the build if a default drifts outside the range
the kit prints. A buyer can own both products and hold them side by side, and
the kit is the one already published in a PDF, so the planner is the one that
moves.

**Four version markers, and they must agree:** `VERSION` in
`build_calendars.py`, the footer of `docs/index.html`, an entry in
`CHANGELOG.md`, and an annotated git tag. Rebuild after changing `VERSION`, or
the guides page keeps reporting the old one. Since 1.34.0 the footer marker is
written by `build_chrome.py` on all sixteen pages, so the rebuild is what makes
them agree rather than fifteen hand edits.

**The bar and the footer are not in the pages any more.** They live in
`site_chrome.py` and are written in by `build_chrome.py`. Editing the markup
inside a `<div class="topbar">` or a `<footer>` in `docs/` is editing something
that gets overwritten on the next build. Change `site_chrome.py` and rebuild.
Everything between those two blocks is still the page's own hand-written words
and is never touched.

**`SEQUENCE` is not the version.** It lives in `build_calendars.py` and is what
tells a calendar client an event actually changed. Bump it only when task
content changes. It is at **2**: 1 was every event gaining a guide link, and 2
was 1.20.0 spreading the task dates across the month, relabelling that link, and
adding the Monthly Rounds feed. A design or infrastructure release does not need
it.

**Task dates are now the tier.** Must Do on the 1st, Should Do on the 10th,
Going Above on the 20th, and November 30 left alone because it is the close of
the season. Moving them again means another `SEQUENCE` bump and another round of
every subscriber's events shifting under them, so it is not a thing to tidy.

**There are fifteen feed addresses, not four.** The four singles are the ones
the cards hand out. The other eleven are every combination of two or more,
built by `all_combos()` and chosen by the picker in the calendar section, so
somebody who wants three of the four gets one calendar instead of three
sidebar entries. **`combo_file()` in `build_calendars.py` and the picker's
filename logic in `docs/index.html` must agree**, or the picker hands out a
404; each has a comment pointing at the other. All fifteen were exercised in a
browser at 1.21.0.

**Per-task customization needs a server and is not possible here.** Picking
individual tasks is 2^36 combinations, so it cannot be pre-built. It wants a
small Worker assembling feeds from query parameters, which is worth folding
into the Cloudflare Pages move recorded below rather than justifying alone.
House-specific tasks are a separate problem again: the conditional sections
live in `kit_sections.py` and are paid-only, so "customize for my house" is a
pricing decision before it is a technical one.

**There are four feeds, not three.** The fourth is Monthly Rounds, seven events
a month grouped by area, and it is deliberately not a fourth tier: the tiers are
levels of effort on the seasonal list, this is the routine that repeats whatever
the season. It lives in `MONTHLY_ROUNDS` rather than `TASKS`, which is what
keeps it out of the printed kit. Anything added to `TASKS` reaches the kit;
anything added to `MONTHLY_ROUNDS` does not.

**Cut versions without being asked**, when a coherent piece of work lands and is
verified. Not every commit, and not a half-finished feature.

**Verify the feeds are byte-identical** after any change that should not affect
subscribers. Hash them against the previous tag. It has caught real mistakes.

## Gotchas that cost time

**A blocked frame navigation still fires `load`, so "it loaded" is not "it
worked".** This cost six and a half weeks of signups. The form posts into a
hidden iframe and the handler took the iframe's `load` event as proof the
request completed. When the CSP refused the navigation the frame never went
anywhere, fired `load` on the empty document it was already showing, and the
page cheerfully said "check your email". Fixed in 1.38.3 by listening for
`securitypolicyviolation`. **If anything else on this site is ever judged to
have succeeded because a frame or an image fired an event, check what the
console says before believing it.**

**MailerLite has to be named TWICE in the CSP.** `form-action` lets the signup
POST; `frame-src` lets the `ml-sink` iframe it targets load the answer. Naming
only the first is what broke the signup from 1.9.0 to 1.38.3. The three pages
that carry the form are the home page, `/guides/` and `/calculator/`, and their
CSPs live in three different places: `docs/index.html` by hand,
`build_calendars.py` and `build_calculator.py` in code. **Testing the signup
means watching the console for a violation, not watching for the thank-you
message, which appears either way.**

**GitHub Pages silently misses build triggers.** Three times now the commit
landed but no deployment was created. The tell: `raw.githubusercontent.com`
shows the new content while the site shows the old. Check
`api.github.com/repos/Viqeaux/gulf-coast-home-maintenance/deployments` for the
latest sha rather than waiting longer. Fix is an empty commit.

**Check the deployment's state, not just its sha.** A queued deployment already
reports the new sha while still serving the old build, so a sha match alone says
nothing. Follow `statuses_url` and wait for `success`. On top of that the CDN
sends `Cache-Control: max-age=600`, so the site can lag a successful build by up
to ten minutes. In 1.7.0 that combination read exactly like a second failure and
sent a session chasing one that was not there.

**Never commit a `CNAME` before DNS resolves.** Doing that took the site down:
Pages starts redirecting immediately, and deleting the file does not undo it
because the domain lives in repo settings too. DNS first, `CNAME` last.

**`.gitattributes` pins `*.ics` to `-text`.** Windows autocrlf would rewrite
them to LF, and RFC 5545 requires CRLF. Without it a Windows checkout publishes
a malformed feed.

**Chrome's print-to-PDF emits no form fields.** That is why `build_fillable.py`
measures positions in the browser and stamps AcroForm fields on afterwards. When
merging, clone from the overlay and merge the page underneath, or `/AcroForm`
is left out of the catalog and readers refuse to fill the form.

**Listing images need the window sized to the sheet** (816x1056 CSS px) with
resolution coming from the device scale factor. A bigger window just renders the
page small in the corner of a white canvas.

**Kit pages can overflow their sheet silently.** Invisible in HTML, truncated in
the PDF. Measure `.sheet` scroll height against the page box after content
edits. `TWO_PAGE_MONTHS` exists because May measured over.

**CSS shorthand `margin` overwrites the sides.** Cost two rounds of "it looks
off-center". And `min-width` does nothing on an inline element, which an anchor
is by default.

**Shell edits have eaten markdown lines twice now**: a line of `audit.md`
around 1.37.0, and six version headings in `CHANGELOG.md`, found 2026-11-07
and restored from the annotated tags, which is the recovery route. After any
bulk shell pass over a markdown file, grep the headings before committing.

## Market data, from Etsy Marketplace Insights

Searches per 30 days against competing listings. This is what set the price and
the positioning.

| Term | Searches | Listings | Ratio | Converts |
|---|---|---|---|---|
| **realtor closing gift** | **9,400** | 31.3k | **1:3.3** | Very low |
| **new homeowner gift** | **899** | 89k | 1:99 | **High** |
| housewarming gift | 63,100 | 1.4M | 1:22 | Low |
| new home gift | 31,700 | 671k | 1:21 | Typical |
| closing gift for clients | 215 | 12.9k | 1:60 | Very low |
| home maintenance | 159 | 70.6k | 1:444 | High |
| home maintenance checklist printable | 47 | 8.6k | 1:183 | Very low |
| first time home buyer gift | 35 | 24.9k | 1:711 | High |

**What it means.** The obvious maintenance terms are dead. The giant gift terms
are unwinnable for a new shop. **Volume is the binding constraint, not price**,
which is why $12.99 rather than $7.99: you cannot make up the difference on
units when the search term gets 47 a month. Etsy is the checkout; discovery has
to come from Pinterest, the free feeds, and the site.

Only ~1 task of 36 mentions salt. The real drivers are heat and humidity (~14
tasks), hurricane season (~5), termites (2), freeze (2). So the content is
**Gulf South regional, not coastal-only and not national**. Regional editions
for other climates are a later product line, not a rebrand.

## The full-site audit, 2026-08-22, and what came out of it

`audit.md` at the repo root is the whole thing: three passes over all 16 pages,
grouped Critical / High / Medium / Nitpick, every finding with a file, a line, a
measurement and a fix. Read it before planning site work. It is a snapshot
rather than a living document, so check anything in it against the code before
acting on it.

**Screenshots were impossible in that session** and the design pass was measured
from the live DOM instead: computed colours, contrast ratios, element geometry
and scroll positions at 390x844 and 1440x900. That turned out to be the more
useful method and is worth repeating. The numbers in the audit are real
measurements and can be re-run.

**Shipped in 1.33.1, the eight mechanical fixes.** All verified against a local
server rather than only read:

1. **`scroll-behavior: smooth` is gone from `site.css`.** On the root it also
   animated the browser's own jump to a `#fragment` on load, and that animation
   never completed on these pages: `/shop/#edition`, `/shop/#binder`, `/#who`
   and `/calendars/#calendars` all finished at `scrollY` 0 with the hash still
   in the address bar. Every "View details" button, every footer shop link and
   every published Pinterest pin was landing at the top of a nine-screen page.
   The redirect at the top of `index.html` exists to prevent exactly that
   outcome and had been quietly defeated by a CSS property. The controlled
   comparison is in the audit: the only two pages where fragments worked were
   the only two that do not load `site.css`.
2. **`scroll-padding-top: 4.5rem`** in `site.css` and in both generators. The
   bar is sticky and 3.5rem tall, so fragments that did work put their target
   underneath it: 31px on a guides task, which is the tier tag, and 56px on the
   calculator, which is the whole section heading.
3. **The `FAQPage` node is gone from `index.html`.** Six questions and answers,
   not one of which appeared anywhere on the rendered page, which is against
   Google's rules and is the `aggregateRating` mistake wearing a different hat.
   **Chad's call, 2026-08-22: delete now, write a real one later.** See below.
4. **The three `Product` nodes point at their own covers**, not at the live oak
   hero, which every shopping surface had been showing instead of the product.
5. **`floir.com` is now `floir.gov`.** Florida's insurance regulator moved and
   the old address 301s. On a page whose credibility rests on "we send you to
   the institution in charge", that is the one link a sceptic would check.
   `www.aldoi.gov` and `www.msplans.com` normalised in the same pass.
6. **The unclosed `<div>` on `/calendars/`** is closed, and its inline style is
   now `.tier-list` in `site.css`. The `</div>` written for `.wrap` had been
   closing the tier group instead, leaving `.wrap` to the parser.
7. **`aria-current` on the seven resource pages.** The "Resources" trigger said
   `page` while pointing at the shelf, so a screen reader announced the shelf as
   the current page from inside a state page. It is `true` now, and each page
   marks its own entry in the dropdown with `page`.
8. **Twelve internal links stopped routing through the Pinterest shim.** They
   pointed at `/#calendars`, which costs a homepage load, a `location.replace`
   and a second load, breaks with scripting off, and inflates the homepage
   pageview count in the analytics `privacy.html` promises are only counting
   visits. The shim stays for the pins, which cannot be edited in bulk.

The `.ics` feeds, `month-tasks.js` and `calc-widget.js` all regenerated
byte-identical, so **no `SEQUENCE` bump** and no subscriber sees anything.

**Also shipped, in 1.33.2: the contrast tokens.** Sixty-four combinations
measured, all sixteen pages at 1440px and 390px in both colour schemes: 78
failing pairs before, 0 after. The gold is three tokens now, because one value
could not be read on the deep green, read on paper, and serve as a button ground
at the same time. **`--sand` is the decorative gold only**: rules, icon strokes,
borders, anything with no text on it. **`--sand-lift` `#c99230`** is for the deep
ground, in both directions, since contrast is symmetric. **`--sand-ink`
`#856012`** is for paper. `--accent` and `--should` both moved to `#2a6b70`.

**The rule to keep**: pick the gold by the ground the element actually sits on,
not by the section it is nested in. A `.tier` card paints itself paper even when
it sits inside a `.band`, and that is exactly where the Monthly Rounds heading
was wrong. When in doubt, measure. The sweep that found all of this walks the
DOM compositing every background layer, and re-running it is the cheapest way to
check any future palette change.

Three links were still rendering as the browser's default `#0000ee` because
`site.css` had no bare `a` rule; there is one now. Do not remove it.


**Also shipped, in 1.34.0: the shared chrome and the phone menu.** The bar and
the footer now come from `site_chrome.py`, written into the pages by
`build_chrome.py`, and the two generated pages import the same functions. Every
page carries the same nineteen to twenty link footer, where the seven resource
pages used to carry four and `/guides/` and `/calculator/` carried three. Below
832px there is a `<details>` menu holding all fifteen destinations, where there
used to be nothing at all.

**Two things learned doing it, worth keeping.** First, the footer uses
`.foot-wrap` rather than `.wrap`, because `.wrap` is 42rem on a resource page
and 71rem elsewhere, and a four column grid inside 42rem is not a four column
grid. Second, Chrome hides a closed `<details>`'s contents with
`content-visibility`, which implies `contain: paint`, which makes the details
itself the containing block for an absolutely positioned child. The panel
therefore escaped the hiding and rendered with its links still focusable.
`.nav-mobile:not([open]) .nm-panel { display: none }` says it explicitly. Do
not remove it on the grounds that the browser should already be doing it.

**Also shipped, in 1.35.0: the calculator points at the grants.** A note
between the results and the correction card, which is the moment of maximum
intent: straight after the answer, before the reader starts adjusting inputs.
It names the figure, says plainly that we run none of these programs and decide
nobody's eligibility, and links `/resources/` and the wind mitigation discounts
page. That was the audit's highest value missing link and it is closed.

**Also shipped, in 1.36.0: the last five ranked items.** `/storm/` went from
274 words to 1,215 and now carries what its title promised; the home page has a
real FAQ at `#questions` with the `FAQPage` node describing the same seven
questions; `/guides/` has a sticky month strip and seven contextual links out of
its tasks; the grant cards carry a date written from the resource pages' own
table; and there is an `/about/` page.

**One thing is waiting on Chad.** `CONTACT_EMAIL` in `site_chrome.py` is empty.
While it is, every "get in touch" route on the site says Etsy, which works but
routes a correction about a state agency through a retail storefront. Put a
mailbox somebody reads between those quotes, run `build_chrome.py`, and the
About page and the resource footers all start offering it. Nothing else is
needed.

**The rule that keeps being relearned**, now four times: a link written for the
paper ground and then placed on the deep one comes out unreadable. It is a
general rule in `site.css` now, with a reversal for the cards that paint
themselves paper inside a band. When adding a section, check which ground its
text is actually on, and re-run the contrast sweep rather than reasoning about
it.

**Also shipped, in 1.37.0 and 1.38.0: the rest of it.** The medium and nitpick
tier cleared, and four new pages on the shelf.

**`docs/resources.css` exists now**, and new resource pages are generated by
`build_resource_pages.py` from prose in `resource_content.py`. The first seven
are still hand-written and that is fine; do not paste an eighth. A full build
is four commands:

```bash
python build_resource_pages.py   # the generated shelf pages
python build_chrome.py           # the bar and footer, into every page
python build_calendars.py        # feeds, month data, the guides page
python build_calculator.py       # the calculator and its widget
```

**Adding a shelf page touches five places** and they are listed at the top of
`build_resource_pages.py`: `PAGES` there, `RESOURCES` in `site_chrome.py`, a row
on `docs/resources/index.html`, a `RESOURCE_CHECKED` entry in `build_chrome.py`,
and a sitemap entry. Miss one and the page exists but nothing links to it.

**The standard the new pages hold, and the reason to keep holding it:** where a
number varies by carrier, by policy or by state, say that it varies and send the
reader to the document that decides. The deductible page prints no percentage
and the roof age page prints no age threshold, on purpose. A figure that is
right for a tenth of readers is worse than no figure, because the page is
stamped with a checked date and the stamp is the product.

**Still open, and they are content commissions rather than fixes.** Six of the
ten gaps in `audit.md` H11 are unwritten: insurer non-renewal, elevation
certificates and Risk Rating 2.0, homestead exemption, termite bonds, shutters
versus impact windows, and a dedicated claims page. Each needs a session with
the primary sources open, which is the only way this shelf is allowed to grow.

**One thing is waiting on Chad.** `CONTACT_EMAIL` in `site_chrome.py` is empty.
While it is, every "get in touch" route on the site says Etsy. Put a mailbox
somebody reads between those quotes and run the build.


## What to do next, as of 2026-12-24

The quarterly resource re-check ran on this date and shipped as **v1.44.0**:
all twelve pages read against their sources, three rewritten because the
programs changed underneath them. My Safe Florida Home relaunched on a new
Applicant Portal with its FAQ moved to a Support Center knowledge base
(applications open per their December 22 article; the page also gained a
paragraph on Florida's new home hardening sales tax refund, DOR-run, up to
$500, stackable with the grant). Alabama published its 2027 schedule with
per-round grant counts (Mobile January 5 and Baldwin January 7 at 110 each,
April at 100, July at 50). Louisiana redesigned its program site around a
portal: some new construction is now typically eligible, where our page said
the opposite, and the round-status and announcement-signup language is gone.
Every checked date is 24 December 2026, so the shelf goes stale around
**24 March 2027**. Feeds verified byte-identical; `SEQUENCE` stays 2.

Two operational notes from the pass: **floodsmart.gov joined `MANUAL_HOSTS`**
(FEMA's CDN now refuses the script; the pages load fine in a browser), and
**aldoi.gov was unreachable all day** over both schemes, script and browser
alike, so the Alabama DOI pointer links went unverified and the watcher
reports the honest DEAD. First session in January: load aldoi.gov once; if it
is back, nothing else to do, and if it is still down, that is a finding.

The freeze page shipped the same day as **v1.45.0**:
`/resources/freeze-prep/`, generated, checked against the Red Cross, TDI,
Ready.gov and LIHEAP pages, with a new "When a freeze is coming" group on the
shelf index. redcross.org joined `MANUAL_HOSTS` (403 to the script). That
closes the freeze item this list opened with.

The planner and workbook pipeline ran the same day and shipped as
**v1.46.0**: the cost gate passed (all 49 rows checked against HomeGuide
2026, Cost vs Value 2025 and InterNACHI, seven corrected, sources now named
per row in the product), prices decided at the top of both spec ranges
($34.99 planner, $27.99 workbook), both Etsy listing docs written
(`product/etsy-listing-planner.md`, `product/etsy-listing-workbook.md`) and
both listing image builders alongside them. What remains of the pipeline
needs Chad's hands, which is the top of the list below.

An SEO pass followed as **v1.47.0**, driven by the October Search Console
export rather than guessing: the Mississippi page now names the towns in
its six counties (the Waveland and Pascagoula searches were the biggest
unserved cluster), "requirements" joined the Alabama and Louisiana qualify
sections, the shop title carries product words instead of "The Shop", and
the home page's Mississippi card, still saying "three coastal counties"
after the December re-check made that wrong, was fixed. The next real SEO
lever is the re-export, item 2 below; after that, the town queries argue
for shelf pages only a primary-sources session should write.

Ranked:

1. **Launch the planner and workbook, January window.** Everything a session
   can do alone is done; the remaining steps are Chad's, in order: (a) import
   each .xlsx into Google Sheets once and run `qa_planner.py --checklist`
   (five checks) and `qa_workbook.py --checklist` (six checks); (b) take the
   twenty raw screenshots the listing docs table, into
   `product/listing-planner/raw/` and `product/listing-workbook/raw/`, then
   run the two listing builders; (c) paste the listing docs into Etsy,
   running the tags through Marketplace Insights first; (d) after the
   planner is live, set `BUNDLE_URL` in `build_calculator.py` to the listing
   URL, rebuild, and the free calculator's buy slot flips on. A session can
   do (d) and the bundle listings' docs the moment Chad reports the URLs.
2. **Search Console re-exports, two missed.** The November 10 and December 10
   monthly re-exports never happened; the only export is October 10. Needs
   Chad (the property is his account). First comparisons when it happens:
   whether the WPI-8 page ranks, whether the 1.43.1 title rewrites moved the
   five state pages off pages 5 to 9, and whether the freeze page starts
   catching the winter queries that had no page.
3. **Binder placement out of season.** Season closed November 30; whether the
   binder keeps its slot above the agent edition in months nobody is shopping
   for it is a December question that is still Chad's call.

## What to do next, as of 2026-11-07, superseded by the list above

The whole thing was reviewed end to end on this date, repo and live site both,
and it is in good shape: no console errors, the feed buttons handing out
correct absolute addresses, every resource page checked within 37 days, the
contrast tokens and the phone menu holding. What the review found was fixed
the same day and shipped as **v1.43.2**: the home page's "Who made this"
section sharing "05" with the FAQ, "to hand" in the calculator's hint and the
planner's Setup note, the borrowed-time widget presenting its
replaced-on-schedule arithmetic as fact (it now says the assumption in a line
under its results; that line is load-bearing, keep it), and six changelog
headings between 1.40.0 and 1.43.0 that had lost their version numbers to a
shell accident, restored from the annotated tags.

Ranked, and the first two carry dates:

1. **Freeze content, due now.** The Search Console section below set
   mid-November, and it is mid-November. There are no winter queries because
   there is no winter content. A freeze-prep resource page at the pointer
   standard, around the two freeze tasks the calendar already carries, is the
   next page.
2. **The monthly Search Console re-export, due around 2026-11-10.** First
   comparisons: whether the WPI-8 page ranks, and whether the 1.43.1 title
   rewrites moved the five state pages off pages 5 to 9.
3. **The planner and workbook: cost verification, then prices, then
   listings.** Unchanged since August and still the largest work a session can
   do without Chad. The kit-plus-planner bundle is the January pairing, so
   December is when this pipeline should be finished. The "on hand" fix in
   `build_planner.py` ships with whatever rebuild the listing work causes and
   needs no trip of its own.
4. **Binder placement out of season.** The season closes November 30, and the
   question already recorded under Outstanding, whether the binder keeps its
   slot above the agent edition in months nobody is shopping for it, becomes
   current in December.

Two design observations from the review, recorded rather than acted on
because the layout rule below still holds: on a phone the hero's primary
button is dark on a dark photo and the two gold links under it draw the eye
first, and the phone menu is a flat list of about twenty entries that grows
by one with every resource page, which will want grouping at around fifteen
grants. Both wait for analytics or Chad.

## What to do next, as of 2026-08-21 evening, superseded by the list above

Kept for the reasoning, which still holds. Ranked. The site is in good shape after 1.19.1 through 1.23.2 and **site work
has hit diminishing returns**: everything there improves conversion for people
who already arrive, and almost nobody does. Analytics went live this morning,
so the first real traffic numbers exist within a week.

**Peak of hurricane season is September 10.**

1. **Run the Insights tag check. The quota returns around 2026-08-22.** The
   marketing plan's own first priority is Etsy SEO, all thirteen tags on the
   binder are reasoned rather than measured, and the spend order is written
   below so no search is wasted. Ten minutes, and the window closes with the
   season.
2. **Price and list the reserve planner and the storm workbook.** Two finished
   products earning nothing, with no price set and, as of this date, **no
   listing copy written at all**: the kit, binder and agent edition each have an
   `etsy-listing-*.md` and these two have nothing. Writing both is the largest
   piece of work a session can do here without Chad.

   **An Etsy listing is itself a traffic source**, which is the counter to
   "traffic is the constraint, so do not build more." That reasoning is right
   about the site and wrong about Etsy: the site converts arrivals, a listing
   creates them. Two more listings are two more surfaces in Etsy's own search.
3. **Pinterest pins for the binder.** The plan calls Pinterest the best free
   channel for printables and pins stay discoverable for months. `build_pins.py`
   exists. New pins must link to `/shop/#binder` rather than the old home page
   anchors: see the redirect note above.
4. **The kit's cross-sell line**, parked twice now. Five minutes, no cost.

**Do not spend another session on the site's layout** without a reason from
the analytics or a direct instruction from Chad. The 1.25.0 redesign was the
second kind: Chad commissioned an external design review and told a session to
implement all of it, which supersedes the older phone-screen numbers in these
notes. With that done, the rule is back in force, and the next layout change
should come from the analytics that went live 2026-08-21.

## What the site is for, widened by Chad on 2026-08-22

**The site is where Gulf Coast homeowners find the hard parts of owning a home
here, and the grant programs are the easiest thing on it to find.** Chad's
words: Etsy is just an easy commerce option, and the site should make finding
grants and the rest of it easier. This supersedes the framing below it, which
said the same thing about maintenance only. Shipped in 1.33.0.

**Grants only. No loans. Chad's call, 2026-08-22, and it is a scope line rather
than a preference.** A grant program publishes an eligibility rule that can be
checked against a primary source and dated, which is exactly what the pointer
rule was built for. Lending is a different kind of claim and edges toward
advice, which this site does not give. A future session that proposes FHA
203(k), Title I, USDA 504 or down payment assistance pages is re-running a
decision already made. What changes it is Chad, not reasoning.

**Reaffirmed by Chad on 2026-08-22**, in stronger words: nothing dealing with
loans, anywhere on the site. Checked the same day and the site was already
clean, so nothing had to be removed. Two things are worth knowing before a
future session tries to enforce this with grep. The word `mortgage` appears
twice on the flood insurance page, at lines 206 and 225, and both are FEMA's
own rule text rather than lending content: the 30-day wait is waived when a
policy is bought in connection with a mortgage, and a high-risk zone plus a
federally backed mortgage is what makes coverage mandatory. Delete those and
the page states the federal rule wrongly. Separately, `binder_pages.py` line 96
carries a **"Loan number"** field on a storm binder record page. That is a
blank for the owner's own servicer number, which is what an adjuster asks for
after a hurricane, and it sits in a printed product rather than on the site.
Left alone pending Chad, because removing it makes the binder worse.

**Do not bury the calendar.** Chad's other instruction in the same breath, and
it has a number attached so a future layout change can be checked against it.
On a phone at 1.33.0 the free calendar button sits at screen 0.8 of 12.7, the
calendar door is first of four at 2.1, This Month is at 4.8, the grants shelf
is at 6.0 and the shop is at 7.9. The calendar is the only thing on the site
with recurring engagement, so it is what brings anyone back; grants are what
make a stranger arrive. Both go above anything paid.

**What 1.33.0 actually changed**, so nobody redoes it: the tagline and every
title, description and og tag widened from the calendar to ownership; a fourth
door for grants; the grants shelf restored to the home page as section 03,
having gone missing in the 1.29.0 halving; Resources promoted to second in the
nav on all eighteen pages and both builders; `/resources/` split into "Roof
grant programs, by state" and "Insurance rules and discounts"; the footer
column renamed with Privacy moved to About. **The `h1` was left alone** because
it came from a mockup Chad approved and still says the right thing, and **no
feed changed**, verified byte-identical, so `SEQUENCE` stays at 2.

**The five-state grant shelf is the finished part, not the whole plan.** The
reframe is copy and layout; what makes the site the destination is more pages,
and that is one session per page at the verification standard below. The two
candidates already named are still the right next ones: a wind-deductible
mini-tool and a find-your-flood-zone walkthrough. Beyond those, let Search
Console query data pick, not guessing.

**The thing that will break this, and it is not built yet: staleness.** Seven
dated pages fit in one head. Twenty-five pages of grant programs, with rounds
opening and closing and funding changing, is a maintenance job with no
mechanism behind it. There is no registry of page to checked date to source
and nothing that flags a page going stale. That is worth half a session
before the shelf gets much bigger, because a wrong grant rule on this site
costs a reader money and the whole argument for the site is being the one
that is correct.

## The direction, set by Chad on 2026-08-21

**Make the site the place people go for Gulf Coast home maintenance**, not only
a shop with three printables behind it. This is the same conclusion the
marketing plan reaches from the other end and the same one the 1.23.2 decision
reached about product pages: **content that earns traffic beats pages that
reorganize the traffic you already have.** Nobody is arriving, so the work worth
doing is the work that makes strangers arrive.

It does not displace the Insights tag check above. That is deadline-driven and
takes ten minutes. It does reframe everything after it.

### Refined by Chad later the same day: the site points, it does not claim

**The site never presents itself as the authority.** Chad's words: no claims,
no implying the site is the authority, just link to the resources and make them
easier to go through. The agreed shape, which Chad approved as a hybrid:

- **Facts that belong to institutions**, grant terms, deductible rules, flood
  zones, program status, are always attributed and linked, never restated in
  the site's own voice. A page says "their page says", names the source, and
  sends the reader there for the rules.
- **The spine of each page is something this shop legitimately owns**: a
  question-shaped walkthrough, or a small interactive tool in the calculator's
  mold. Curation is the supporting layer, not the product, because pure link
  lists do not rank and nobody pins them.
- **Every resource page carries a visible "checked on" date**, and editing a
  fact means re-checking it against the source and moving the date. This
  replaces the heavier verify-every-claim rule for pages that make no claims:
  what gets verified is that each destination actually says what the framing
  implies.
- The relevant product is the quiet next step at the end, one paragraph, with
  an explicit not-affiliated, not-endorsed disclaimer on the page.

**The first page under this rule shipped in 1.24.0:**
`docs/resources/strengthen-mississippi-homes/`, hand-written, measured by
analytics, in the sitemap. Its route for people has moved twice: a footer
link alone was a route for crawlers (Chad caught that within the hour, fixed
in 1.24.1 with a hero line), and 1.25.0 replaced the hero line with two
permanent homes, the Resources item in the nav bar on every page and the
"From the resource shelf" card section on the home page. A second resource
page joins that section as a card; a third means a resources index page. The
next two candidates in the same mold: a wind-deductible mini-tool (type your
dwelling limit and percentage, see the dollar figure; arithmetic, not advice)
and a find-your-flood-zone walkthrough around FEMA's map tool.

### The rule that comes first

**Nothing regulatory goes live until it has been checked against the primary
source, and the page carries the date it was checked.** Chad's own framing, and
it is the right one: being the site that is correct is worth more than the
traffic. Competing sites still promise a 30 percent federal credit that no
longer exists.

This matters more here than on most sites. A reader who believes they qualify
for a grant, and does not, has spent money on the strength of this page. Treat
eligibility rules, dollar figures and dates as claims to verify rather than
copy to paste, and put a "checked on" line on any page describing a program,
because a program with an expansion date will go stale.

### The lead opportunity: verified 2026-08-21 and the page is live

**Strengthen Mississippi Homes**, administered by the Mississippi Insurance
Department:
<https://www.mid.ms.gov/mississippi-insurance-department/preparedness/mitigation/smh/>

Checked against MID's own page on 2026-08-21, and Chad's research held up
almost entirely: up to $10,000 for FORTIFIED Roof upgrades, paid directly to
the contractor, currently limited to Wind Pool (MWUA) policyholders in
Hancock, Harrison and Jackson counties who have held coverage three
consecutive policy years, owner-occupied single-family primary residences
only, evaluator's fee not covered. MWUA is at <https://www.msplans.com>,
confirmed as the wind pool's site, and it carries its own June 2026 notice
about the program.

**The one specific that did not verify: "statewide expansion expected early
2027."** That date appears only in contractor blogs, not in any primary
source, so the live page does not print it. What is verifiable: Senate Bill
2409 passed unanimously in spring 2026 (Magnolia Tribune, 2026-04-02), the
statute is written statewide with awards by lottery, and MID says the program
"will open periodically throughout the year." Also floating around: a stale
2025 claim that funding was suspended; MID's current page supersedes it.

The page is live at `/resources/strengthen-mississippi-homes/`. When a new
phase opens, updating it and moving the checked date is cheap and is exactly
the second life the page was built for.

### Do not build a page on the federal energy credits

The 25C Energy Efficient Home Improvement Credit and 25D were terminated by the
One Big Beautiful Bill Act for property placed in service after 2025-12-31.
**Also unverified and worth checking**, but if it holds, a page promising 30
percent back is exactly the mistake this site should be the one not making.
There is an honest page in saying the credits ended and what replaced them, if
anything.

### The reference list Chad assembled

Storm and flood:

- Ready.gov hurricanes, <https://www.ready.gov/hurricanes>
- FEMA Flood Map Service Center, flood zone by address, <https://msc.fema.gov/portal/home>
- FloodSmart / NFIP, <https://www.floodsmart.gov>
- National Hurricane Center, <https://www.nhc.noaa.gov>
- NWS New Orleans and Baton Rouge, which covers the Mississippi coast, <https://www.weather.gov/lix>
- MEMA, <https://www.msema.org>, hurricanes page <https://www.msema.org/prepare/types-disasters/hurricanes>
- disasterassistance.gov, <https://www.disasterassistance.gov>

Home safety and systems:

- CPSC recalls, a natural annual "check your appliances" task, <https://www.cpsc.gov/Recalls> and <https://www.saferproducts.gov>
- EPA mold, <https://www.epa.gov/mold>
- EPA radon, <https://www.epa.gov/radon>
- EPA lead and the RRP rule, <https://www.epa.gov/lead>
- DOE Energy Saver, <https://www.energy.gov/energysaver/energy-saver>
- ENERGY STAR maintenance checklist, <https://www.energystar.gov/saveathome/heating-cooling/maintenance-checklist>
- HUD Healthy Homes, <https://www.hud.gov/hudprograms/healthy-homes>
- Mississippi State Department of Health, private well testing, <https://msdh.ms.gov>

**A page that is only this list is worth very little.** Link lists do not rank
and nobody links to them. The list is raw material for pages that answer a
question, not a page of its own.

### Federal works are public domain, with four caveats

United States federal government works are not under copyright, 17 U.S.C. 105,
so Ready.gov and FEMA checklist material can be **adapted into the binder and
the calendar** rather than merely linked. That is a real content supply and it
is the largest thing on this page.

1. **Agency logos and seals are protected separately** from the text. Do not use
   them.
2. **FORTIFIED is an IBHS trademark**, not a government one, so it does not get
   the same treatment.
3. **State and county material is not automatically public domain.** MEMA and
   county items have to be checked individually.
4. **Public domain does not permit implying endorsement.** Adapting Ready.gov
   text is fine; laying a page out so a buyer infers FEMA endorses a product for
   sale is a different problem from copyright, and it applies to the paid PDFs
   more than to the site.

### Open question Chad has not answered

He asked that the products be "compliant with all regulations". That could mean
building code accuracy, insurance claim guidance being defensible, FTC rules
about how the products are described, or accessibility. They need different
work, and the products already carry a disclaimer that they are not a substitute
for an inspector, contractor or policy terms. **Ask which one he means before
starting compliance work.**

### The recommended first move: done, 2026-08-21, in 1.24.0

The Strengthen Mississippi Homes page is built and live, in the pointer form
described above: researched, dated, honest about who does not qualify, binder
as the quiet next step, not-affiliated disclaimer at the bottom. If it ranks,
that is the template and it repeats. If it does not, a day is lost rather than
a strategy. The 25C and 25D status remains unverified because no page is being
built on it; verify before ever writing one.

## Search Console, first read 2026-10-10

The export lives in `Search Console/`, gitignored on purpose: query data is
private and this repo is public. **First read, 22 August to 10 October:**
1,363 impressions, **zero clicks**, typical position 50 to 90. About a third
of impressions are operator-laden queries (`+"grant" -"fema" -"sba"...`) from
a rank tracker or scraper; discount them, they produce most of the flattering
top-10 positions. Real searches: about 900.

- Only resource pages appear. The calendar, guides and shop barely register.
- **WPI-8 lookup/search/cost** was the biggest cluster with no page. Built in
  1.43.0 as `/resources/wpi-8-certificate/`.
- Louisiana and Alabama FORTIFIED, My Safe Florida Home, and the flood
  waiting period all have exactly-matching pages that still rank on page 5
  to 9. That is mostly a young domain with no inbound links. Next cheap step:
  check titles and ledes against the words searched ("waiting period", "is it
  too late", "lottery", "schedule").
- Smaller clusters: FORTIFIED roof **cost** stays unserved by rule, since
  the site prints no costs. The Mississippi coast town searches (Waveland,
  Pascagoula) got serving text in v1.47.0, the towns named inside the
  Mississippi page's county paragraph; if the next export shows that
  cluster growing anyway, that is the data arguing for a dedicated shelf
  page, written the only way shelf pages are, with the primary sources
  open.
- No winter queries yet, because there is no winter content. Freeze content
  should be live by mid-November. (It shipped 2026-12-24 in v1.45.0.)

Re-export monthly. Compare positions for the WPI-8 page first.

**The October export has been fully acted on.** v1.47.0 (2026-12-24) was
the on-page response: the town names, "requirements" wording on the Alabama
and Louisiana pages, the shop title rewritten to carry product words, and
the home page's stale Mississippi card fixed in passing. A fresh pass over
this same export will find nothing new; the next SEO work starts with the
next export, which is ranked item 2 above and needs Chad's account.

## The resource watcher, built 2026-08-23

**`python check_resources.py` is what stops the shelf rotting.** The staleness
gap named under "What the site is for" is closed. It does three jobs and only
the third is new:

1. **Staleness.** Every `RESOURCE_CHECKED` entry in `build_chrome.py`, flagged
   past `STALE_DAYS`, which is 90.
2. **Reachability.** Every outbound source link on every generated resource
   page, the way `check_links.py` does the guide videos.
3. **Drift.** A fingerprint of each source page's visible text, kept in
   `resource_sources.json` and compared on the next run. When it moves the
   script reports which dollar figures, dates and program-status words moved
   with it.

```bash
python check_resources.py               # the full pass
python check_resources.py --stale-only  # dates only, no network
python check_resources.py --update      # accept current state as the baseline
```

**A MOVED line is a prompt to go and read that page, never a finding.** The
script cannot tell you a grant changed, only that the page did. Read the
source, fix the page if it is wrong, move the date in `RESOURCE_CHECKED`,
rebuild, then `--update`. The site promises a person checked, not a script.

**`resource_sources.json` is committed on purpose.** It is the record of what
each agency said when we last looked, so a git diff on it is the history of who
changed what. Gitignoring it would lose that on every clone.

**Three design decisions worth not undoing:**

- **Drift is measured on visible text, not on HTML.** Agencies rewrite markup,
  rotate nonces and stamp build dates on every response. Hashing the source
  reports a change every run and gets ignored inside a week.
- **A change is confirmed by a second fetch before it is reported.**
  `citizensfla.com` served two different bodies inside one run, which is a load
  balancer rather than news about the wind pool. One re-fetch removes that
  whole class of false alarm.
- **`ldi.la.gov` is in `MANUAL_HOSTS` and is not a bug.** It returns 403 to any
  non-browser client and a browser User-Agent does not change that. Spoofing
  harder to get around a state agency's bot protection is not something this
  project does, so Louisiana is reported under "By hand" and gets opened in a
  browser at re-check time. Do not "fix" this by faking a client.
  **`floodsmart.gov` joined it on 2026-12-24** for the same reason: FEMA's CDN
  began refusing the script (URLError on every fetch) while the pages load
  fine in a real browser.

## Other grant programs, researched 2026-08-23

Grants only, per the scope line above. Each was read on its own site on this
date, and **none of these has a page yet**: this is the candidate list, not
published content.

**The strongest candidate by some distance: USDA Section 504 grants.**
Verified on rd.usda.gov. The loan half is out of scope; the **grant** half is
not, and it is aimed at exactly the person this site is for.

- Grants go to **very-low-income homeowners aged 62 or older**, to remove
  health and safety hazards
- **$10,000 lifetime maximum**, and **$15,000 in a presidentially declared
  disaster area**
- Must own and occupy, be unable to get affordable credit elsewhere, and be
  under the county very-low income limit
- The home must be in a **USDA-eligible rural area**, which covers far more of
  the Gulf South than the word "rural" suggests
- **Repayable if the property is sold inside three years**, which is the trap
  worth leading with
- Applications are accepted year round through a local RD office

**The disaster-area bump is the Gulf Coast angle.** A named-storm declaration
raises the ceiling to $15,000, and declarations here are routine. That is a
genuine question-shaped page nobody local is answering well.

**Weatherization Assistance Program, DOE.** Verified on energy.gov: active,
free to the household, about 32,000 homes a year nationally. Eligibility and
dollars are set per state, so a page is a pointer to the five state
administrators rather than a figure. Lower drama than the roof grants, and it
is not seasonal, which is worth something.

**25C is dead, and this is now verified rather than assumed.** IRS.gov states
the Energy Efficient Home Improvement Credit is claimable "for improvements
made through December 31, 2025" and for property placed in service before that
date. So the honest page proposed earlier is a real page: competing sites still
promise 30 percent back. This resolves the open item that said the status was
unverified. **It is a tax credit rather than a grant**, so if it ships it ships
as a correction, not as money on the table.

**Not yet checked, and do not write from this list:** HUD lead hazard control
grants, FEMA ICC coverage under an NFIP policy, and state and parish
weatherization top-ups. Named so the next session has somewhere to start.

## Permission prompts, and why the allowlist is small

`.claude/settings.json` holds twelve entries, all read-only: the browser tools
that read a page and GETs to this site and this repo's API. That is genuinely
all that is safely allowlistable, and it is worth writing down why so nobody
adds more.

The prompts come overwhelmingly from three places that **must not** be
blanket-allowed: `python` heredocs and `javascript_tool`, which are arbitrary
code execution, and `git add`/`commit`/`push`/`tag`, which mutate and one of
which publishes to a public repo. `grep`, `sed`, `head`, `tail`, `ls`, `wc` and
the read-only `git` subcommands never prompt at all, so entries for them do
nothing.

`.claude/settings.local.json` is gitignored, personal, and had grown to 140
entries, most of them exact one-off command strings carrying version numbers or
temp paths that can never match again. It is worth pruning and it is Chad's.

**The real lever is a permission mode, not an allowlist.** Checked against the
Claude Code docs on 2026-08-22, because the older note here guessed at some of
this and got part of it wrong.

**`acceptEdits` is the wrong tool for this project**, which the old note did
not notice. It auto-approves file edits, and almost nothing here goes through
the edit tool: the work is Python heredocs, the build scripts and git, all of
which are Bash. It would clear very few of Chad's prompts.

**What the modes actually are**, from the docs rather than from memory:

| Mode | Runs without asking |
|---|---|
| `default`, shown as Manual | Reads only |
| `acceptEdits` | Reads, file edits, common filesystem commands |
| `plan` | Reads, plus classifier-approved commands |
| `auto` | Everything, with background safety checks |
| `dontAsk` | Only pre-approved tools, denies the rest without asking |
| `bypassPermissions` | Everything, no checks |

**Three rules about how modes and permission rules interact, and they are the
whole answer to "let it run while I step away":**

1. **An `ask` rule is never auto-approved in any mode, `bypassPermissions`
   included.** So a single `ask` entry for `Bash(git push:*)` survives every
   mode and is enforced by the harness rather than by a session remembering a
   convention.
2. **Deny rules block in every mode**, `bypassPermissions` included.
3. **Allow rules have no effect in `bypassPermissions`**, so the twelve-entry
   allowlist above stops meaning anything if that mode is ever set.

**The recommended shape, and the reason:** stay in `auto`, which is what
sessions here already start in and which keeps a classifier reviewing actions
in the background, and add the `ask` rule on `git push`. That gets the long
unattended run with one deliberate checkpoint on the only act that cannot be
undone, publishing to a public repo. The docs say plainly that
`bypassPermissions` "offers no protection against prompt injection or
unintended actions" and is for isolated containers and VMs, and they point at
`auto` for the same goal with fewer prompts.

```json
{
  "permissions": {
    "ask": ["Bash(git push:*)"]
  }
}
```

**This belongs in `.claude/settings.local.json`, never in
`.claude/settings.json`.** The latter is committed to a public repo, and a
permission mode is personal configuration rather than project configuration.

**A session must not set this for itself.** An attempt to do it on 2026-08-22
was correctly blocked by the auto-mode classifier: an agent widening its own
permissions is exactly what that check exists for. Hand Chad the snippet and
let him paste it. `bypassPermissions` in particular cannot be entered
mid-session at all; it has to be set at launch, with
`claude --permission-mode bypassPermissions` or in settings.

**Until a rule enforces it, asking before `git push` is a convention this file
carries and nothing more.** Build, verify, commit, tag, then stop and ask.
That is how v1.33.0 was done.

## Outstanding

**The free calendar's real problem is that nobody can tell it is working.**
Found on 2026-08-21, when Chad concluded his own feed had broken. It had not.
Two separate causes, one fixed and one open.

**Fixed in 1.19.1.** The site claimed that adding the feed from a browser makes
it "appear on every device on that account". It does not. Google keeps a
per-device sync list for the mobile app, and a newly subscribed calendar starts
switched off, so it shows on desktop and never reaches the phone. Worse, if the
calendar is missing from the app's own Settings list, nothing inside the app can
fix it: the only control is `calendar.google.com/calendar/syncselect`, which the
app does not link to. Both facts are now in the Google panel on the site.

**Fixed the same day, in 1.20.0.** Every event used to sit on the 1st, so
thirteen days a year carried anything at all and a subscriber opening a week
view on any of the other three hundred and fifty-two saw an empty calendar with
no way to tell that from a broken feed. Dates are spread now: Must Do on the
1st, Should Do on the 10th, Going Above on the 20th, November 30 left alone.
`SEQUENCE` went to 2 and the "How to:" label was relabelled in the same bump,
which is what it had been waiting for. **Do not move task dates again without
another `SEQUENCE` bump.**


**The binder is launched and on the site.** Chad published the listing on
2026-08-15 and it went onto `docs/index.html` the same day, in 1.11.0, as
section 05 with its own `BINDER_URL` and a `Product` entry in the structured
data. Both PDFs render and verify: 33 pages, every page measured against its
sheet, 1,876 uniquely named AcroForm fields with `/AcroForm` in the catalog and
every widget on its page. Peak of season is September 10, so what is left is
worth doing in the next three weeks rather than eventually:

1. ~~Mail the MailerLite list.~~ **Dead for now: the list has no subscribers**,
   confirmed by Chad on 2026-08-15. Do not rank this again until it does. It is
   worth reading as a result rather than a detail: the signup has been live
   since 1.6.0 and Pinterest since 2026-08-15, and between them they have
   produced nobody. **The shop's constraint is traffic, not conversion or
   price.** Nothing on the site is broken; there is simply almost nobody
   arriving. Any future session weighing what to build should weigh it against
   that, because another product sells to the same empty room.
2. Add a cross-sell line to the kit's description, the way the kit already
   points at the realtor edition. **Chad is leaving this for later, as of
   2026-08-15.**
3. **Run the tag list through Etsy Marketplace Insights. Blocked until roughly
   2026-08-22:** Chad is out of Insights searches until then. Do not send a
   session at this before that date. Every keyword on the binder listing is
   reasoned rather than measured, because the market data table below covers
   gift and maintenance terms and not storm terms. Tags are editable on a live
   listing, so this stays worth doing when the searches come back, and there is
   still room before September 10.

   **Spend the searches in this order**, since the quota is the scarce thing
   rather than the time:

   1. The four near-synonyms: `hurricane prep`, `hurricane checklist`,
      `hurricane season`, `storm prep`. Four of thirteen slots on terms that
      overlap heavily is the biggest thing the data could correct, and freeing
      even one slot is a real gain.
   2. The evergreen four: `home inventory`, `insurance claim`, `important
      documents`, `disaster planning`. These are what earn between seasons, so
      a dud here costs all year rather than for six weeks.
   3. `printable binder` and `gulf coast`, the two most likely to be dead
      generic weight.

   **Do not spend one on `new homeowner gift`.** It is already in the table
   below at 899 searches against 89k listings and flagged high converting.

   **One trap when the searches return.** If Insights reports trailing 30 days,
   storm terms measured in late August sit near seasonal peak and will look
   far stronger than their annual average, while the evergreen terms are being
   measured at their normal level. Do not let that flatter the storm terms into
   displacing the evergreen ones. The 5 storm, 4 evergreen, 2 descriptive, 1
   gift split is a deliberate hedge: replace within a category.
4. **The site placement is worth revisiting out of season.** The binder sits
   above the agent edition because it sells to the same homeowner as the kit
   and because it has a deadline. In February it is the one product on the page
   nobody is shopping for, and the order that is right in August is not
   obviously right in January.

**The reserve planner is built and unlisted.** Chad asked for it on 2026-08-16
against a written spec, and it landed the same day: `build_planner.py`,
`planner_data.py` and `qa_planner.py`, one .xlsx of nine tabs, 49 systems, 100
register rows and a 30 year forecast. All eleven QA cases pass against a real
formula engine, plus a file-structure pass for the parts a formula engine
cannot see, re-confirmed green on 2026-08-21. Nothing about it is on the site
or on Etsy, but as of 2026-12-24 (v1.46.0) the pipeline is done to the edge
of what needs Chad:

1. **The cost gate is passed.** All 49 rows were checked on 2026-12-24
   against published figures: HomeGuide's 2026 cost guides for every row,
   Remodeling's Cost vs Value 2025 where it applies (the 2026 edition does
   not exist yet, verified), and InterNACHI's life expectancy charts,
   national and Florida, for the lifespans. Forty-two rows held as shipped.
   Seven moved: gutters, exterior doors, chimney liner (stainless reline is
   the standard job, so $4,000 fell to $2,500), electrical panel, interior
   paint, the tankless range, and fiber cement's lifespan to 35. Every
   consensus row's note now names its source, the Reference Data header
   states the check, and the REGIONS factors stay `estimate` by rule. Both
   QA suites re-ran green and the shipped .xlsx was rebuilt, which also
   finally ships the 1.43.2 "on hand" Setup fix. The next re-check is worth
   folding into the quarterly shelf pass, March 2027.
2. **The price is decided: $34.99**, top of the spec's range, reasoning in
   the listing doc's Price section, with the kit-plus-planner January bundle
   at $44.99. Final call stays Chad's at publish.
3. **The listing is written**: `product/etsy-listing-planner.md`, complete
   to the binder listing's standard, with `build_planner_listing.py`
   alongside the other listing builders. The photos have no page renders to
   reuse, so the builder frames real screenshots dropped into
   `product/listing-planner/raw/` (names tabled in the doc; `--wanted`
   prints them with checkmarks).
4. **What is left needs Chad**: the one-time Google Sheets import plus
   `qa_planner.py --checklist` (five checks; number four, chart survival,
   matters most, because the forecast chart dipping negative is the hero
   screenshot), the ten raw captures, Marketplace Insights on the tags, and
   Etsy itself. Then `BUNDLE_URL` in `build_calculator.py` flips the free
   calculator's buy slot, which is a session task the moment the listing
   URL exists.

**One thing to weigh, still true after the pipeline.** The shop's constraint
is traffic, not products, and this is a fourth thing to sell to the same
empty room. The free web calculator exists for exactly that, and its
`BUNDLE_URL` flip is what connects the traffic machine to this product.

**The storm season workbook is built and unlisted.** Chad asked for it on
2026-08-16 against a written spec and it landed the same day: `build_workbook.py`,
`workbook_data.py` and `qa_workbook.py`, one .xlsx of ten tabs. All fifteen QA
cases pass against a real formula engine, including the print setup and the
protection, which a formula engine cannot see and openpyxl reads back out of the
shipped file. Nothing about it is on the site or on Etsy.

**It is the companion to the binder, not a fifth standalone.** The positioning
line is the whole product and belongs in both listings: *the binder is what you
carry, the workbook is what you calculate.* Do not rebuild the countdown, the
shutdown sequence, coming home, the go bag, what to photograph or the calm-week
list in it. Those are narrative and sequential, they are better on paper, and
duplicating them makes the bundle look like one product sold twice.

As of 2026-12-24 (v1.46.0) its pipeline matches the planner's: done to the
edge of what needs Chad.

1. **The price is decided: $27.99**, top of the spec's range, deliberately
   above the binder because an engine outranks pages, with the
   binder-plus-workbook bundle at $39.99. Reasoning in the listing doc's
   Price section; final call stays Chad's at publish.
2. **The listing is written**: `product/etsy-listing-workbook.md`, carrying
   the carry/calculate line in both directions, with
   `build_workbook_listing.py` framing real screenshots from
   `product/listing-workbook/raw/` (names tabled in the doc; `--wanted`
   prints them with checkmarks).
3. **What is left needs Chad**: the one-time Google Sheets import plus
   `qa_workbook.py --checklist`. Six checks, and the one that matters is
   number 3, that B19 to B24 on `Coverage & Deductibles` are empty, yellow,
   and refuse a typed zero, because the entire safety argument rests on a
   blank limit never reading as a limit you are inside of. Then the ten raw
   captures. **The money screenshot is `Coverage & Deductibles`** with a
   $400,000 dwelling limit and a 2 percent wind deductible resolving to
   $8,000, the gap in red below it: that one image is the hero inset and
   image 3, and QA case 2 asserts the number.

**Two things in the spec were changed on purpose, and both were right.** Em
dashes came out of the dropdown values, because those strings are also `SUMIF`
criteria and a punctuation fix later would silently break a subtotal. And the
spec's count of un-entered sub-limits,
`COUNTIF(range,"Limit not entered")+COUNTIF(range,"LIMIT NOT ENTERED*")`,
double-counts every gray row: `COUNTIF` is case-insensitive, so the wildcard
matches the exact string as well. It counts entered limits and subtracts.

**The thing most likely to be broken by a future edit** is the blank-limit
handling. `='Coverage & Deductibles'!$B$19` on an empty cell returns 0, not
blank, and every policy figure that crosses a tab boundary is wrapped in
`IF(source="","",source)` to keep the emptiness. Take one of those wrappers off
and the workbook starts telling buyers they are within a sub-limit they have
never looked up, with no error anywhere. QA cases 6a and 6b exist for exactly
that and will catch it.

**What Breaks Next became the planner's Quick Check tab.** For a few hours on
2026-08-16 it was a standalone `.html` download, all 49 systems in one
self-contained file. Chad killed that the same day and he was right: a raw
`.html` attachment cannot be relied on to open on a phone, Etsy buyers are
heavily mobile, and a tool that will not open is worth nothing.

**No static file format fixes that**, which is worth writing down so nobody
re-opens it. PDFs and images cannot compute. PDF JavaScript only runs in
Acrobat. A zipped `.html` is worse on a phone rather than better. The only
thing that reliably calculates on a phone is a spreadsheet, and there already
was one.

So it is tab three of the workbook now: two cells on Setup, the twelve systems
almost every house has, and a headline count across the top. It answers before
the buyer spends thirty minutes on the register, which is a better product than
the download was. `product/gulf-coast-what-breaks-next.html` is deleted and was
never committed.

**The free calculator is on the site.** `docs/calculator/index.html`, four
systems, built by `build_calculator.py` from the same numbers. Placed the same
day: a line in the hero under the two buttons, both footers, the guides page
tailpiece, and `sitemap.xml`.

**It is a line rather than a third hero button on purpose.** Three buttons turn
a clear choice into a menu, and this is the offer most likely to be taken by
somebody not yet sure they want a calendar. Nothing else on the site answers a
question before asking for something, which is what makes it the only page here
worth linking or pinning, and the shop's constraint is traffic.

What is left on the pair:

1. **`BUNDLE_URL` in `build_calculator.py`** when the planner is listed. That
   turns the free page's buy slot from the signup anchor into a buy button.
2. **A pin for it, after the two week read on the first eight.** A calculator
   pins far better than a printable does. Resist adding it sooner: a burst from
   a young account reads as spam and destroys the signal being waited on.
3. ~~Nothing has been deployed.~~ **Live as of 2026-08-16.** Pushed with
   v1.18.0 and verified: the deployment reached `success` rather than sitting
   queued, `/calculator/` returns 200, the footer serves v1.18.0, and the
   homepage links the page. **This is the first thing the shop has ever put up
   that answers a question before asking for anything**, so it is also the first
   real test of whether the constraint is traffic. Nothing measures it yet, which
   is item 5 under "Waiting on Chad" and is now overdue rather than early.

**Deferred, and do not re-propose it.** Outbound links from the calculator to
county appraisal records, so a visitor who does not know their build year can go
and find it, plus serial number date decoders. Both are real improvements to the
one blocker the page has. Chad's call, 2026-08-16: after there are sales, not
before. He is right that it does not touch the constraint, which is that almost
nobody is arriving. Note the boundary if it ever comes back: "How to date what
you own" is a kit page and sits on the paid side of "What the site may publish",
so linking somebody else's decoder is adjacent enough to be Chad's decision.

Worth keeping straight either way: **linking out is free, pulling live data in
is not.** The calculator's policy is `connect-src 'self'` and the page tells the
visitor that nothing they type leaves their machine. Fetching from a third-party
origin would widen that policy and make the promise false. The zero-tracker
posture is an asset the privacy page claims out loud; do not spend it on
convenience.

**The video is built.** `python build_video.py --binder` makes a fourteen
second cut from the binder's own pages, into `product/listing-binder/`. It
opens on the wind deductible, which is the one fact most homeowners have never
looked up, and closes on the claim log, which is the only thing in the shop no
free hurricane checklist carries.

**Do not commit the binder before reading item 2 under "Waiting on Chad".**
`binder_pages.py` is the entire content of the highest-value product in the shop
and the repo is public. The build outputs are already covered by
`product/*.pdf` and `product/*.html` in `.gitignore`, so nothing leaks by
accident, but the source does not have that protection and neither does
`task_steps.py` today. This is the same open decision as before, with more
riding on it.

**Both listings are done.** Files, title, description, tags, materials,
category, price, photos and video are live and current for each, and they match
[product/etsy-listing.md](product/etsy-listing.md) and
[product/etsy-listing-realtor.md](product/etsy-listing-realtor.md). The kit's
personal-use license still withholds bulk client printing, which is what makes
the agent edition worth buying, and it now points at that listing rather than
promising a future one.

**The agent edition takes work per order, but only sometimes.** Text branding is
self-serve: the buyer types into AcroForm fields and saves. A logo cannot work
that way, so a logo means running `build_agent_edition.py --logo` for that order
and sending the four files back through Etsy Messages. Four minutes. The listing
has **no custom option fields on purpose**, so nothing at checkout promises the
buyer anything that depends on you being awake. Read the "Why no custom options"
section before adding any.

**The site was reviewed end to end in 1.9.0** for security and branding. Most
of what came out of it is fixed and shipped. What is left needs Chad's hands or
Chad's decision, and is listed under "Waiting on Chad" below. Nothing on the
site is known to be broken.

**Pinterest is launched.** Live as of 2026-08-15: the account, the boards, all
eight pins, and the domain claim, whose `p:domain_verify` tag is in the head of
`docs/index.html`. The two binder pins went up the same day with product tags
connecting them to the Etsy listing. `build_pins.py` makes the pins and
[product/pinterest.md](product/pinterest.md) holds the boards, the covers, the
copy for every pin, and the setup steps. Re-run the script and re-upload if a
pin's source page changes.

The profile cover, the About text and the Website field were all done by Chad
the same day. One thing is left, and it is not urgent:

**`08-home-inventory` is on the Hurricane Prep Checklist board, and it was
built to be the thing that is not seasonal.** Home inventory and insurance
claims are searched in every month, and that pin is what keeps the binder
earning from November to May, the same way half the listing's Etsy tags are
deliberately not about hurricanes. A board name is a ranking signal, so on a
hurricane board Pinterest reads that pin as hurricane content and it goes quiet
with the season.

The fix is a minute of work and does not involve moving anything: make the
**Home Inventory and Insurance** board, description in
[product/pinterest.md](product/pinterest.md), and save the existing pin to it
as well. A pin can sit on several boards, and the second one gives it the
year-round context without costing it the storm-season one.

**Board names on the account do not all match the table in
`product/pinterest.md`.** "Hurricane Prep Checklist" is the live name of what
that table calls "Hurricane Season Prep". The table is the spec, not a record
of what exists, so check the account before assuming a name.

**No pin has been measured yet.** Nothing was built against Pinterest data
because there is none. Give the first pins two weeks, then let saves and clicks
pick the next batch rather than a guess. Resist adding pins in the meantime: a
burst from a young account reads as spam and it also destroys the signal being
waited on.

## From the design critique, 2026-08-15

An external critique was run against the site. What it got right shipped in
1.14.0. It was working from a page three versions old, so several findings were
already fixed, and the list below is what was **deliberately not done**. Do not
re-open these without reading the reason.

**1. Page previews of the kit. Chad's decision, and it is a real tradeoff.**
The critique's strongest point: a printable with no images of itself asks for
blind trust at the moment of payment. The problem is that
[README.md](README.md) "What the site may publish" puts the Watch List, How To
Find Out and Your First Month explicitly on the paid side, settled by Chad in
1.10.0, and `build_listing_images.py` renders exactly those pages. Publishing
them on the site would undo that decision by the back door.

Three ways forward, in the order I would try them:

- `01-cover.png` gives nothing away and can go up today.
- Cropped or angled shots that show density and typography without being
  readable, which is standard for printable listings.
- Full page renders, which is genuinely reversing the 1.10.0 decision. It may
  be the right call, since these images are already public on the Etsy listing,
  but it is a reversal and should be made as one rather than drifted into.

**2. Renaming the "Going Above" tier.** The critique is right that it breaks the
verb pattern the other two share. It is not a copy tweak: the tier name is in
`TIERS` in `build_calendars.py` and therefore in the `X-WR-CALNAME` of a feed
people have already subscribed to. Renaming it changes what every existing
subscriber sees in their sidebar, forces a `SEQUENCE` bump, and has to be done
across the kit, the agent edition and the binder at the same time or the
products disagree. Worth doing one day, as its own release, never folded into
something else.

**3. Removing the footer version.** It is one of the four version markers, and
the comment above it says why it is visible: so a tester can say which version
they were looking at. The critique called it developer-facing, which it is, on
purpose.

**4. Moving the agent section below the free calendars.** Would put two paper
sections next to each other again and undo the alternation fixed in 1.11.1. The
current order also already answers the underlying worry, since the binder sits
between the kit and the agent pitch.

**5. A dedicated `/agents` landing page.** Genuinely a good idea and the agent
edition is the highest margin product. It is a new page rather than a fix, and
it wants ad spend pointed at it to be worth anything, so it belongs on the
product list rather than in a critique response.

**6. Moving the signup below the About section.** Left where it is. Both spots
are defensible and there is no data to choose between them, and with zero
subscribers the binding constraint is traffic rather than placement.

## Waiting on Chad, from the 1.9.0 review

In priority order. Item 2 is the one that still matters.

**1. The domain email records. Done 2026-08-15.** Verified live against both
Cloudflare and Google public resolvers:

| Type | Name | Value |
|---|---|---|
| MX | `@` | null MX, priority `0`, meaning this domain receives no mail |
| TXT | `@` | `v=spf1 -all` |
| TXT | `_dmarc` | `v=DMARC1; p=reject; sp=reject; adkim=s; aspf=s;` |

Stricter than the version originally recommended. There is deliberately no
`rua=` reporting address, so enforcement works but no aggregate reports arrive.
If mail ever gets sent *from* the domain, loosen SPF then.

**2. The public repo still rebuilds every paid product, and each new one raises
the stakes.** `build_printables.py` holds `WATCH_LIST` and `FIRST_MONTH`,
`kit_sections.py` the seven conditional sections, `task_steps.py` all thirty-six
step-by-steps, `binder_pages.py` the whole binder, `planner_data.py` all 49
systems with their lifespans and costs, and now `workbook_data.py` the storm
workbook's lists and rule text. A clone plus `python build_printables.py` is the
$12.99 kit; `build_agent_edition.py` is the $39 one; `build_storm_binder.py` is
the $16.99 one; `build_planner.py` is the planner; `build_workbook.py` is the
storm workbook. `.gitignore` protects the built PDFs and the built .xlsx files,
which was never the thing worth protecting. `product_content.py` also sits in
history at commit `8a9f1f1` with the lifespans and the license in it.

**Decided, and it is settled: the repo stays public.** Chad's call, 2026-08-16,
made with the position fully described. Everything through v1.18.0 was pushed
the same day, including the planner, the free calculator and the storm workbook.
Git history is permanent, so this is not a decision that gets unmade by going
private later: the source of all five products is now in a public history.

**Do not re-open this.** A future session that notices the exposure and proposes
Cloudflare Pages or a private repo is re-running an argument that has already
been had and lost on purpose. What changes the answer is evidence, not
reasoning: forks, stars, a scraped listing, or somebody selling the kit back.
Until one of those exists, the position stands. The Cloudflare Pages notes under
"Hosting" in [README.md](README.md) stay useful for the response headers Pages
cannot set, which is a separate reason and still worth doing one day.

Worth naming what was accepted, so nobody has to reconstruct it: a clone plus
one command rebuilds the $12.99 kit, the $39 realtor edition, the $16.99 binder,
the reserve planner and the storm workbook. `build_workbook.py` is the sharpest
case, because a spreadsheet's value is its formulas rather than its prose and
the file carries the whole model. The counterweight is that the shop's
constraint is traffic: zero stars, zero forks, nobody arriving, and the site
does not link to the repo.

**The trigger to revisit is traffic. Chad's call, 2026-08-21.** If the site
starts getting real visitors, the move is off GitHub Pages to hosting that
supports a private repository, which means Cloudflare Pages. See "Hosting" in
[README.md](README.md), and note that Pages can also set real response headers,
which GitHub cannot, so the move is worth something on its own terms.

That is a better trigger than the one it replaces. The old wording waited for
forks, stars, a scraped listing or somebody reselling the kit, all of which are
evidence that the damage has already happened. Traffic is the leading indicator:
nobody goes looking for the repository behind a site nobody has heard of, so
exposure and audience arrive together.

**Also public, and it is a different category: `Marketing Plan.md`**, committed
2026-08-21. Product source is one thing; that file is competitive strategy. It
names competitors and their prices, the pricing rationale, the channel plan, the
seasonal timing, and the realtor association to approach. Chad was told before
choosing to leave it, and left it on the same reasoning: nobody is arriving yet.
It moves with everything else when the traffic trigger fires.

**3. Both Etsy descriptions need one line re-pasted.** "What to have to hand" is
British and was corrected to "on hand" in
[product/etsy-listing.md](product/etsy-listing.md) and
[product/etsy-listing-realtor.md](product/etsy-listing-realtor.md). The files
are right; the live listings still say the old thing until the description is
pasted in again.

**4. The kit PDFs need rebuilding and re-uploading.** Two wording fixes are
waiting in `kit_sections.py`, both corrected in the source and neither one live
on the listing yet. It had "Check the skirting and any flood vents are intact",
which wants a "that" in American usage. It also had "hot-dip galvanised" in the
on-the-water section, a Britishism found on 2026-08-15 while writing the binder
and fixed the same day. Rebuild with `build_printables.py` then
`build_fillable.py`, and replace the files on the listing. Low urgency
individually, but that is now two, so fold them into the next kit upload rather
than letting a third accumulate.

**4b. The binder PDFs need rebuilding and re-uploading, and this one is not
cosmetic. Chad has seen this and is doing it later, as of 2026-08-16, so raise
it once and do not nag.** It is the only known defect in a product people are
currently paying for, so it should lead the next handful of Etsy admin rather
than waiting for a reason of its own. Two strings in `binder_pages.py` were corrupted into control
characters by an apostrophe pass at some point before the binder shipped, and
they are in the live $16.99 PDF on the listing: the damage log page read "use
the insure[garbage] words" and the contractor vetting page "the state licensing
boar[garbage] website". Both are fixed in the source as of 1.18.0 and reworded
rather than re-apostrophed, because the file carries no apostrophes anywhere
else in 682 lines. Rebuild with `python build_storm_binder.py --fillable` and
replace both files on the listing. Found while wiring the workbook to the
binder's own text, which is the argument for importing rather than retyping.

**5. How the site gets measured. Decided 2026-08-21, and it is Google
Analytics.** Property `G-KB3D46WDYK`, on the home page, the calendar contents
page and the free calculator, shipped in 1.19.0.

**The old rule here said any analytics must be cookieless and consent-free,
because the zero-tracker profile was an asset worth protecting. That rule is
gone, and it was Chad's call to spend it.** He is right about the trade: the
asset was only ever worth something to visitors who noticed it, and the shop
could not tell whether it had any visitors at all. A future session that
proposes replacing this with Plausible, Fathom or a cookieless setup on privacy
grounds is re-running an argument that has already been had. What changes the
answer is a complaint, a legal requirement, or the data turning out to be
useless, not a preference.

Two boundaries that came with the decision and are not preferences:

- **The calculator sends the visit, never the answer.** The page tells visitors
  nothing they type leaves their machine. No build year, system name or
  computed figure may be attached to an event. The note is in the head of
  `build_calculator.py`.
- **The CSP names Google and nothing else.** A second tool means adding its
  origins deliberately. That is the feature: a tracker pasted in without a
  decision does not run.

`docs/privacy.html` describes what is collected and is part of the same
release as any change to what is collected, because the page promises it says
so before anything watches visitors.

Still worth doing, in order: confirm data is arriving, then instrument the two
events enhanced measurement does not already cover. Outbound clicks are
automatic, so the Etsy click is handled; feed subscribe and signup submit are
not. Etsy's own traffic-source report and MailerLite's signup count remain the
cross-check, and are the only source for anything that happens off the site.

**6. Small repository hygiene.** Issues and the Wiki are enabled on a public
repo that is not an open source project, so anyone can publish text under the
brand's GitHub presence. The description reads "Home maintenance Calendar" and
the homepage field is empty. All three are settings-page work, and all three
stop mattering if the repo goes private.

**7. The gifting line in the kit's FAQ is still an open decision.**
[product/etsy-listing.md](product/etsy-listing.md) answers "Can I give this to
my clients?" with "A printed copy as a closing or housewarming gift, gladly."
That is written permission for a single copy of exactly what the $39 edition
sells. It may well be the right call, since it keeps a warm pre-sale question
warm and the upsell follows immediately. It was flagged rather than changed:
published permissions are hard to take back, and this one is Chad's call. Do
not improvise a stance on gifting in a customer reply either. Answer the
question actually asked, and if someone asks outright, ask Chad.

**Unverified:**

1. **Android link interception.** A friend was going to test and never reported
   back. Android can hand a `calendar.google.com` link to the Google Calendar
   app, which cannot subscribe. It depends on a per-device setting, so it hits
   some visitors and not others. The site shows an Android-only card with the
   fallback route. If interception turns out to be rare, that card is noise on
   every Android visit and should be cut down. Apple's `webcal://` handoff is
   confirmed working on real hardware.

**Next products, in order:**

**The storm season binder is built.** It came off this list on 2026-08-15 and
now has its own entry under Outstanding above, where the remaining work is the
Etsy listing rather than the product.

**The reserve planner is built.** It came off this list on 2026-08-16 and has
its own entry under Outstanding above. It landed considerably larger than the
$9.99 sketch here, which is why the price is an open question rather than a
settled one.

**The free calculator is built.** It came off this list on 2026-08-16 and has
its own entry under Outstanding above. What is left on it is placement, not
build.

1. **A bundle.** Lifts order value with no new content, and everything it needs
   now exists. There are two of them and they are not the same offer.
   **Binder plus workbook is the one to do first**: the spec names it *The Gulf
   Coast Storm Season System*, the two products were designed against each other,
   and it has a September 10 deadline. Kit plus planner is the calm January
   pairing and can wait for the new year.

2. ~~**Curated how-to videos.**~~ **Done in 1.40.0**, now 28 of 36 tasks. Adding
   them did *not* need a `SEQUENCE` bump after all: every event already links
   to its guides anchor because `has_guide()` also counts `STEPS`, so the feeds
   stayed byte-identical. Run `check_links.py` every month or two.

3. **Point the kit at the videos.** Each task page in the kit and the realtor
   edition could carry one line, "Watch it done:
   gulfcoasthomemaintenance.com/guides/#slug", or a small QR code. Raised
   2026-10-10, when the videos went live and only the free products reached
   them. It makes the paid product more useful, and every buyer who scans
   lands on the site, which is the traffic problem. The cost: rebuild both
   PDFs and the fillable copy, new listing images, and Chad re-uploads both
   Etsy listings. The guides page anchors are task slugs, so they are stable;
   check that a printed URL survives `check_links.py`-style rot before
   committing to it. **Chad's call, not decided yet.**

4. **Regional editions.** Chad's own plan, explicitly later. The content is Gulf
   South regional rather than coastal-only, so a Texas or Florida edition is a
   retiming and a relabeling, not a rewrite. **The planner is already built for
   this**: `REGIONS` in `planner_data.py` carries a cost factor and a lifespan
   factor for seven regions, and the workbook applies them itself, so the
   planner half of a regional edition is a dropdown rather than a build.

The planner, the free calculator and the bundle came out of a product
brainstorm on 2026-08-14 and lived only
in that session's transcript until 2026-08-15, which is how the binder went
missing for a day of its own selling season. **Product ideas worth building go
in this list, not in a chat.**

# Changelog

Versions use [semantic versioning](https://semver.org): `MAJOR.MINOR.PATCH`.

What each part means **for this project specifically**:

- **MAJOR:** something existing subscribers would notice as a break. Changing a
  task's `slug`, renaming or removing a feed file, or moving the site to a new
  address. These orphan calendars people already added, so they should be rare.
- **MINOR:** new content or new capability. A new task, how-to video links,
  a new page section, a new way to subscribe.
- **PATCH:** fixes and wording. Corrections, design tweaks, copy edits.

**When to cut one.** Don't wait to be asked, and don't tag every commit. Cut a
version when a coherent piece of work lands and the site is verified working:

- a visitor-facing feature is finished (a page, a form, a new way to subscribe)
- calendar content changes, which also needs a `SEQUENCE` bump
- infrastructure moves, like the domain switch
- a batch of fixes has accumulated

Not for a half-finished feature, and not for a commit that only touches build
scripts or notes. If a change is worth someone reloading the site for, it is
worth a version.

Newest first.

---

## [1.47.0], 2026-12-24

An SEO pass driven by the October Search Console export rather than
guessing: the real queries the site shows for, matched against what each
page actually says. Feeds verified byte-identical; `SEQUENCE` stays 2.

### Changed

- **The Mississippi grant page names the towns.** "fortified roof waveland"
  and the Pascagoula spellings are the export's second-biggest unserved
  cluster (about 31 impressions), and the searcher's real question is
  whether the program reaches their town. The six-coastal-county paragraph
  now says which towns sit in which county, Waveland to Lucedale, with the
  building-code condition unchanged as the operative fact. Geography, not a
  program claim, so the checked date does not move.
- **The home page's Mississippi card was stale and is fixed.** It still said
  "Wind Pool policyholders in three coastal counties"; the December re-check
  established the program is statewide in rounds, six counties carry the
  code condition, and the wind pool limit belongs to the open round. The
  card now says that, and the Louisiana card trades "eligible parishes" for
  the verified "25 parishes".
- **"Requirements" now appears on the Alabama and Louisiana pages**, as a
  one-line lead-in to each "Who qualifies" list. Nineteen impressions of
  "fortified roof requirements alabama/louisiana" queries were landing on
  pages that never used the word. One honest use each, no stuffing.
- **The shop page title sells instead of naming itself.** "The Shop, Gulf
  Coast Home Maintenance" became "Printable Home Maintenance Kit, Storm
  Season Binder and Agent Edition, Gulf Coast", and the og:title follows.
  The old title's only search words were the brand's.
- **sitemap.xml lastmod** moved to 2026-12-24 for the three changed pages
  that were dated older (home, shop, Mississippi).

Not done, on purpose: nothing for the "fortified roof cost" cluster, because
the site prints no costs by rule; no new town or builder-certification
pages, because new shelf pages come from a session with primary sources
open; and no home layout change for the freeze page, which the nav and
footer already link sitewide.

## [1.46.0], 2026-12-24

The planner and workbook pipeline: the December gate passed and the two
listings written, which is everything the January launch needs except
Chad's hands (screenshots, the Google Sheets import, and Etsy itself).

### Added

- **product/etsy-listing-planner.md**, the reserve planner's complete Etsy
  listing at $34.99: title, description, 13 tags, photo plan, fee math, the
  kit-plus-planner January bundle at $44.99, and the post-publish step that
  flips the free calculator's `BUNDLE_URL` buy slot.
- **product/etsy-listing-workbook.md**, the storm workbook's complete Etsy
  listing at $27.99 on the carry/calculate line ("the binder is what you
  carry, the workbook is what you calculate"), with the binder-plus-workbook
  bundle at $39.99.
- **build_planner_listing.py** and **build_workbook_listing.py**, the
  listing image builders. The spreadsheets have no page renders to reuse, so
  these frame real screenshots (dropped into `product/listing-*/raw/`) onto
  brand backgrounds at Etsy's 4:3 grid size: a composed hero plus nine
  captioned frames each. `--wanted` prints the capture list.

### Changed

- **The cost verification pass, which the handoff set as the gate on
  listing.** All 49 planner rows checked against published figures:
  HomeGuide's 2026 cost guides, Remodeling's Cost vs Value 2025 report
  (the 2026 edition does not exist yet), and InterNACHI's life expectancy
  charts, national and Florida. Forty-two rows held. Seven moved in
  `planner_data.py`: gutters $1,800 to $2,000, exterior doors $2,200 to
  $2,000, chimney liner $4,000 to $2,500 (a stainless reline is the
  standard job), electrical panel $3,200 to $2,500, interior paint $3,000
  to $4,000, the tankless range trimmed to $2,500-$6,000, and fiber cement
  siding's lifespan 30 to 35. Two rows (vapor barrier, countertops)
  upgraded from `estimate` to checked consensus.
- **Every consensus row now names its source in the note**, so the
  planner's Reference Data tab shows "(HomeGuide 2026)" and the like per
  row, and the tab's header note states the December 2026 check. The
  planner rebuilt with all of it, plus the "on hand" Setup fix that was
  in source since 1.43.2 but not yet in the shipped file.
- Both QA suites green after the edits: 11 planner cases, 15 workbook
  cases, structure checks included. The calculator rebuilt byte-identical,
  so the four site teaser systems were untouched by the corrections.
- Feeds unchanged, `SEQUENCE` stays 2.

---

## [1.45.0], 2026-12-24

The freeze page: the shelf's thirteenth resource page and its first winter
one, overdue since the Search Console section set mid-November.

### Added

- **/resources/freeze-prep/**, "Protect the pipes: the Gulf Coast hard freeze
  checklist." A generated page at the pointer standard, checked against the
  American Red Cross's frozen pipes page, TDI's winter storm page, Ready.gov's
  winter weather page, and LIHEAP's landing page (now at acf.gov after the
  federal domain move), all read on December 24, 2026. The days-before list,
  the night-of list (which faucets to drip, per both sources), thawing rules
  and the valve-first order for a burst, what insurance pays per TDI (the
  sudden-and-accidental question, the flood exclusion, the
  protect-your-pipes condition), Ready.gov's warning terms and generator
  rules, and LIHEAP as the heating-help pointer. It backs up the calendar's
  two freeze tasks and says so. New "When a freeze is coming" group on the
  shelf index; nav, footer, RESOURCE_CHECKED and sitemap entries in the same
  commit.

### Fixed

- The five generated pages' JSON-LD `dateModified` had stayed 2026-10-10
  through the v1.44.0 re-check (the `ISO` constant in
  `build_resource_pages.py`). Now 2026-12-24, and a generated page can carry
  its own `datePublished`, which the freeze page is the first to use.
- Sitemap `lastmod` values moved to 2026-12-24 for the pages the v1.44.0
  re-check touched; that pass missed them.
- "licence" on the shelf index, the thirty-second Britishism.
- `check_resources.py`: redcross.org joined MANUAL_HOSTS, HTTP 403 to the
  script while the page loads fine in a browser.

Feeds verified byte-identical; no SEQUENCE bump.

## [1.44.0], 2026-12-24

Quarterly re-check of all twelve resource pages against their sources, with
three programs rewritten where the programs themselves changed. Feeds verified
byte-identical; no SEQUENCE bump.

### Changed

- **My Safe Florida Home, rechecked and repointed.** The program relaunched in
  December 2026 on a new Applicant Portal, retired its old FAQ page, and moved
  the fine print to a Support Center knowledge base; their funding article
  (updated December 22, 2026) says applications are open. The page now points
  at the Support Center, corrects the low-income grant mechanics per their
  articles (paid directly, no match, nothing owed up front, unlike the
  matching grant's reimbursement against a paid-in-full invoice), adds the
  24-month inspection window and their work-before-approval-will-be-denied
  warning, and adds a paragraph on the new Florida home hardening sales tax
  refund (July 2026 to June 2028, up to $500, run by the Department of
  Revenue, stackable with the grant).
- **Strengthen Alabama Homes, 2027 schedule.** The October 2026 rounds are
  past; their schedule now lists 2027 rounds with grant counts (Mobile
  January 5 and Baldwin January 7 at 110 grants each, April 6 and 8 at 100,
  July 6 and 8 at 50, always 9 a.m., first come first served). The
  Jefferson/Tuscaloosa/Escambia sentence came off, since their homepage no
  longer carries it. The 7-day deadline list now matches their current steps
  (the evaluator-selection deadline is no longer stated), and their
  fail-the-evaluation and award-visible-after-three-bids rules were added.
- **Louisiana Fortify Homes, rewritten against LDI's redesigned pages.** LDI
  rebuilt the program site around an application portal and no longer posts
  round status or an announcement signup; the lede and between-rounds advice
  now say so. Eligibility updated to their current lists: some new
  construction is now typically eligible (previously excluded), and
  duplexes, apartments, and rentals or second homes joined the
  typically-not list. The partial-roof and dry-stack rules came off (no
  longer published), insurance wording follows theirs ("active homeowners
  insurance"), and the five-year certificate claims now carry their
  "generally" qualifiers. The 25-parish list verified unchanged.
- **Flood 30-day rule verified.** FloodSmart's quote and all four exceptions
  match the page as written; dates moved only.
- All twelve checked dates moved to December 24, 2026, on the pages, the
  shelf index rows, and the home page grant cards. The remaining eight
  pages' sources verified with no claim drift (wind pool pages' October
  storm example holds as a dated past-tense account).

### Fixed

- `check_resources.py`: floodsmart.gov added to MANUAL_HOSTS; FEMA's CDN now
  refuses the script while the pages load fine in a browser, same precedent
  as ldi.la.gov.

### Known

- aldoi.gov was unreachable all day on December 24 (connection refused over
  both http and https, script and browser alike), so the Alabama DOI pointer
  links could not be verified this pass; the watcher reports it as DEAD
  honestly. The links stay, since the domain is still the department's.

## [1.43.2], 2026-11-07

### Fixed

- **The home page's "Who made this" section is numbered 06 again.** It had
  shared "05" with the FAQ above it since the FAQ landed.
- "To hand" is now "on hand" in the calculator's build-year hint and in the
  planner's Setup note, the same Britishism corrected twice before in other
  copy. The planner fix reaches buyers on its next rebuild.
- Six changelog headings between 1.40.0 and 1.43.0 had lost their version
  numbers and read only ", 2026-10-10". Restored from the annotated tags.

### Added

- **The home page's borrowed-time panel states its assumption.** It computes
  ages as if every system were replaced right on schedule, then presented
  those ages as fact: a reader with the original water heater in a 2005 house
  saw "About 3 years old" and "On schedule" on a tank well past its range.
  One line now sits under the results: assumes each one has been replaced on
  its usual schedule, and if yours is original it is as old as the house. The
  full calculator, one click away, takes the real years.

Feeds verified byte-identical, so no `SEQUENCE` change and subscribers see
nothing.

## [1.43.1], 2026-10-10

### Changed

- **Titles, descriptions and headings now lead with what people search**,
  per the first Search Console read. Seven pages: flood ("waiting period",
  "is it too late"), Louisiana ("FORTIFIED roof program", "lottery"),
  Alabama ("Strengthen Alabama Homes", "schedule"), Florida ("My Safe
  Florida Home program"), Mississippi ("Strengthen Mississippi Homes"),
  Texas ("windstorm insurance and inspections") and hurricane deductibles.
  No facts changed.
- The flood page answers "is it too late?" in its second paragraph: not to
  buy, only for that policy to cover a storm already on the map.

### Fixed

- Florida's meta description still said "checked against the program's
  terms"; it now says the FAQ, which is what 1.42.0 checked it against.

## [1.43.0], 2026-10-10

### Added

- **A WPI-8 certificate page**, `/resources/wpi-8-certificate/`, the first
  page chosen from Search Console data: about 150 impressions across 40
  wordings of "wpi-8 lookup / search / cost", with nothing on the site built
  for it. Which search to use by date of work (TDI's, or TWIA's for January
  2017 to May 2020), the counties per TDI's fact sheet, cost (free TDI
  inspector or a private one at unregulated rates), completed construction
  certification, and what a buyer should ask. In the nav, the shelf index,
  the sitemap, and linked from the Texas page.

### Fixed

- The Mississippi row on the shelf index still said "Checked August 21";
  it now says October 1, matching the page.
- `check_resources.py` now accepts PDFs. TDI answers 406 to an HTML-only
  request for its fact sheet, which read as a dead link.

## [1.42.1], 2026-10-10

### Fixed

- **The storm page, re-checked.** Every outbound link resolves, and the
  FloodSmart claim pages say what the page says they do. Three corrections:
  - Evacuation zones: Florida's own Know Your Zone page loosely calls them
    flood zones, so the line now says what the difference is (drawn around
    surge, not the FEMA zone on your insurance) instead of flatly denying it.
  - The insurance departments are now pointed at the hurricane deductibles
    page, which lists each one's consumer help, instead of the wind
    mitigation page, which links Florida's regulator rather than its
    consumer office.
  - American spellings: curb, license.

## [1.42.0], 2026-10-10

### Changed

- **Re-checked ten resource pages against their sources**, all dated
  10 October 2026. Mississippi was already re-checked on 1 October.
  Louisiana, Texas, FloodSmart, the deductibles, roof age and contractor
  pages held. What moved:
  - **Florida.** Re-sourced to the program's FAQ, since the 2025-26 terms
    document is no longer linked. "Two-thirds" is now the FAQ's "$2 for every
    $1"; "permit before 2008" is now "built before January 1, 2008"; the 80
    percent income line and the 24-month report validity are gone, because
    the FAQ does not say them; the priority order is cut to the one group the
    FAQ names first.
  - **Alabama.** The round is now the schedule page's: Mobile October 6,
    Baldwin October 8, then quarterly through July 2027. The bid step is
    "choose three contractors within 7 days", per their site.
  - **Wind mitigation discounts.** The five-year FORTIFIED certificate is now
    credited to Louisiana's page, because Mississippi's no longer says it.
    MWUA's endorsement now says what it does: pays toward a FORTIFIED roof
    after a covered claim replaces the roof.

### Added

- **Wind pools: "Do not wait for the storm".** AIUA and TWIA both suspended
  new business for Named Storm Isaias this week, the wind-pool version of the
  flood 30-day rule.

### Fixed

- American spellings on the generated pages: license, neighbors, check,
  organization, recognize, inward.

## [1.41.0], 2026-10-10

### Added

- **The home page's month cards link to the guides page.** Each task in the
  hero card and in "This month on the Gulf Coast" now goes straight to its own
  entry, where the why and any how-to video live. `month-tasks.js` carries the
  slug beside each title to make that possible. Feeds unchanged.

## [1.40.1], 2026-10-10

### Added

- **Two more videos**, 28 of 36 now: a hose bibb repair from SharkBite for
  the April spigot task, and the City of Cocoa's hurricane yard prep for the
  May secure-the-exterior task. Indoor humidity stays without one: the best
  candidates came from a humidifier maker, the wrong voice for a page telling
  Gulf readers to dehumidify.

## [1.40.0], 2026-10-10

### Added

- **How-to videos on the guides page.** 26 of the 36 tasks now list a video
  under them, picked from This Old House, Ace Hardware, Today's Homeowner,
  Family Handyman and others, and checked as watchable through oEmbed with
  `check_links.py`. The ten left without one are paperwork, insurance or
  hire-a-pro tasks where a video would not help.

### Not changed

- **The feeds.** Every event already linked to its guides anchor, because
  `has_guide()` counts steps as well as videos, so no `DESCRIPTION` changed and
  `SEQUENCE` stays at 2. The `.ics` files are byte-identical to 1.39.1.

## [1.39.1], 2026-10-01

**The department's own FAQ, dated September 2026, settles what 1.39.0 had to
hedge on.** Chad found it and the homeowner checklist on their site. Between
them they answer every question the rebuilt page had buried, and they correct
the correction 1.39.0 made an hour earlier.

**The counties are back, and they mean something different.** 1.39.0 removed
the three-county rule because the department's page no longer showed one. The
FAQ shows why: eligibility is to "residents of Mississippi", statewide, with no
county limit at all. What the six coastal counties carry (Hancock, Harrison,
Jackson, Pearl River, Stone and George) is an extra condition, that the
jurisdiction has adopted and enforces a building code meeting the FORTIFIED
roof standard. So the old page restricted the program to three counties it was
never restricted to, and 1.39.0 replaced that with wind pool geography that is
really about the current round. The page now separates the two questions,
because the department answers them in two different places and that is where
the confusion starts.

**The residence rules are confirmed exactly as written.** Owner-occupied,
single-family, primary residence; townhomes, rentals, condominiums and mobile
homes excluded. That claim has been carrying August's date without a re-read
and it turns out to have been right.

### Added

- **Five things that cost people the grant**, all from the FAQ: you cannot do
  the work yourself or use your own roofer, you cannot start before the award
  letter, applying is online only with no paper or phone route, the evaluator's
  fee is yours even if you walk away, and anything over $10,000 is your bill.
  The opt-out window is 30 days from the award letter, in writing, before you
  sign with a contractor.
- One grant per household, ever. A FORTIFIED designation lasts five years.
- Good repair is defined: well maintained, with any damage recent and
  storm-related. A roof wrecked by a tornado does not disqualify you; neglect
  does.
- Wind coverage has to be in force at completion, not only at application.

### Changed

- "Interest form" becomes "application", and the phase language becomes round
  language, which is what the department now says.
- "Where the program is headed" cites the department's FAQ rather than press
  reporting, which is a better source for the same claim.

## [1.39.0], 2026-10-01

**Two wrong links and an eligibility rule the department no longer publishes.**
All three found by re-reading the Mississippi sources by hand, which is what
`check_resources.py` exists to prompt and cannot do itself.

**The wind pools page was sending people to Maine.** It cited `mwua.org` as the
Mississippi Windstorm Underwriting Association. That domain belongs to the
**Maine Water Utilities Association**, an unrelated organisation. The wind pool
is at `msplans.com/mwua`. The initials collided and nobody followed the link.
The page now names the right site and says plainly that mwua.org is not it, so
the mistake does not get made again from the other direction.

**The three-county rule is gone from the department's page.** This page said
Hancock, Harrison and Jackson, "the lower three". The department's rebuilt page
names no counties at all; the test it publishes is whether the wind pool
carries your wind policy, and has for three consecutive years. Those overlap
but they are not the same rule, and stating a county list the department has
withdrawn risks turning away somebody who now qualifies. The page gives the
wind pool test instead, and points at MWUA for its own territory.

**Senate Bill 2409 is law, and it changed more than the name.** It set $10,000
per home in statute, widened the covered damage from hurricanes alone to
hurricane, tornado, hail and other catastrophic windstorm events, removed the
repealer that had given the program an expiry date, and left the department to
set eligibility by regulation. That last point is why the rules on this page
are a phase and not a law, and it is worth a reader knowing.

**Still not verified, and deliberately not claimed:** the residence rules.
Whether townhomes, rentals, condominiums and mobile homes are still excluded,
and what "good repair" means, sit in sections of the department's page that
were not read this time.

**No feed changed**, and `SEQUENCE` stays at 2.

### Changed

- `strengthen-mississippi-homes`: the wind pool test replaces the county list;
  a paragraph on SB 2409; the costs above the award and the evaluator's fee
  named as the homeowner's, which the department states and this page did not.
- The checked date moves to 1 October 2026, in the page and in
  `RESOURCE_CHECKED`, because a person read the sources this time.

### Fixed

- `gulf-wind-pools`: Mississippi points at `msplans.com/mwua`, not `mwua.org`.
- `resource_sources.json` follows both corrected addresses.

## [1.38.4], 2026-10-01

**The Mississippi page was citing a dead link.** The Insurance Department
rebuilt the Strengthen Mississippi Homes page and moved it from
`/mississippi-insurance-department/preparedness/mitigation/smh` to
`/smh/`. Anyone following the citation to check the claim for themselves got a
404, which on the page whose whole promise is "here is where this came from"
is the worst link on the site to have broken.

Caught by `check_resources.py`, run for the first time since 2026-08-23 while
preparing outreach to university extension services. The watcher earned its
keep: nothing else would have noticed, because the program is fine and only its
address moved.

**The page's facts still hold.** Wind-pool policyholders only, three
consecutive policy years, selection by lottery, SB 2409 — all still what the
department says. Only the link was wrong.

**The checked date deliberately did NOT move.** The department's new page keeps
its detail behind collapsible sections that did not open to scripted reading,
so the county list, the award ceiling and the residence rules were not
re-verified against the source. The date on that page promises a person read
it, and that has not happened yet. **Re-read it by hand and then move the
date.**

**No feed changed**, and `SEQUENCE` stays at 2.

### Fixed

- The two citation links on `docs/resources/strengthen-mississippi-homes/`
  point at `https://www.mid.ms.gov/smh/`, which answers 200.
- `resource_sources.json` tracks the new address, so the watcher follows the
  page rather than reporting the same 404 every run.

## [1.38.3], 2026-10-01

**The signup has been dead since 1.9.0 and the page said otherwise.** Six and
a half weeks, 2026-08-15 to today. Anyone who entered an address was told
"Nearly there, check your email" and was never subscribed, and no email was
ever coming.

**What happened.** The form was added 2026-08-13. The security review two days
later added a CSP that names MailerLite in `form-action` but not in
`frame-src`. The form posts into a hidden iframe, and `frame-src 'self'`
forbade that iframe from loading MailerLite, so the POST never left the
browser.

**Why nobody noticed.** A refused frame navigation still fires `load`. The
handler treated `load` as proof the request completed, so the success swap ran
on every failure. The one signal that said otherwise was a console violation
nobody was reading.

**How many signups were lost cannot be recovered**, because the requests never
reached MailerLite to be logged. Anyone who signed up between those dates will
have to do it again.

**Checked the same day:** the list holds exactly one subscriber, dated
2026-08-13 23:29, which is inside the two-day window between the form shipping
and the CSP landing. So the outage is visible in the data as a clean absence,
and with 0 search clicks over the same period the real loss is likely none. The
one subscriber being already confirmed is also why testing the form by hand
produced no email: MailerLite does not re-send a confirmation to an address it
has already confirmed. Test with a plus-alias instead.

Found while setting up GA4 key events, after the signup was tested by hand and
no confirmation email arrived.

**No feed changed**, and `SEQUENCE` stays at 2.

### Fixed

- `frame-src` names `https://assets.mailerlite.com` on the three pages that
  carry the form: the home page, `/guides/` and `/calculator/`. The other
  sixteen keep `'none'` or `'self'`, because a page without a form has no
  business framing anything.
- The submit handler no longer reads `load` as success. It listens for the
  browser's own `securitypolicyviolation`, and on a refusal it keeps the form
  up, says plainly that nothing was sent and that the address is not on the
  list, and points at the Etsy message box. Scoped to `frame-src` violations
  naming MailerLite, so an unrelated violation cannot fail a good signup.
- The note above the CSP in `docs/index.html` now says MailerLite is named
  twice on purpose and that both lines move together, which is the thing that
  would have prevented this.

## [1.38.2], 2026-10-01

**Stop sending Googlebot at a locked door.** The footer link added in 1.38.1
was followable, and the subdomain it points at answers 401 to everything,
including its own `robots.txt`. A crawler was being invited from all twenty
pages to bounce off a password every time.

It was never an indexing risk, because a crawler refused at the door never gets
far enough to read the `noindex` header behind it. It was just pointless, and
`rel="nofollow"` says so.

Found while checking what Search Console would have to report on. The rest of
that check came back clean: 20 of 20 pages in the sitemap, 20 unique titles,
descriptions and canonicals, `www` and `http` both redirecting, a real 404, and
the GA4 tag confirmed firing on the live site rather than merely installed.

**No feed changed**, and `SEQUENCE` stays at 2.

### Fixed

- `PRIVATE_TOOL`'s link in `site_chrome.py` carries `rel="noopener nofollow"`.
  The footer column links deliberately do not: those go to pages that answer.

## [1.38.1], 2026-09-30

**A way to reach the thermal report tool.** The tool runs on the office PC and
is served at `thermal.gulfcoasthomemaintenance.com` behind a password. It had
no link anywhere, which meant remembering the address. Now the footer carries
one.

It is deliberately not a page of this site and is not offered as one. It sits
with the version marker rather than in the footer columns, because both are
furniture for whoever runs the site rather than anything a reader is being
handed, and the label says "private, password required" so that meeting a
password box reads as intended rather than broken.

**No feed changed**, and `SEQUENCE` stays at 2.

### Added

- `PRIVATE_TOOL` in `site_chrome.py`, rendered by `footer()` between the
  disclaimer and the version. One constant, so the address lives in one place
  and every page that has a footer has the link.
- `footer .private-tool` in `docs/nav.css`, set smaller and dimmer than a
  footer column link so it does not read as one.

## [1.38.0], 2026-08-22

**Four new pages on the shelf, and the last of the audit's structural
findings.** The shelf answered "who will pay for my roof" thoroughly and
stopped there. These are the questions a Gulf Coast homeowner asks next.

**No feed changed**, and `SEQUENCE` stays at 2.

### Added

- **Your hurricane deductible, in dollars.** The highest intent gap the audit
  found. Most homeowners can tell you their deductible and most are quoting
  the wrong one: on this coast there is usually a second, set as a percentage
  of the dwelling limit rather than as an amount of money. The page does not
  print a percentage, because it varies by carrier, state and distance from
  the water. It tells you that a percentage is what you are looking for, shows
  the arithmetic, and says where on the declarations page to find it.
- **Wind pools and insurers of last resort.** TWIA, Louisiana Citizens, MWUA,
  AIUA and Florida Citizens, each with its own site. Completes the state grid
  the shelf already implied, and explains why it matters here: wind pool
  membership is sometimes the gate to a grant.
- **Checking a contractor after a storm.** The licence lookup for each Gulf
  state, and the paperwork worth refusing: anything that hands over the
  insurance claim, a large deposit before materials, an offer to cover the
  deductible, pressure to sign today. Texas is flagged as the one to read
  rather than assume, because it does not license general residential
  contractors the way its neighbours do.
- **Roof age, and what your insurer is looking at.** Deliberately prints no
  age threshold, because underwriting rules are set carrier by carrier and
  filed state by state and a number that is right for one company is wrong for
  another. What is general enough to be useful is what gets looked at and what
  a homeowner can change before the renewal notice.
- **`build_resource_pages.py` and `resource_content.py`.** The shell of a
  resource page is the same shape every time, and the first seven were pasted.
  New ones are generated; the prose lives in its own file so it is editable
  without reading past a template.

  Every outbound link on the four pages was checked before shipping. Two were
  corrected in the process: Louisiana's licensing board redirects to `lslbc.gov`
  and Mississippi's contractors board only serves a valid certificate on
  `www.msboc.us`, so the apex would have thrown a security warning.

### Fixed

- **Three pages had no `<h1>`.** `/calendars/`, `/shop/` and `/resources/`
  opened at `<h2>`, which the audit filed as H3. `/resources/` is the hub for
  the site's highest value content and had no document heading at all.
- **The shelf's outline said nothing about which heading was a category.**
  Both the two group headings and the seven page rows were `<h3>`, so a screen
  reader browsing by heading got a flat list of equal siblings and could not
  tell that Texas belongs under roof grants and flood insurance does not.
  Categories are `<h2>` now, rows stay `<h3>`. Audit H4.
- **`/shop/` jumped `<h1>` straight to `<h3>`.** Its section label was a
  `<span>`; it is the `<h2>` it was already acting as, and keeps its size.

---

## [1.37.0], 2026-08-22

**The audit's medium and nitpick tier, cleared.** None of it changes what the
site says; all of it is the kind of thing that decides whether the next change
goes in cleanly.

**No feed changed**, and `SEQUENCE` stays at 2.

### Added

- **`docs/resources.css`.** The seven resource pages each carried their own
  copy of the same 71 line stylesheet. Five were byte-identical and two had
  already drifted: the Mississippi page had grown a `.next p` rule and the
  wind mitigation page an `h3` rule, which meant wind mitigation was **the only
  page on the shelf where a subheading rendered at all**. The next page to add
  one would have got browser-default Times and nobody would have found out by
  looking. Both drifted rules are folded in.
- **Social cards on the seven resource pages.** They had no `og:image` and no
  `twitter:card`, so the pages most likely to be shared into a neighbourhood
  Facebook group rendered as a bare grey link.
- **`BreadcrumbList` on all seven**, plus a visible trail replacing the bare
  back arrow. These pages are three levels deep and are where the search
  traffic lands.
- **Keyboard access to the two scrolling regions**, the year diagram and the
  kit page strips: `tabindex`, `role="group"`, an accessible name and a focus
  ring. WCAG 2.1.1.

### Changed

- **Four titles rewritten for what a homeowner types.** "What in Your House Is
  on Borrowed Time" became "How Long Do a Roof, A/C and Water Heater Last on
  the Gulf Coast?"; "What Is on the Calendar" became "Gulf Coast Home
  Maintenance Checklist, Month by Month"; "The Calendars" became "Free Gulf
  Coast Home Maintenance Calendar for Google, Apple and Outlook". Two overlong
  resource titles were cut to fit a search result.
- **Seven meta descriptions cut from 162–254 characters to 151–156**, which is
  what Google renders. They were being truncated mid-sentence, and the clause
  being cut was the one naming the source the page was checked against.
- **"Related tools" is "Read next".** The box was labelled as tools and holds
  articles.
- **The Mississippi page cites Senate Bill 2409 itself**, not only the
  reporting on it. Every other institutional fact on the shelf is sourced to
  the institution.

### Fixed

- **245 lines of dead CSS removed** from `site.css`: a whole alternate hero in
  `.hero--split`, `.res-card` superseded by `.res-row`, `.month-card`,
  `.mini-calc`, `.benefits`, `.get-grid`, `.pgrid--sm`, `.todo-cols`,
  `.followup`, `.stats`, `.pcard-more`, the `.k--` and `.level--` colour sets,
  and `.cta--alert`/`.cta--kit`, which **a comment claimed had already been
  removed in 1.32.2 and which had not**. That comment is corrected. The classes
  that only look dead because JavaScript builds them at runtime are named in a
  note so the next sweep does not take them.
- **Three copies of the mailing list handler are one.** `calendar-buttons.js`
  already bound `.signup` on any page and returned early where there was no
  feed section; `/guides/` and `/calculator/` were each carrying a pasted
  duplicate of the same honeypot contract.
- **`/guides/` announced its own page twice** to a screen reader, because both
  "Guide" and the Tools menu's "What's on the calendar" point at it. Only the
  first `aria-current="page"` is emitted now.
- **`/404.html` has a `<main>` landmark**, and the hero image carries its
  intrinsic dimensions like every other image on the site.
- **`docs/img/hero.png` deleted**: 2.8MB, referenced by nothing, and returning
  404 in production because it was never deployed.

---

## [1.36.0], 2026-08-22

**The last five things the audit was waiting on.** `/storm/` has content, the
home page has a real FAQ and a date on its grant claims, `/guides/` has a way
to reach December, and there is an About page.

**No feed changed**, and `SEQUENCE` stays at 2.

### Added

- **`/about/`.** Who writes this, the sourcing rule every grant page follows,
  how corrections work, how the site makes money, and what it is not. The
  audit's M14: the only route to a human was an Etsy storefront, including
  from the privacy page, which is a straightforward E-E-A-T weakness on
  grants, insurance and government money as well as a trust one.

  The contact address follows the same contract as `GA_ID` in `analytics.js`:
  `CONTACT_EMAIL` in `site_chrome.py` is empty, and while it is empty every
  page offers the Etsy route as before. **Put a mailbox somebody reads between
  those quotes and the whole site starts offering it instead.** That is the one
  thing on the page that could not be written without Chad.

- **A real FAQ on the home page**, at `#questions`. Seven questions written for
  what people type: which states pay for a roof, do you run these programs, are
  the calendars really free, why May rather than June, does this work outside
  the Gulf, how does this make money, and what to do when a page has gone
  stale. **The `FAQPage` node came back with it and describes the same seven**,
  which is the rule the deleted one broke.

- **A month jump strip on `/guides/`.** Sixteen phone screens with no way to
  reach December but the thumb. Sticky under the bar, scrolls sideways rather
  than wrapping. `scroll-padding-top` went to 7.5rem so a task anchor still
  clears both the bar and the strip; the tier tag is still visible when a
  calendar reminder lands on it.

- **Seven contextual links out of `/guides/` tasks.** The page ran to 1,763
  words about termites, hurricane prep, insurance verification and roof
  inspection and contained one link, to the shop. May's insurance task now
  points at the flood rule, September's roof inspection at the grant shelf,
  December's watch list at the calculator, and so on. Seven, not thirty-six: a
  link on every task is noise.

- **A dated line under the home page's grant cards.** It asserted four dollar
  figures and a county list with no date while every detail page dated the same
  facts correctly, and the trust panel four sections below promised in so many
  words that it would. The date is written by `build_chrome.py` from the same
  table the resource pages take theirs from, so re-checking a program updates
  the front door too and there is no second date to keep in step.

### Changed

- **`/storm/` is 1,215 words instead of 274.** It was four one-sentence cards
  and a $16.99 button, under a title promising before, during, after and the
  claim: the audit's C5 and the strongest argument on the site that this was a
  storefront. It now carries the three numbers to find while the map is empty
  (your wind deductible in dollars, whether you have flood coverage and when it
  starts, your evacuation zone), what the National Hurricane Center decides
  versus what your county decides, photograph-before-you-clean-up and why cause
  matters more than damage, and how a wind claim differs from a flood claim.
  Twelve outbound links, every one checked, to NHC, Ready.gov, FloodSmart,
  disasterassistance.gov and the five state emergency management agencies. The
  binder is still there, once, at the end.

  Its title and description changed with it, because the old ones promised what
  the page had not delivered.

### Fixed

- **A prose link on a dark band came out at 2.25:1** on the new About page.
  Fourth time this exact bug has appeared, after a deck link, the wordmark and
  `.shop-free`; the comments above two of those record the previous three. It
  is a general rule now rather than a fourth patch, with a reversal for the
  cards that paint themselves paper while sitting on a band, which is the trap
  that immediately caught it on `/shop/` at 2.66:1.

---

## [1.35.0], 2026-08-22

**The calculator now says who will help pay for the roof it just told you is
finished.** The page's whole answer is "one of these four is nearly done", and
for a roof that is the exact moment the grant programs matter. It had never
linked to them. The audit called this the highest value missing link on the
site and it was right: four of the five Gulf states put up to $10,000 toward a
stronger roof, and the one page most likely to be read by somebody who needs
that money never mentioned it.

### Added

- **A note between the results and the correction card on `/calculator/`.**
  Placed there deliberately: that is the moment of maximum intent, straight
  after the answer and before the reader starts adjusting inputs. It says the
  roof is the only one of the four with a public program behind it, names the
  figure, says plainly that we do not run any of them and do not decide who
  qualifies, and points at the shelf. It also links the wind mitigation
  discounts page, because a stronger roof earns a premium credit afterwards and
  that is the part most homeowners never think to ask about.

  It carries the site's own promise about dates rather than repeating an undated
  figure: the detail pages hold the checked date, and the note says so.

  Marked out from the cards around it with the accent edge, because it is a
  different kind of thing. The cards are this page's arithmetic; this is
  somebody else's money and the page is pointing at the door.

**No feed changed**, and `SEQUENCE` stays at 2.

---

## [1.34.0], 2026-08-22

**There is a menu on phones now, and every page has the same footer.** Below
832px the bar's links have always been `display: none`, and until this release
nothing replaced them: the whole of the navigation on a phone was a wordmark
and one gold button pointing at the calendar, whatever the reader had come for.
Most of this site's visitors arrive from a search engine onto a deep resource
page, on a phone, so that was most of the audience seeing none of the site.

**The bar and the footer moved out of the pages.** They were pasted into
sixteen HTML files. They now live in `site_chrome.py` and are written in by
`build_chrome.py`, and the two already-generated pages import the same
functions instead of keeping their own copies. A full site build is three
commands and they are listed in [HANDOFF.md](HANDOFF.md).

**No feed changed**, and `SEQUENCE` stays at 2.

### Added

- **A phone menu**, as a `<details>` rather than a script. It is keyboard
  operable and screen-reader announced for free, it works with scripting off,
  and there is no open/closed state for anything to get out of step with. It
  carries all fifteen destinations rather than a shortlist, grouped as Pages,
  Grants and programs, and Free tools, because on a phone it is the only way
  through the site. Every row is a 44px target and the summary is 44x44.
- **`site_chrome.py`**, which is now the one place that knows what pages this
  site has. Adding a page means an entry there, a row on `/resources/` if it is
  a resource, a sitemap entry, and an entry in `build_chrome.py`.
- **`build_chrome.py`**, which rewrites two regions in each hand-written page
  and touches nothing else. It is idempotent: running it twice changes nothing
  the second time.

### Changed

- **Every page carries the full footer.** Nineteen to twenty links, four
  columns. The seven resource pages used to carry four links, `/guides/` and
  `/calculator/` three, and those nine are exactly the pages the search traffic
  lands on. `/404.html` keeps its austere card, because a page that exists to
  get you unstuck already carries three ways out and now has the bar as well.
- **The footer CSS moved from `site.css` to `nav.css`**, for the same reason
  the bar moved there in 1.32.2: nine pages do not load `site.css`, and that is
  precisely why they could not have the footer. `.foot-links`, the one-line
  footer those pages used to carry, is deleted.
- **The footer uses `.foot-wrap`, not `.wrap`.** `.wrap` is 42rem on a resource
  page and 71rem everywhere else, and four columns inside 42rem is not four
  columns.
- **The wordmark is a 44x44 target below 480px**, where the label is hidden and
  the link had been the 18px glyph alone. Padding plus a matching negative
  margin, so nothing on the bar moved.
- **The bar has focus rings.** Every other interactive surface on the site
  named its own and the bar never did, so it fell back to the browser default
  on a dark ground.
- **One disclaimer sentence, one definition.** It was written out three times,
  in `site_chrome.py`, `build_calendars.py` and `build_calculator.py`. The
  feeds put it in every event description and the footer puts it on every page;
  they are the same promise and should not be able to drift.

### Fixed

- **The phone menu's panel rendered while the menu was closed**, with its links
  still focusable. Chrome hides a closed `<details>`'s contents with
  `content-visibility`, which implies `contain: paint`, which makes the details
  the containing block for an absolutely positioned child, so the panel escaped
  the hiding. Said explicitly now.
- **`/privacy.html` said "Back to the calendars" and linked to the site root**,
  which is not the calendars. The audit caught it as M18. Its "Last updated"
  date survives the move, because the page's own body says that date changes if
  anything about tracking does, which makes it part of the promise rather than
  decoration.
- **The footer's "Calendar setup help" and "The phone calendars" pointed at the
  same page.** One link now, called "The free calendars".

---

## [1.33.2], 2026-08-22

**Every piece of text on the site now meets WCAG AA for contrast, measured
rather than eyeballed.** Two palette tokens were failing and between them they
coloured most of the small type on the site: `--accent` at 4.27:1 on `--bg`,
which is every in-body link, and `--sand` at 3.53:1 on the deep green, which is
the wordmark, the gold button, every section label, every back link and every
footer link on the resource pages. The dark scheme had no failures at all,
because its values were lifted when it was written and the light ones never
were.

**Sixty-four combinations checked**: all sixteen pages, at 1440px and 390px, in
both colour schemes, compositing every background layer including alpha and
applying the large-text exemption. Before: 78 failing colour pairs. After: 0.

### Changed

- **`--accent` is `#2a6b70`**, from `#327d82`. Clears AA on all four light
  grounds: 5.46 on `--bg`, 5.90 on `--paper`, 4.95 on `--paper-2`. `--should`
  moves with it, which is what the note at the top of `theme.css` always
  intended by "Gulf teal for Should Do and links" — they had been the same
  value by hand rather than by rule.
- **The gold is now three tokens, because one value cannot do three jobs.**
  It has to be read against the deep green, read against paper, and act as a
  button ground, and `#a97822` failed all three at 3.53, 3.48 and 3.53.
  `--sand` stays as the decorative gold for rules, icon strokes and borders,
  which carry no text-contrast duty. `--sand-lift` `#c99230` is gold on the
  deep ground, and gold as a ground under `--deep` text: one value serves both
  because contrast is symmetric, at 5.00 either way. `--sand-ink` `#856012` is
  gold as text on paper, at 5.10 on `--bg` and 5.51 under white. In the dark
  scheme all three collapse to the existing `#cb9a45`, because every ground
  there is dark.
- **Fifty-one rules repointed** at whichever of the three matches the ground
  they actually sit on, across `site.css`, `nav.css`, both generators, the two
  austere pages and the seven resource pages.

### Fixed

- **The Google add-by-URL address on `/calendars/` was unreadable at 1.85:1.**
  `code` paints itself a paper ground but had no colour of its own, so inside
  the band section it inherited `--on-deep-mute`, a token meant for the dark
  ground. It is the one string on that page a reader has to be able to copy by
  eye. Now `--ink`, at 12.92.
- **Three links were still coming out as the browser's default `#0000ee`**,
  which in the dark scheme lands at 1.76 on `--paper`: the "how these numbers
  are calculated" line on the home page, the Texas line under the grant row,
  and the "say so through the Etsy shop" line on `/resources/`. `site.css` had
  no bare `a` rule at all, and the gap kept being found one link at a time —
  the comments above `.shop-free a` and `.deck a` each record a previous
  occasion. There is now a floor under every link, as the least specific rule
  in the file, so every component that sets its own colour still wins.
- **The Monthly Rounds card had white text on gold at 3.76.** `--tier-color`
  fed both the heading and the "Add to Google Calendar" button, and the comment
  above `.btn--buy` had already worked out that `--sand` needs dark text on it.
  The tier now uses `--sand-ink`, so the white reads at 5.51.
- **The comment above `.shop-free a` said the link sat "on the deep ground".**
  Measurement disproved it: `section.shop` carries no `.band`. Corrected, since
  a wrong note about a ground is what produces the next wrong colour.

**No feed changed**, and `SEQUENCE` stays at 2.

---

## [1.33.1], 2026-08-22

**A full audit of all sixteen pages, and the eight mechanical fixes that came
out of it.** The audit is `audit.md` at the repo root: three passes, findings
grouped Critical / High / Medium / Nitpick, each one with a file, a line, a
measurement and a fix. This release is the batch that needed no design
decisions. The larger items it found, the contrast tokens and the missing
mobile navigation, are ranked in [HANDOFF.md](HANDOFF.md) and are not in here.

**The worst of it was one CSS property.** `html { scroll-behavior: smooth }`
also animates the browser's own jump to a `#fragment` on load, and that
animation never completed. `/shop/#edition`, `/shop/#binder`, `/#who` and
`/calendars/#calendars` all finished loading at the top of the document with
the hash still in the address bar, so every "View details" button, every
footer shop link and every published Pinterest pin had been landing a reader
several screens away from what they clicked for. The redirect at the top of
`index.html` exists specifically to stop pins doing that, and had been quietly
defeated. The only two pages where fragments still worked were the only two
that do not load `site.css`.

**No feed changed.** The four singles, the eleven combinations, `month-tasks.js`
and `calc-widget.js` all regenerated byte-identical, so `SEQUENCE` stays at 2
and nobody's subscription moves.

### Fixed

- **`scroll-behavior: smooth` removed from `site.css`.** See above. The
  `prefers-reduced-motion` override that existed only to cancel it went too.
  Verified after: all six deep links land on their target.
- **`scroll-padding-top: 4.5rem`** added to `site.css` and to both generators.
  The top bar is sticky and 3.5rem tall, so fragments that did work put their
  target underneath it. Measured before the fix: 31px hidden on a guides task,
  which is the tier tag saying whether the job is a Must or a Should, and 56px
  on `/calculator/#adjust`, which is the entire section heading.
- **The `FAQPage` structured data is gone from the home page.** Six questions
  and answers, and not one of them appeared anywhere on the rendered page.
  Google requires FAQ markup to describe content a visitor can actually see,
  so this was the `aggregateRating` mistake in a different field, on the page
  the whole site's traffic depends on. Its answers had also gone stale,
  describing three seasonal tiers when there are four calendars. Chad's call:
  delete now, write a real FAQ section later and bring the markup back
  alongside it. A comment at the deletion point says so.
- **The three `Product` nodes point at their own covers.** All three had
  `img/hero-1600.jpg`, the live oak photograph, so every surface Google renders
  a product image on was showing a tree instead of the thing for sale. They now
  use `cover-kit.jpg`, `cover-binder.jpg` and `cover-agent.jpg`, the same files
  the visible cards use.
- **`floir.com` is now `floir.gov`.** Florida's Office of Insurance Regulation
  moved to a `.gov` address and the old one 301s. On a page whose credibility
  rests on sending people to the institution in charge, that is the one link a
  sceptical reader would check. `www.aldoi.gov` and `www.msplans.com`
  normalised to their canonical hosts in the same pass. Every other outbound
  government link was checked and returns 200.
- **The unclosed `<div>` on `/calendars/`.** The `</div>` written for `.wrap`
  had been closing the tier group instead, leaving `.wrap` to the parser to
  guess at. Closed, and the inline style it carried is now `.tier-list` in
  `site.css`. Every page on the site now balances.
- **`aria-current` on the seven resource pages.** The "Resources" trigger in
  the bar carried `aria-current="page"` while pointing at the shelf, so a
  screen reader announced the shelf as the current page from inside a state
  page. It is `aria-current="true"` now, which is the value for an ancestor,
  and each page marks its own entry in the dropdown with `page`.
- **Twelve internal links stopped routing through the Pinterest shim.** They
  pointed at `/#calendars`, which costs a home page load, a `location.replace`
  and a second load, breaks entirely with scripting off, and inflates the home
  page's pageview count in the analytics `privacy.html` promises are only
  counting visits. They point at `/calendars/` directly now. The shim stays for
  the published pins, which cannot be edited in bulk.

### Added

- `audit.md` at the repo root. Screenshots were impossible in that session, so
  the design pass was measured from the live DOM instead: computed colours,
  contrast ratios, element geometry and scroll positions at 390x844 and
  1440x900. Every number in it is a real measurement and can be re-run.

---

## [1.33.0], 2026-08-22

**The site is about owning a home here, not only about the calendar.** Chad's
direction: make this the place Gulf Coast homeowners come to find the hard
parts of owning a home, with the grant programs the easiest thing on it to
find. Etsy stays what it always was, a checkout, rather than the reason the
site exists.

**Grants only. No loans.** Chad's call, and it is a scope line rather than a
preference: a grant program has a published eligibility rule that can be
checked against a primary source and dated, which is what the pointer rule in
[HANDOFF.md](HANDOFF.md) was built for. Lending is a different kind of claim
and edges toward advice. Do not add loan pages without Chad reopening this.

**The calendar is not buried, and that was the other instruction.** On a
phone the free calendar button is still the first thing on the page at screen
0.8 of 12.7, the calendar door is still first of four at 2.1, and This Month
still sits at 4.8, above the new grants section at 6.0. The shop moved from
6.3 to 7.9, which is the only thing that went down.

**No feed changed.** The four singles and the eleven combinations are
byte-identical to v1.32.3, hashed before and after the rebuild, so `SEQUENCE`
stays at 2 and nobody's subscription moves.

### Changed

- **The tagline widened**, which is the whole reframe in one line. "Home
  maintenance for the Gulf Coast" became "Owning a home on the Gulf Coast,
  Texas to Florida", and the deck under it now names the roof grants
  alongside the climate before handing over the calendar. The `h1` is
  untouched: it came from a mockup Chad approved and it still says the right
  thing.
- **The title, description, og tags and the `WebSite` description in the
  structured data** all widened with it. The title is now "Gulf Coast Home
  Maintenance and Grants, Texas to Florida", 56 characters, so the states
  still survive Google's truncation.
- **A fourth door, Grants and programs**, in the Start here row. `.doors`
  goes 1 / 2 / 4 across the breakpoints rather than 1 / 3, and four across
  only above 72rem: a quarter of a 71rem wrap is too narrow for what a door
  card carries.
- **The home page has a grants shelf again**, as section 03. It went missing
  in the 1.29.0 halving, which left the programs that are now the site's
  reason for existing with no presence on the home page at all: nav and
  footer only. Four state cards, and Texas below them in a line of its own.
- **Texas is deliberately not in that row.** There is no statewide Texas
  FORTIFIED grant to put there, and the honest page says so. Do not complete
  the set by promoting it.
- **Resources moved from fourth to second in the navigation**, on all
  eighteen pages and in both builders that emit a bar. Calendar keeps first
  place.
- **`/resources/` is categorized**: "Roof grant programs, by state" and
  "Insurance rules and discounts". A flat list was right at seven entries and
  breaks somewhere before thirty. Its title, deck and meta widened too, and
  the deck now says out loud that we do not run these programs and do not
  decide who qualifies.
- **A second hero line for the grants**, beside the calculator's. Neither
  becomes a button: three buttons turn a clear choice into a menu, which is
  the reason recorded for the calculator's line in the first place.
- **The footer's Resources column is "Grants and programs"**, and Privacy
  moved out of it into About, where it belongs.

---

## [1.32.3], 2026-08-22

**The last two pages join the bar.** Every page on the site now carries the
same navigation.

### Changed

- **`404.html`** gets the bar with absolute paths, which matters more here
  than anywhere: Pages serves this file for a missing address at any depth,
  so a relative href would resolve against the wrong directory for exactly
  the visitors who are already lost. The page's own centering flex could not
  hold a sticky bar, so the body is a column now and the card centers in a
  box below it. Its duplicate wordmark came out, its "Free phone calendars"
  button points at `/calendars/` rather than the retired home page anchor,
  and its hardcoded font stacks became the shared tokens.
- **`privacy.html`** gets the bar without gaining a single external request:
  `nav.css` is same-origin, so `style-src 'self'` already allowed it and the
  policy did not move. The page still loads no scripts and no fonts, which is
  a promise its own text makes, so the bar draws in whatever type the device
  already had. That paragraph now says so.

### Fixed

- **Both pages carried `#0e2429` as their `theme-color`**, the pre-1.25.0
  palette, so a phone browser tinted its chrome the old green on them.

---

## [1.32.2], 2026-08-22

**One navigation bar, on every page.** Chad's call after the dropdown fix.

### Added

- **`docs/nav.css`**, the top bar extracted out of `site.css` so the pages
  that do not load `site.css` can carry the same bar without a second copy of
  the rules. That is the same reasoning behind `site.css`, `theme.css` and
  `analytics.js`: a thing several pages share cannot live inside one of them.
  Load order is theme, nav, then the page's own styles.

### Changed

- **The calculator page has the real navigation now**: the gold serif
  wordmark, the Tools and Resources dropdowns, and the free-calendar button,
  instead of a private copy of the bar styles and a row of plain links. Its
  `.mark-label` class went away in favor of the shared one.
- **The guides page and all seven resource articles gained the bar.** They
  had none at all, which had become a real dead end: "Guide" sits in the nav
  on every page, and the resource articles are the pages most likely to be a
  search visitor's first landing. Their quiet article design is unchanged
  below the bar, breadcrumb included.

### Fixed

- Dead `.cta--alert`, `.cta--kit` and `cta-pulse` rules dropped rather than
  carried across: no markup had used them since the 1.25.0 nav redesign.

---

## [1.32.1], 2026-08-22

### Fixed

- **The nav dropdowns had no background.** Chad caught it: the menu links
  were unreadable over whatever the page had behind them. The card wrapping
  them is a `span`, so it defaulted to `display: inline`, which measures 0x0
  around block-level children and paints its dark ground nowhere. One
  `display: block` fixes both menus, and the comment in `site.css` names the
  trap so it does not come back.

---

## [1.32.0], 2026-08-22

**Texas completes the five-state set, honestly.** tdi.texas.gov became
reachable and was verified directly, along with twia.org.

### Added

- **`/resources/texas-windstorm-coverage/`**: the page whose value is
  saying plainly that no statewide Texas FORTIFIED grant exists, and mapping
  what Texas has instead: TDI's windstorm inspection program and coastal
  building standards, the WPI-8 certificate, TWIA as the insurer of last
  resort, and the insurer discounts IBHS's directory does list. Includes the
  re-roofing sequence that keeps coastal Texans from ending up with a
  compliant roof their insurer cannot see. Checked against TDI, TWIA and
  IBHS, 2026-08-22.

### Changed

- The wind mitigation page's Texas section carries the TDI link it was
  waiting on and cross-links the new page; its could-not-verify caveat is
  retired. Resources dropdown, footers, index and sitemap carry Texas.

The grants shelf now covers all five Gulf states plus the flood rule and
the discounts map: eight resource pages, every one checked against primary
sources and dated.

---

## [1.31.0], 2026-08-22

**Florida joins the grants shelf.** Four of five Gulf states covered.

### Added

- **`/resources/my-safe-florida-home/`**: the free wind mitigation
  inspection and the two grant types, matching (two-thirds reimbursement up
  to $10,000) and low-income (no match required), with the homestead,
  $700,000 insured value, and pre-2008 permit rules and the four priority
  groups. Checked against mysafeflhome.com and the program's own 2025-26
  Program Terms document, downloaded and read directly, 2026-08-22. The
  page's angle is the honest one the program itself argues: the inspection
  is worth having even with no grant, because Florida law makes the
  discounts it documents mandatory.

### Changed

- Resources dropdown, footers, index, sitemap and the wind page's Florida
  section carry it. Texas remains: no statewide equivalent exists, so its
  page is "what Texas has instead", and tdi.texas.gov still has to become
  reachable for verification.

---

## [1.30.0], 2026-08-22

**The grants shelf goes multi-state.** Chad's observation: the site claimed
Texas to Florida but the only state grant page was Mississippi's. Two more
now exist, both verified against their primary sources today.

### Added

- **`/resources/strengthen-alabama-homes/`**: the original FORTIFIED grant
  program, run by the Alabama Department of Insurance since the 2011 act, 100
  percent of mitigation cost up to $10,000, county-by-county rounds. Checked
  against strengthenalabamahomes.com, the program's own site, 2026-08-22.
- **`/resources/louisiana-fortify-homes/`**: up to $10,000 by lottery in 25
  eligible parishes, run by the Louisiana Department of Insurance. Checked
  against ldi.la.gov/fortifyhomes directly, including the current
  rounds-closed status line and the parish list, 2026-08-22.

### Changed

- The Resources dropdown, footers, index rows, and sitemap carry both new
  pages, and "The $10,000 roof grant" labels became "Mississippi roof grant"
  everywhere, because there are three $10,000 roof grants on the shelf now.
- The wind mitigation page's Alabama and Louisiana sections cross-link the
  new grant pages.

Still to come in the set: Florida (My Safe Florida Home) and the honest Texas
page (no statewide equivalent exists; what Texas has instead). Texas also
waits on tdi.texas.gov being reachable for verification.

---

## [1.29.2], 2026-08-22

### Changed

- **The "see what you're actually getting" section rearranged**, Chad's ask:
  the two-column squeeze made the pages and covers tiny, and white paper on a
  light ground vanished. The fan now runs full width at twice the sheet size,
  the three product cards are back at full size below it, and the section sits
  on the dark band again, where white paper reads as paper.

---

## [1.29.1], 2026-08-22

### Changed

- **The hero crop slid down the photograph**, object-position 42% to 72%, so
  the porch and dormers carry the frame instead of mostly canopy. Chad's ask.

---

## [1.29.0], 2026-08-22

**The final mockup convergence, and a real bug it flushed out.** Chad asked
for the site to look exactly like the latest mockup set. The layout now does;
the mockups' invented content (garden tasks, a rewritten founder story, a
"days to dry homes" statistic, products and prices that do not exist) was not
reproduced, because the layout is theirs but the facts are ours.

### Fixed

- **Every feed button on /calendars/ had been handing out 404 addresses since
  the page was created in 1.22.0.** `calendar-buttons.js` derived its base
  from the current page's directory, which on a subpage resolved to
  `/calendars/gulf-coast-*.ics`, files that do not exist. Found the moment
  the picker moved onto that page and its links were actually fetched. The
  base is now the site origin on every page, and both the picker and the four
  cards were verified to return 200.

### Changed

- **The hero is photographic again**: the photo runs behind everything with
  the scrim heaviest under the headline, white type over it, and the month
  card floating right, per the final mockup.
- **The home page is half its former length.** The picker moved to
  /calendars/, which is now the free calendar's page in full; the home page
  anchor redirects there the same way the old Pinterest anchors redirect to
  the shop. The signup moved into the footer on a divider row, and its
  handler in `calendar-buttons.js` now binds before the feed-section guard so
  it works on pages with no feed section at all.
- **This Month and the borrowed-time check share one two-panel section.** The
  right panel runs `calc-widget.js`, generated by `build_calculator.py` from
  the same data and arithmetic as the calculator page, rendering the four
  systems inline with status chips. With scripting off the form is a plain
  GET to the full calculator.
- **The page spread and the product cards share one section**, fan left,
  three compact cards right. The story and the trust list share another,
  side by side as panels.
- **The nav gains a Guide item** (the calendar contents page), and the body
  runs light between the dark stat band and the dark footer, as mocked.

---

## [1.28.0], 2026-08-22

**The rest of the approved mockup set, including the two resource pages that
used to be refused.** The mockups showed a flood insurance article and a wind
mitigation article with invented "checked" dates. Rather than fake them, this
release researched and wrote them for real, checked against primary sources
on today's date, which is what makes the Resources page finally match the
picture honestly.

### Added

- **`/resources/flood-insurance-30-day-rule/`**: the 30-day waiting period
  and its four exceptions, quoted from and attributed to FloodSmart's own
  buy-a-policy page, the flood zone lookup at FEMA's Map Service Center, and
  why May 1 is the real deadline. Checked 2026-08-22.
- **`/resources/wind-mitigation-discounts/`**: premium credits for wind
  mitigation across the five Gulf states, every state figure attributed to
  IBHS's incentives directory, with the LDI homepage verified directly.
  tdi.texas.gov refused connections at check time, so Texas deliberately
  carries no regulator link until one has actually been verified. Checked
  2026-08-22.
- **`/storm/`**, the Storm Season landing page: the four phases (before,
  during, after, insurance and claims) at the high level the free side is
  allowed, with the binder as the complete system. The nav's Storm prep entry
  lands here now instead of jumping straight to a buy section.
- **Dropdown menus** under Tools and Resources in the nav, per the mockups:
  hover or keyboard focus, with the top-level links still going somewhere
  real on their own.
- **The This Month section is four checklist columns**: the month's task in
  each tier plus the seven Monthly Rounds, which repeat whatever the month.
  `month-tasks.js` now carries the rounds titles too.
- **Door icons** on the three doors, and the free-calendar button went solid
  gold.

### Changed

- **The calculator shows the kit's lifespan ranges** ("12–15 years") beside
  each verdict instead of the bare point figure, with a build-time check that
  the planner's number sits inside the kit's range so the two cannot drift.
  The system icons sit in outlined boxes and the results carry a "learn how
  these numbers are calculated" link to the correction card.
- The resources index, home resource shelf, footers and sitemap all carry the
  two new pages and the storm page.

---

## [1.27.0], 2026-08-22

**The full-width layout, from the screenshot Chad approved.** His words: how
the page is full width, and how the image looks.

### Changed

- **The wrap went from 50rem to 71rem** on every page that loads `site.css`,
  and the top bar with it. Grids scale with the width; the components that
  read as columns of text and controls, the picker, the month card, the mini
  calculator, the buy cards, the signup, carry their own caps and center in
  the wider page, because a 71rem line of body copy is unreadable.
- **The hero photograph bleeds to the viewport's edge**: no rounded box, no
  shadow, flush against the bar above and the stat band below, with the month
  card floating on the photo. On a phone the card slides up over the photo's
  bottom edge instead. The first bleed formula resolved its percentage
  against the grid column and pushed the card off screen; the shipped one
  measures from the wrap, and the comment in `site.css` names the bug so it
  does not come back.
- **The free-calendar button is back on the bar at every width**, gold
  outline, per the screenshot.

---

## [1.26.1], 2026-08-22

**The hero photograph Chad picked.** A closer golden-hour porch under the
live oak, in through the usual pipeline: new master at `docs/img/hero.png`,
`optimize_images.py` rebuilt `hero-1600.jpg` and `hero-900.jpg`.

### Changed

- The new master is 4:3 where the old one was 16:9, so `hero-1600.jpg` is
  now 1600x1200 and every page's `og:image:height` moved from 900 to 1200
  with it, including the two generated pages' templates. The taller shape
  also fits the split hero's photo column better than the old wide one did.

---

## [1.26.0], 2026-08-21

**The approved mockup, implemented.** Chad liked a set of visual mockups of
the redesign, so this release closes the gap between 1.25.0 and them. Two
things in the mockups were deliberately not reproduced: the two resource
articles that do not exist yet, whose invented "checked" dates will never be
printed for checks that did not happen, and the 3D product cover renders,
because the real covers are the real product.

### Added

- **`/resources/`**, the resources index page from the mockup: one row per
  page with its checked date, currently holding the one page that exists. The
  nav's Resources link points here on every page, and it is in the sitemap.
- **The calculator is the mockup's tool now**: centered title, a year stepper
  with minus and plus, a Check My House button, and one card per system with
  an icon, the age at display size, the typical Gulf Coast life with the due
  year, a wear bar, and a colored status chip: Already on borrowed time, Due
  soon, Start planning, On schedule.
- **The benefits row** under the fanned pages: Practical, Organized,
  Print-friendly, Yours forever.

### Changed

- **The top bar is the brand's dark green everywhere**, with the wordmark set
  as a two-line gold serif and the nav as white uppercase links. No button at
  desktop widths, exactly as mocked; the free-calendar button appears only on
  screens where the links have gone.
- **The hero is the mockup's split**: light ground, copy left, the photograph
  contained on the right as an object, and the This Month card floating over
  its edge. The deck is the mockup's shorter one.
- **The Gulf Coast year chart carries five rows** now: A/C season (the
  9-month stat drawn as a bar, March through November), termite swarm,
  hurricane prep, hurricane season, and peak heat and humidity. The four
  pressures sit under it as a quiet icon row instead of boxed cards.
- **The tier cards are the mockup's**: colored chip, uppercase name, two
  short lines, and a See tasks link. Heading: Three levels. One goal.
- **Product cards** show a pages line and an uppercase View Details outline
  button, on the shop and the home page.
- **The stat band is centered with hairline dividers**, and the year chart,
  month, levels, and pages sections take centered headings, as mocked.

---

## [1.25.0], 2026-08-21

**The redesign, from the external design review Chad commissioned.** The
review's frame: this is a Gulf Coast homeowner field guide, not a
home-services company, and the site should look the way the PDFs already do.
Chad's instruction was to follow the guide, and everything in it is in except
three things adapted on purpose: the "show pages big enough to read" idea
ships as the existing protective crops arranged as overlapping sheets, because
readable interiors would reverse the 1.10.0 paid-content line by the back
door; the founder-photo idea waits on a photo only Chad can supply; and the
nav's Tools and Resources entries carry only the tool and the resource that
exist.

### Added

- **Web typography.** Newsreader for headlines, Inter for interface text,
  loaded from Google Fonts with full system fallbacks. The stacks live in
  `theme.css` as `--font-serif` and `--font-sans`; every page, hand-written
  and generated, reads those tokens. The CSP on each page gains the two fonts
  origins, which serve type and cannot run code, and `privacy.html` explains
  the request.
- **The month cards.** A floating "This month" card in the hero and a full
  "What should I be doing in <month>?" section, both filled for the visitor's
  actual month from `docs/month-tasks.js`, which `build_calendars.py` now
  generates from the same `TASKS` the feeds publish. Titles only: the free
  half, by construction.
- **The three doors**, the decision system from the review: keep up with my
  house, get ready for storms, see what's getting old.
- **The oversized stat band**: the four numbers at poster size on the dark
  green ground, directly under the hero.
- **The mini calculator** on the home page: a build-year field that hands the
  year to `/calculator/?year=`, which the calculator now reads and answers
  immediately. A plain GET form, so it works with scripting off.
- **The desk section**: the six page crops overlapping like sheets on a
  kitchen table, on the home page.
- **The resource shelf and the trust section**: the grant page as a dated
  card, plus the review's "we show our work" points, which were already true
  and are now said.
- **Site navigation**: Calendar, Storm prep, Tools, Resources, Shop, plus one
  filled "Get the free calendar" button, the same bar on every hand-written
  page. The structured footer replaces the single row of links.

### Changed

- **The palette** moved to the review's values, which are the products' own:
  deep Gulf green `#17322c`, warm paper `#f5f2e9`, brass `#a97822`, brick
  `#a94f3d`, Gulf teal `#327d82`, in `theme.css` for every page at once. The
  year diagram's band fills moved with it.
- **The home page is rebuilt in the review's section order**: hero with the
  month card, numbers, doors, free calendars, the year, this month, tiers and
  the mini calculator, products, the desk, resources, story, signup.
- **The shop's top cards carry one CTA each**, "See what's inside", opening
  the detail section where the buy button lives. Quick decision first, deep
  reading second, and the long-form copy stays.
- **The story section is shorter** and titled in the review's phrase: I
  needed this, so I made it.
- **The calculator reads like a tool**: the build-year input and the verdict
  set at display size.
- The grant page's tailpiece is now a **Related tools** list: binder,
  calendar, calculator.

---

## [1.24.1], 2026-08-21

**The grant page had no route a person would find.** 1.24.0 linked it from the
footers and the sitemap, which is a route for crawlers. Chad caught it within
the hour.

### Fixed

- **A hero line for the roof grant page**, in the same slot the calculator
  earned: one sentence under the two buttons, sitting just below the season
  countdown it belongs next to. If resource pages ever number more than two,
  that is the moment a resources index page exists and the hero carries one
  line pointing at it instead of one per page.

---

## [1.24.0], 2026-08-21

**The first resource page, and the rule it establishes.** Chad refined the
authority direction the same evening it was set: the site never presents
itself as the authority, it points at the institutions that are and makes
their pages easier to get through. Facts stay attributed and linked, the
site's own contribution is the walkthrough, and every resource page carries a
visible "checked on" date that moves when a fact is re-verified.

### Added

- **`/resources/strengthen-mississippi-homes/`**, the first resource page:
  Mississippi's $10,000 FORTIFIED roof grant, run by the Mississippi Insurance
  Department. Every specific was checked against MID's own page, the wind
  pool's site and the reporting on Senate Bill 2409 on 2026-08-21. The
  "statewide by early 2027" date circulating in contractor blogs has no
  primary source and is deliberately absent: the page says the statute is
  statewide by design and points at MID's page for phase announcements. Prose
  layout in the mold of `privacy.html`, measured by analytics, binder as the
  quiet one-paragraph next step, not-affiliated disclaimer at the bottom.
- **A footer link to the page** from the three hand-written pages, labelled
  "The $10,000 roof grant".

### Fixed

- **`sitemap.xml` was missing `/shop/` and `/calendars/`**, live since 1.22.0.
  Both added, along with the new resource page, and the sitemap's comment now
  names the rule: a new page goes into the sitemap in the same commit.
- **`analytics.js` claimed three pages load it**, a count that was already
  stale. The comment now says what is true regardless of count.

---

## [1.23.2], 2026-08-21

**The shop page, 13.3 phone screens to 9.8.** Asked whether each product should
get its own page. The answer was no, and the reason was that length was not the
disease: each product was described three times on one page, so splitting would
have hidden the repetition rather than removed it.

### Changed

- **The buy card's blurb is gone from all three products.** Every product had a
  grid card line, a section deck and a buy blurb, three passes at the same
  contents. The grid card already describes the product and the deck already
  positions it, so the buy card is a buy box now: name, price, button, terms.
- **The page previews are one swipeable row on a phone** instead of three
  stacked images. They are crops of a page top rather than something to read, so
  a strip shows the same thing in a third of the height. The container scrolls,
  never the page. Unchanged at 40rem and up, where three across already fit.
- **The shop cards lie on their side below 46rem**, cover left and text right.
  Upright, three of them were 2.9 screens of contents list sitting directly on
  top of the sections they list. Now 1.33.

### Deliberately not done

- **A page per product.** Etsy already is the product page, with photos, a
  description, an FAQ and eventually reviews, and a copy of that on this site is
  a second thing to keep in step that will go stale. The SEO case is the
  strongest one for it and it is weaker than it looks, because those pages would
  compete against this shop's own Etsy listings, which carry marketplace
  authority a new domain will not beat. It also means rebuilding the Pinterest
  redirect a second time.

  **When it becomes right:** pointing an ad at one product. A dedicated landing
  page is genuinely better for paid traffic and would finally show which product
  people care about. There is no paid traffic yet, so it is not today's problem.

  **The better version of the idea**, when there is appetite for it, is a
  content page that happens to sell one product: something people actually
  search for, which Etsy cannot host, with the product as the answer at the
  bottom. That earns traffic. A product page only reorganizes traffic that
  already exists.

### Notes

- Feeds byte-identical to 1.23.1, `SEQUENCE` stays at 2.
- Desktop is unchanged: 7 screens, cards still upright, previews still three
  across.

## [1.23.1], 2026-08-21

### Changed

- **The free calendar section moves to the band, and the picker becomes the
  loudest card on the page.** It was the quietest: `--paper-2` on the paper
  ground measured **1.06** against it, which is not a card so much as a faint
  rectangle around the one thing that section exists to get clicked. It now
  takes the tier cards' treatment, a lifted paper card with a shadow, plus the
  accent bar that means free everywhere else on the site. Against the deep
  ground it measures **15.84**.
- The same change fixes an alternation regression from 1.23.0. Removing the
  setup section left three paper sections in a row, and the page had stopped
  alternating. It runs paper, deep, paper, deep, paper again.

### Fixed

- **"Free, and it stays free." was invisible.** `.deck strong` is `--ink`, an
  absolute near-black, so the bolded opening of that deck vanished the moment
  its section moved to the deep ground. It reads the surface token now and
  follows the section wherever it goes. Measures 12.48.
- **This is the third absolute token caught on a ground it was not written
  for**, after the deck links in 1.22.0 and the wordmark in the same release.
  The pattern is worth naming: a value that names a color directly is a value
  that breaks the next time a section changes ground, and the fix is always to
  read `--on-surface` instead. The rest of that section was swept and everything
  else sits inside a paper card, where the absolute tokens are correct.

### Notes

- Feeds byte-identical to 1.23.0, `SEQUENCE` stays at 2.
- Checked at both widths: the picker holds one row of checkboxes on desktop and
  three on a phone, its buttons stay inside the card, and nothing overflows.

## [1.23.0], 2026-08-21

**The free calendars page.** Chad, looking at the calendar section: "we don't
need both of these visible."

### Changed

- **The home page carries the picker and nothing else.** The four individual
  feed cards and the picker were both on it, which made the reader choose
  between two ways of choosing before choosing anything. The picker answers the
  question most people arrive with, so it is the one that stays.
- **`/calendars/` is a new page** with the four feeds one at a time and all the
  setup help, linked from under the picker and from the footer. Somebody who
  wants a single tier, or who cannot get one onto a phone, goes there.
- **Home page: 11.1 phone screens to 9**, and 23.7 before the split in 1.22.0.
  The new page is 4.5.
- **`docs/calendar-buttons.js`**, lifted out of the inline script, because two
  pages now need the feed buttons, the preview warning, the Android note and
  the clipboard handler. Everything in it is guarded by an existence check and
  it returns immediately on a page with no feed section.
- The Pinterest redirect moved into the head. It was at the foot of the body,
  which meant a pin visitor watched the home page render before being sent to
  `/shop/`. It needs no DOM and now fires before the page paints.

### Fixed

- **Two pieces of copy went stale in the restructure and would have read as
  nonsense.** The deck said "All four of these are free" with nothing visible to
  point at, and "not a sample of the kit above" when the kit moved to `/shop/` in
  1.22.0. It now reads "Free, and it stays free. Not a sample of the printables."
- The picker's heading was "Or take them as one calendar", where the "Or" was an
  alternative to the cards that are no longer there. It is "Build your calendar".
- A code comment pointed at "the section above" for the same reason. It names
  `/calendars/` now.

### Notes

- All four feeds byte-identical to 1.22.0, `SEQUENCE` stays at 2.
- The four cards on `/calendars/` are the same markup, moved rather than
  rewritten, so the copy and the badges are unchanged.

## [1.22.0], 2026-08-21

**The shop is its own page.** Asked for as "the site is getting messy", which it
measurably was.

### What the measurements said

On a phone the single page ran to **23.7 screens** and 2,123 words with 46
clickable things on it. The first buy button was at screen 2.3. The free
calendars, which the site is named after and which every Pinterest pin and
search result arrives for, were at **screen 18.2 of 23.7**, behind three
product pitches. Each product was pitched twice, once in the shop grid and
again in its own section, and the three product sections were 9.4 screens, 40
percent of the page.

### Changed

- **`/shop/` is a new page** carrying the grid and the three product sections.
  The home page keeps the argument, the free calendars, the setup help and the
  About section.
- **Home page: 23.7 screens to 11.1**, 2,123 words to 1,129, 46 clickable
  things to 23. The free calendars moved from screen 18.2 to **6.2**.
- The sticky bar's first button is "The shop" rather than "The kit, $12.99",
  since it now leads somewhere rather than jumping down the page.
- **`docs/site.css`**, lifted out of an 839 line `<style>` block in
  `index.html`. Two pages sharing a look cannot each keep a copy of it, which
  is the reasoning `theme.css` and `analytics.js` already exist under.
- The three `Product` blocks moved to the shop page's structured data, with
  their `url` fields repointed at `/shop/#...`, so search engines send buyers
  where the product is actually described.
- Section numbering: the home page runs 01 to 06, the shop 01 to 03.

### The redirect, which is not optional

Five live Pinterest pins link to `/#edition`, `/#agents` and `/#binder`. Those
were home page sections until this release. GitHub Pages cannot issue a
redirect, so a short script at the top of `index.html` rewrites those three
hashes to `/shop/` and replaces the history entry so the back button still
works. Those pins are published, cannot be edited in bulk, and Pinterest is one
of the few traffic sources this shop has. All three were tested and land on the
right section. `#calendars` correctly stays on the home page.

`build_calendars.py` and `build_calculator.py` emitted `../#edition` into the
generated pages, so both were repointed at the source rather than in the output.

### Fixed

- Two more browser-default links: the wordmark, which became a link home on the
  shop page and inherited link styling, and a link inside a deck, which had
  never happened before. Deck links are now set for both grounds in `site.css`
  rather than patched per section, which is the third time this class of bug
  has appeared.
- The CSP comment claimed the stylesheet was inline in the file. It is not any
  more, and dropping `'unsafe-inline'` is now one step away rather than two.

### Notes

- All four `.ics` feeds are byte-identical to 1.21.0 and `SEQUENCE` stays at 2.
  This release does not touch a single subscriber.
- The shop page is 13.3 screens on a phone, which is long, but everyone on it
  arrived to look at products. That is the difference from before, when the
  same length sat in front of people who came for a free calendar.

## [1.21.0], 2026-08-21

**Cut as one self-contained release so it can be reverted whole.** Chad asked
for a rollback point before it was built. Nothing here touches the four existing
feeds, which are byte-identical to 1.20.0, and `SEQUENCE` stays at 2.

### Added

- **A picker on the calendar section: tick what you want, subscribe once.**
  Four feeds meant somebody who wanted three of them ended up with three
  entries in their sidebar. The picker hands out a single address carrying
  exactly the selection.
- **Eleven combined feeds**, every selection of two or more, built at build
  time. The four singles already existed and one ticked box resolves to its own
  feed rather than to a combination of one. 229 KB of static files in total.

### How it works, and why it works this way

A subscription is a URL that Google fetches from its own servers, so there is
no per-person state to hold on a static site. The only way to offer a choice is
to build every choice in advance and hand out the matching address. Four feeds
make fifteen useful selections, which is small enough to enumerate. Per-task
picking, "everything except the septic reminder", is 2^36 and would need a
server; that is noted in [HANDOFF.md](HANDOFF.md) against the Cloudflare move
already recorded there.

### Notes

- **`combo_file()` in the build and the picker's filename logic have to agree.**
  If they ever diverge the picker hands out a 404, so they are written to look
  alike and there is a comment on each pointing at the other. All fifteen
  selections were exercised in a browser and every one returned 200.
- UIDs match the single feeds, so subscribing to both a single and a
  combination containing it shows shared events twice. The picker offers one
  address rather than several, and each combined feed's description says so.
- A combination takes its color from the most demanding feed in it, so anything
  containing Must Do still reads as the urgent one.
- `renderActions()` was extracted from the load-time loop so the picker can
  re-render its own button row as boxes move. The copy-to-clipboard handler was
  already delegated on the section, so it picked up the new buttons unchanged.

### The one thing that decays

Reverting this is clean **today**, because nothing points at the combined feeds
yet. It stops being clean the moment somebody subscribes to one: their calendar
is pointed at an address that would 404, and there is no way to tell them. If
this is going to be undone, undo it before it has users.

## [1.20.0], 2026-08-21

**`SEQUENCE` goes to 2.** Every subscriber's existing events move, which is the
first time that has happened since the feeds launched. Read the note at the
bottom before touching task dates again.

### Changed

- **Task dates spread across the month.** Must Do on the 1st, Should Do on the
  10th, Going Above on the 20th. Everything used to sit on the 1st, so thirteen
  days a year carried anything at all and a subscriber opening a week view on
  any of the other three hundred and fifty-two saw an empty calendar with no way
  to tell that from a broken feed. Chad reached exactly that conclusion about
  his own product on 2026-08-21. Spread, something lands in three weeks of four.
- November 30 stays put. It is the close of hurricane season and the date is the
  whole point. May's Must Do sits on the 1st with the rest, which still clears
  the 30-day flood policy window ahead of June 1.
- **The guide link is labelled "Details:" rather than "How to:".** Parked in
  1.10.0 for the next `SEQUENCE` bump, because the page stopped carrying steps
  when they moved into the kit and a label promising them was overselling what
  it leads to. This is that bump, so it travels here rather than earning its own.

### Added

- **A fourth feed, Monthly Rounds**, at `gulf-coast-monthly-rounds.ics`. Seven
  rounds a month, one per area: HVAC and air, plumbing, safety, appliances, the
  exterior walk, interior upkeep, and the generator and storm kit. Every item
  travels in the event description.
- **Deliberately a fourth feed rather than a fourth tier.** The three tiers are
  levels of effort on one seasonal list. This is a different kind of thing, the
  short routine that repeats regardless of season, and subscribing to it is a
  separate decision: seven events a month is welcome to somebody who wants a
  routine and noise to somebody who came for twelve seasonal reminders.
- **Seven events a month, not twenty-four.** The list ran to twenty-four jobs,
  which as separate reminders is 288 events a year against the seasonal
  calendar's 36. That is the volume at which people mute a calendar rather than
  read it. Grouped by area it is 84, it lands in most weeks, and nothing is lost
  because each event carries its whole list.
- Rounds fall on the 3rd, 6th, 8th, 13th, 16th, 23rd and 26th, which interleaves
  them with the seasonal tasks rather than stacking on them, and keeps every
  round inside a February.

### Notes

- **Overlaps with the seasonal calendars are deliberate.** Detectors, GFCIs, the
  condensate line, gutters, the roof and the generator appear in both. The
  monthly version is the quick pass and the seasonal one is the thorough
  version, and the wording differs to say so: the monthly safety round is press
  and hold the test button, while January is fresh batteries and replacing any
  detector over ten years old.
- **UIDs are unchanged**, verified against 1.19.1. With the same UID and a
  raised `SEQUENCE`, a client moves the event it already holds instead of adding
  a second copy, which is the whole reason this is safe to do at all.
- The printed kit is untouched. `build_printables.py` filters `TASKS` by month
  and never reads the day, so spreading the dates changed nothing about the 27
  pages, and the rounds live in their own constant rather than in `TASKS`.
- All four feeds verified: CRLF throughout with no bare LF, no line over the
  75 octet limit, `SEQUENCE:2` everywhere, seven `FREQ=MONTHLY` events in the
  new feed and none of them carrying a guide link, since the contents page has
  no anchors for them.

## [1.19.1], 2026-08-21

### Fixed

- **The setup instructions told a lie about phones, and it cost the owner an
  evening.** The Google panel said adding the feed from a browser makes it
  "appear on every device on that account". It does not. Google keeps a
  per-device sync list for the mobile app, and a newly subscribed calendar
  starts switched off, so it lands on desktop and never reaches the phone. Chad
  followed his own instructions on 2026-08-21 and concluded the feed was broken.
  It was not: the feed returns 200 as `text/calendar`, parses clean, CRLF
  throughout, twelve events, and the certificate is good until November.
- The panel now says adding it puts the calendar on the account rather than on
  the phone, makes switching it on in the app a real step rather than an aside,
  and names the case nothing in the app can fix: when the calendar is missing
  from the app's own Settings list, the only control is
  `calendar.google.com/calendar/syncselect`, which the app does not link to.

### Noted, not changed

- **Thirteen days a year carry an event.** Every task sits on the 1st, plus
  November 30, so a subscriber opening a week view on any of the other three
  hundred and fifty-two days sees an empty calendar and cannot tell that from a
  broken one. That is the same false conclusion the owner reached, and it is the
  free product's real weakness rather than a display detail. Spreading each
  month's three tasks through the month would fix it, and it rewrites dates
  subscribers already hold, so it needs a `SEQUENCE` bump and belongs in its own
  release. Recorded in [HANDOFF.md](HANDOFF.md).

Feeds are byte-identical to 1.19.0 and `SEQUENCE` stays at 1.

## [1.19.0], 2026-08-21

Google Analytics, and the reversal of the zero-tracking position.

### Added

- **Google Analytics 4 on the three pages that matter**: the home page, the
  calendar contents page and the free calculator. Property `G-KB3D46WDYK`.
  Chad's call, 2026-08-21, made deliberately rather than drifted into. The shop
  has been running on nothing but Etsy's own stats since it opened, which meant
  there was no way to tell whether anybody was arriving at the site at all,
  which is the one number the whole business currently turns on.
- **`docs/analytics.js`**, which exists so the Measurement ID lives in exactly
  one place. Three pages load it. A constant pasted into three files is a
  constant that drifts, and this project has already paid for that lesson once
  with the four version markers. An empty `GA_ID` disables the whole thing:
  nothing is requested and no cookie is set.

### Changed

- **The Content Security Policy names Google and nothing else.**
  `googletagmanager.com` in `script-src` is now the only third party permitted
  to run code, and the `google-analytics` hosts in `connect-src` and `img-src`
  are the only destinations a measurement may be sent to. The property that
  made the old policy worth having is intact: a tracker that arrives by paste
  rather than by decision still fails loudly instead of silently working.
- **`docs/privacy.html` says what is now true**, in the lede, the opening line,
  the meta description and the date. The page had promised that if anything
  ever watched visitors it would say so before that went live, so the wording
  and the tag ship in the same release rather than the wording following after.
- The zero-tracking rule in [HANDOFF.md](HANDOFF.md) is replaced by the
  decision that superseded it, so a future session does not read the old rule
  and quietly argue the position back.

### Deliberately not done

- **`404.html` and `privacy.html` are not measured.** Both run no script on
  purpose, `404.html` at `script-src 'none'`, and neither sees enough traffic to
  justify widening its policy.
- **The calculator sends the visit, never the answer.** The page tells visitors
  that nothing they type leaves their machine, and that remains true: no build
  year, system name or computed figure is attached to an event, however useful
  it would look in a report. The constraint is written into the header of
  `build_calculator.py` so it is hit before it is broken.
- **No custom events yet.** Enhanced measurement covers outbound clicks, which
  is the Etsy click. Feed subscribes and signup submits are worth instrumenting
  once data is confirmed arriving, on the principle that you verify a pipe
  before sending structured data down it.

### Notes

- The three `.ics` files are byte-identical to 1.18.0, so no subscriber sees
  anything and `SEQUENCE` stays at 1.
- Verified in a browser before release: with the ID empty, no `gtag`, no
  `dataLayer`, no cookie and no request; with an ID set, the tag loads, the
  `_ga` cookies appear and there are zero CSP violations. Both subdirectory
  pages resolve `../analytics.js` correctly, the two unmeasured pages load no
  analytics at all, and the calculator still computes.

## [1.18.0], 2026-08-16

### Added

- **The storm season workbook**, built but not listed. The companion to the
  storm binder and the fifth product: ten tabs of the things paper cannot do.
  Wind and flood deductibles resolved to dollars against your savings, a 500 row
  home inventory subtotaled by room and against the contents limit, the supply
  calculator with a live "still need" column, a damage log subtotaled by which
  policy pays, a claim call log, and four contractors scored against ten checks
  and eight red flags. Built by `build_workbook.py` from `workbook_data.py` and
  verified by `qa_workbook.py`, which compiles the workbook and reads the
  answers back rather than checking them by eye. Fifteen cases, all passing.
- **`Receipts & Loss of Use`, which is a gap in the binder rather than a
  duplicate of it.** The binder's claim steps tell the buyer to keep every
  receipt and correctly say loss of use is a separate limit, and there is
  nowhere in the binder to log either. This tab keeps mitigation spending in its
  own subtotal and says on the page why: mitigation is reimbursable under the
  duty to prevent further damage and is not drawn from the loss of use limit.
  Buyers conflate the two constantly. Worth adding to a v2 of the PDF as well.
- The rooms and the supply rules are imported from `binder_pages.py` and
  `check_against_binder()` fails the build if they drift, so the two products
  cannot end up calling the same room different things.

### Fixed

- **Two corrupted strings in `binder_pages.py`**, and therefore in the live
  $16.99 binder PDF. `insurer's` and `board's` had been mangled into control
  characters by an apostrophe pass at some point before 1.11.0, on the damage
  log page and the contractor vetting page. Reworded rather than re-apostrophed,
  because the file carries no apostrophes anywhere else in 682 lines of prose.
  **The binder PDFs need rebuilding and re-uploading to the listing.**

### Notes

- Nothing about the workbook is on the site or on Etsy. Deliberate: the shop's
  constraint is traffic rather than products, and this is a fifth thing to sell
  to the same room. It earns its place by making the binder worth more rather
  than by competing with it.
- Two things in the build spec were changed on purpose. `Unknown — described
  below` lost its em dash, because those dropdown values are also `SUMIF`
  criteria and a punctuation fix later would silently break a subtotal. And the
  spec's count of un-entered sub-limits,
  `COUNTIF(range,"Limit not entered")+COUNTIF(range,"LIMIT NOT ENTERED*")`,
  double-counts: `COUNTIF` is case-insensitive, so the wildcard matches the
  exact string too. It counts entered limits and subtracts instead.
- The feeds are byte-identical to 1.17.0 and `SEQUENCE` stays at 1. No task
  content changed, so subscribers have nothing to pick up.

---

## [1.17.0], 2026-08-16

### Added

- **The free calculator**, at `/calculator/`. Type the year the house was built
  and it answers whether four of the most expensive things you own are already
  past due. It is the only page on the site that gives something before it asks
  for anything, which is what makes it the one worth linking or pinning, and the
  shop's constraint is traffic rather than conversion. The arithmetic runs in
  the visitor's browser, so nothing typed into it leaves their machine and the
  page adds no origin to the policy.
- Placed as a line in the hero under the two buttons rather than as a third
  button, because three buttons turn a clear choice into a menu. Also in both
  footers, the guides page tailpiece, and `sitemap.xml`.
- **The reserve planner**, built but not listed. One spreadsheet, nine tabs, 49
  systems, a 30 year forecast and a funding dashboard. Its `Quick Check` tab is
  the paid version of the calculator: the same estimate from the same build
  year, across twelve systems, with the region factor applied. Built by
  `build_planner.py` from `planner_data.py` and verified by `qa_planner.py`,
  which compiles the workbook and reads the answers back rather than checking
  them by eye. Eleven cases, all passing.

### Changed

- Four became the number of systems on the free page. It was briefly twelve,
  which was too much to be a teaser and too little to be a product.

### Notes

- `What Breaks Next` existed for a few hours as a standalone `.html` download
  and is now the workbook's `Quick Check` tab. A raw `.html` attachment cannot
  be relied on to open on a phone, and no static format fixes that: PDFs and
  images cannot compute, and a zipped `.html` is worse rather than better. The
  only thing that reliably calculates on a phone is a spreadsheet.
- The feeds are byte-identical to 1.16.0. `SEQUENCE` stays at 1: no task
  content changed, so subscribers have nothing to pick up.

---

## [1.16.0], 2026-08-15

### Added

- **Page previews in all three product sections.** Three per product, with
  captions, above each buy card. Until now nobody browsing the site had seen a
  page of anything they were being asked to pay for, which is a lot of trust to
  ask of someone buying a printable.
- `build_site_images.py`, renamed from `build_site_covers.py` because it now
  makes the nine previews as well as the three covers. Committed outputs, for
  the same reason the covers already were: the sources live under gitignored
  `product/` and a fresh clone could not rebuild them.

### How this stays inside the 1.10.0 decision

`README.md` puts the step-by-step, the Watch List, How To Find Out and Your
First Month on the paid side, and the listing builders render exactly those
pages. The previews get around that by **cropping rather than shrinking**, and
the crop is the whole protection: what falls below the cut is not in the image
file, at any zoom.

- **Shrinking was tried first and abandoned.** At 420px wide the body text of a
  month page is still perfectly legible. Picking a smaller number until it stops
  being legible is guesswork dressed up as a rule, and it fails the moment
  someone upscales it or a better model reads it.
- **On the month pages the crop lands on a line that already exists.** The task,
  its one-line instruction and the "why" sit above it, and all three are free
  and already public inside the `.ics` feeds. The numbered steps start below it.
  Nothing paid is in the file.
- The Watch List preview shows three of seventeen rows. The home page already
  charts eight of them, deliberately, so this is inside an existing teaser
  rather than a new disclosure.
- The binder previews are its blank forms, an inventory sheet and a claim log,
  where the structure is the useful part and there is no prose to give away.
- Each preview was opened and read back before shipping, rather than trusting
  the arithmetic.

### Fixed

- **Two links had never been styled and rendered browser-default blue**, the
  agent cross-sell inside the kit's buy card and the privacy link under the
  signup. Both sit on paper and now take `--accent`, 7.29 against the card.
  Pre-existing, unrelated to the previews, found while checking this work.
- Preview captions bottom-align across each strip. The three crops are not the
  same shape, because the pages are not, and forcing a common aspect ratio would
  crop sideways into the page margins.

## [1.15.2], 2026-08-15

### Changed

- **The hero's free CTA is no longer gold.** 1.15.1 made gold the checkout
  color across all six Etsy buttons, which left the loudest button on the page
  wearing "this costs money" to offer something free. It takes a light fill,
  `--on-deep` with `--deep` text, measuring 12.48 on the light scheme and 13.38
  on the dark one against both its own label and the hero ground behind it.
- Teal was the obvious alternative, since that is what the FREE badges use lower
  down, and it does not work here: `--accent` against `--deep` is about 1.4:1,
  so a teal fill sinks into the hero's own ground. Written down because it looks
  like the right answer until it is measured.

The two colors now each mean one thing: gold goes to a checkout, light is the
free action. The outlined secondary button is untouched.

## [1.15.1], 2026-08-15

### Changed

- **Every button that ends at an Etsy checkout is gold.** All six of them, the
  three in the shop grid and the three on the product cards, so "this one costs
  money" is a color the reader learns once. New `.btn--buy`, reusing the exact
  pair the hero's primary button already used rather than introducing a yellow:
  `--sand` with `--deep` text, because white on sand lands near 3:1 and fails.
  Measures 5.35 on the light scheme and 8.06 on the dark one.
- The big buy buttons carry a 2px shadow that was mixed from `--accent`. It now
  mixes from `--sand`, or a teal lip sat under a gold button. The no-`color-mix`
  fallback moved with it.
- **The agent edition reads $39.00 rather than $39**, on the shop card and on
  its buy card, so all three prices carry cents. The structured data already
  said 39.00 and is unchanged.

## [1.15.0], 2026-08-15

### Added

- **A shop grid under the hero.** Three product cards with a cover image, a
  price, a Buy on Etsy button and a link down to the section that makes the
  case. Until now the only way to learn the shop had three products was to
  scroll through three long sections, and a reader who left early never knew
  two of them existed.
- `build_site_covers.py`, which makes `docs/img/cover-*.jpg` from the cover
  render each listing builder already produces. Those covers are committed,
  unusually for build output, because their sources live under gitignored
  `product/` and a fresh clone would otherwise have a grid with no images.

### Why a grid and not a carousel

Asked for as a carousel, built as a grid deliberately. A carousel shows one
product and puts the other two behind an interaction most people never make,
which is the opposite of the problem being solved here. An auto-rotating one is
also a WCAG 2.2.2 failure. The shops this is modelled on, Etsy included, are
grids. The grid needs no JavaScript, stacks to one column on a phone, and shows
all three products in a single screen.

### Why only cover images

The covers are title pages: the product name, its one-line promise, and nothing
a buyer is paying for. The listing builders also render the Watch List, How To
Find Out and Your First Month, and those are on the paid side of the line in
`README.md` settled in 1.10.0. None of them may come to the site without
reversing that decision on purpose.

### Fixed while building it

- **`.band p` was repainting the card prices.** It is a class plus an element,
  so it outranks a lone class, and the prices came out in the band's muted tone
  instead of the brand red. The card rules are scoped through `.pcard` now.
- **The free-calendars link in the grid rendered as browser-default blue.**
  Nothing had ever styled a bare link on the deep ground before. It takes
  `--sand`, which every other link on a band already uses.

### Kept

The three product sections stay where they are. The grid is an index, not a
replacement: the arguments those sections carry, the $8,000 deductible, the 540
sheets, the Watch List chart, are the case Etsy's own listings cannot make, and
a card cannot hold them. The grid is unnumbered because the 01 to 09 sequence is
an argument that builds and a shelf of products is not a step in it. On the band,
so the page still alternates strictly and the grid reads as continuous with the
hero above it.

## [1.14.0], 2026-08-15

Came out of an external design critique. Roughly half of it described a site
three versions old, and two of its recommendations would have broken documented
decisions, so what follows is the part that survived checking. What was declined
and why is recorded in [HANDOFF.md](HANDOFF.md) so it is not re-litigated.

### Fixed

- **Buying anything required JavaScript, and now does not.** The three buy
  buttons were built by a script from `SHOP_URL`, `BINDER_URL` and `AGENT_URL`
  and appended into empty slots, so a visitor with scripting blocked, or one of
  the small number whose script request simply fails, saw a price with nothing
  to click. The anchors now ship in the markup. The critique reported this as
  "no visible purchase button", which was wrong about the live page and right
  about the underlying build.
- `wireBuy` and the three URL constants are gone with it. Unlisting a product is
  now one instruction rather than two mechanisms: delete its anchor, its
  `.buy-price` line and its `Product` block in the structured data, which is
  what the structured-data comment already told you to do.

### Added

- **A third link in the sticky bar, "The kit, $12.99".** The bar is the only
  navigation that follows the reader, and it carried the free feeds and the
  seasonal binder but no path to the flagship. The price is in the label because
  "The kit" alone does not tell a first-time reader whether clicking it costs
  anything. It hides below 46rem, measured as the width where three buttons and
  the wordmark stop sharing a line.

### Changed

- **The per-app setup steps fold into `<details>`.** Three quarters of that
  section was instructions for an app the reader has not chosen yet, sitting
  between the products and the About section that closes the page. Visible text
  drops from 1,834 characters to 973. Native `<details>`, not a scripted
  accordion, so it still opens with JavaScript blocked and find-in-page still
  reaches inside it.
- The Android interception note goes inside the Google panel. It apologized for
  a failure before anyone had clicked anything; folded, it reaches the person
  who has that problem and nobody else.
- **The agent card's blurb stops repeating the three cards above it.** It restated
  540 sheets, the typing and the license close enough to verbatim that the two
  read as a stutter. It now says what is in the box, which nothing else on the
  page did: four PDFs, print and fillable of both documents, and that the
  branding persists once saved.

### Checked and found already correct

Recorded because the critique reported each as a defect and a future reader will
otherwise re-check them.

- The season diagram already carries `role="img"` and a descriptive
  `aria-label`, so a screen reader reads the summary rather than "JANFEBMAR".
- The signup honeypot is already `aria-hidden` on the wrapper and `tabindex="-1"`
  on the input.
- The hero image already has an empty `alt` inside an `aria-hidden` container.
- The stat strip has a 5px gap between number and label at every breakpoint, so
  nothing collides.
- The kit is 27 pages in the builder, in the built PDF, on the site and in the
  Etsy listing copy. All four agree.
- Bar and body contrast pass AA throughout. The kit link measures 6.46 on the
  paper ground, identical to the link beside it.

## [1.13.0], 2026-08-15

### Added

- **A hurricane season countdown in the hero**, above the buttons, linking to
  the binder. It states whichever of three facts is next rather than printing
  all of them: how long until the season starts, until the September 10 peak,
  or until it ends on November 30. Today it reads "Peak of hurricane season is
  in 26 days."
- **Days, not a ticking clock.** Seconds counting down to a six month season is
  theatre, and days is both the unit a reader can act on and the unit the whole
  product is organized around. It states a fact and links to the thing that
  answers it rather than manufacturing alarm, for the same reason the structured
  data carries no invented rating.
- Hidden in the markup until the script has a real number. A countdown showing a
  blank or a stale figure is worse than no countdown, and anyone without
  scripting still gets the season dates from the stat strip directly below it.

### Notes on the implementation

- **Compared as local calendar days, never as raw timestamps.** Subtracting two
  `Date` objects and dividing by 86400000 is off by an hour across a daylight
  saving change, which is enough to round a day the wrong way, and it would show
  a reader in Galveston at 11pm a different number from one in Pensacola ten
  minutes later. Both ends normalize to UTC midnight of their local date.
- **Verified against all 365 days of a year**, by extracting the shipped
  function and running it against stubbed dates rather than checking today and
  assuming. All seven branches read correctly, including the two nobody would
  see for months: November 30 says "Today is the last day of hurricane season",
  and December rolls to the following June rather than reporting a negative.
  Singular and plural are right at the boundaries, so May 31 reads "1 day".

## [1.12.1], 2026-08-15

### Changed

- The sticky bar's binder button reads "Hurricane checklist" rather than
  "Hurricane prep". Chad's wording, and it matches the term the listing title
  leads on. Sentence case to match "Free calendars" sitting next to it. It grows
  from 120 to 145 px, still one line and still clear of the wordmark at 375 px.

## [1.12.0], 2026-08-15

### Added

- **A second button in the sticky bar, for the binder.** Filled in the brand's
  red rather than outlined in the teal the rest of the furniture uses, so it
  reads as the one urgent thing on the page. It scrolls to the binder section
  rather than leaving the site, which puts the reader at the card with the price
  and the button on it. The binder is the only product with a deadline, and the
  sticky bar is the only element that follows the reader down the page.
- A slow pulse on it, a ring fading outward every 2.4 seconds. **Deliberately a
  pulse and not a blink.** A hard on and off at a noticeable rate is a WCAG
  2.2.2 problem, it never hides the label this way, and blinking is the one
  animation pattern people reliably read as an advert, which is the opposite of
  what this brand sells on. The existing `prefers-reduced-motion` block stops it,
  verified by applying the same declaration and confirming the animation count
  drops to zero. The solid red carries the emphasis on its own when it does.

### Changed

- **The small-screen rule no longer hides both buttons.** `.topbar a.cta` was
  set to `display: none` under 30rem, written when there was one button and
  dropping it was free. The seasonal button now stays: a phone in August is
  exactly the case it exists for.
- To make room, the wordmark gives up its text below 30rem and keeps the house
  glyph. The name is already in the tab title and the hero, and the button is
  worth more than its second reading. Measured at 375px: the button is 120 by 32
  and sits inside the bar with no horizontal overflow.

## [1.11.1], 2026-08-15

### Changed

- **The agent section moves onto the band, restoring the page's alternation.**
  Adding the binder in 1.11.0 put three paper sections in a row, since the
  binder, the agents and the free calendars all sat on the paper ground. The
  page alternates strictly again: paper, deep, paper, deep, paper, deep, paper,
  deep, paper. It uses the same `--band-bg` as every other band, not a variant,
  so there is still exactly one dark ground on the site.
- Every hairline between sections is gone as a result, and correctly so. That
  rule only fires between two sections sharing a ground, and no two paper
  sections are adjacent any more, which is what its own comment asks for.

### Fixed

- **The points grid was unreadable on a band, which nothing had exposed until
  now.** `.point .pn`, the large number on each card, takes `--accent`, and on
  the light scheme that is a dark teal sitting near 2:1 against the deep ground.
  The grid had only ever appeared on paper sections before the agent section
  moved, so this was latent rather than new. It now takes `--sand` on a band,
  the token already designated for deep grounds and already used there by
  `.sec-no`. Measures 5.35 on the light scheme.

## [1.11.0], 2026-08-15

### Added

- **The storm season binder is on the site**, as section 05 with its own buy
  card at $16.99. Chad published the Etsy listing the same day, which answered
  the open question from 1.10.0 about whether the site should link to a third
  product. It earns a version by the rule in this file: the binder now has a
  live buy path, which is what was being waited for, rather than merely
  compiling.
- A third `Product` block in the structured data, with the binder's price and
  listing URL. The comment above that graph now names all three URL constants,
  since the rule about deleting a block when its URL is emptied applies to each.
- `BINDER_URL` and a third `wireBuy` call. No new machinery: `wireBuy` was made
  per-card in 1.10.0 and takes a third slot without changes.

### Changed

- **The binder sits above the agent edition, not below it.** It sells to the
  same person as the kit, a homeowner, and it is the only product on the page
  with a deadline: search for every term it lives on collapses in winter and
  peaks around September 10. An agent arriving at the kit's license wall has a
  direct link out of that card, so adjacency was doing less work for that
  section than it appeared. A homeowner had no such link and would have had to
  scroll past a realtor-only pitch. Worth revisiting out of season, when the
  binder is the one product nobody is shopping for.
- Sections after it renumber: agents 05 to 06, free 06 to 07, how-to 07 to 08,
  who 08 to 09.
- Plain section rather than a band, so the kit keeps the deep ground and stays
  the loudest paid thing on the page.
- The card's copy was cut to the length the other two cards use. First draft ran
  44 to 47 words per point against the agent card's 33 to 35, and 69 words of
  blurb against 52 and 57. Now 35 to 38 and 54.

## [1.10.0], 2026-08-15

**The step-by-step detail is kit only now.** Chad's call, and it corrects a
split that had been the wrong way round since the guides page shipped.

### Changed

- **`docs/guides/` no longer prints `STEPS`.** The tools to have on hand, the
  numbered steps and the caution were free to anyone with the URL, which is the
  material the $12.99 kit is sold on. All of it comes off the site. The page
  drops from 101 KB to 40 KB, and all 186 steps, 8 tool lists and 11 cautions
  were checked against every published file afterwards to confirm none of them
  survive anywhere, feeds included.
- **The page is now the schedule rather than the method.** It keeps the task,
  the one-line instruction and the "why", which the `.ics` feeds publish to
  every subscriber anyway, so withholding them here would have hidden nothing
  and left thirty-six live calendar events pointing at empty anchors. Retitled
  from "How to do each of these" to "What is on the calendar", because a title
  promising how-to would be advertising something the page no longer carries.
- **The structured data is an `ItemList`, not thirty-six `HowTo` blocks.** A
  `HowTo` carries its steps in the markup, so leaving that in would have
  republished the whole thing in a tidier form than the page ever had.
  Structured data is published content, not metadata about it.
- The page now opens with a pointer to the kit for anyone who came looking for
  the method, once at the top rather than under all thirty-six tasks, where it
  would read as thirty-six adverts.
- The home page's "Not sure how to do one?" block promised step-by-step detail
  that is no longer there. It now points at the kit for the method and at the
  contents page for the schedule.

### Kept deliberately

- **All thirty-six anchors.** Every guide link inside all three feeds was
  checked against the rebuilt page: 36 of 36 still resolve. Nobody's calendar
  breaks.
- **`has_guide()` unchanged**, though it now reads oddly. It gates the link
  inside every event's `DESCRIPTION`, so narrowing it to check `GUIDES` alone
  would strip that link from all thirty-six events and force a `SEQUENCE` bump
  for no gain. There is a comment on the function saying so.
- **Curated video links**, when there are any. Those are other people's work,
  linked and not republished, so they were never the kit's to withhold.

Feeds are byte-identical to 1.9.0 and `SEQUENCE` stays at 1.

**Known wrinkle, deliberately not fixed here.** Each event's description still
labels the link "How to:", which is no longer quite what it leads to. Correcting
it changes all three feeds, so it is worth bundling with the first curated video,
which needs a `SEQUENCE` bump anyway.

---

## [1.9.0], 2026-08-15

Came out of a security and branding review of the whole site. Nothing here
changes what a subscriber sees: all three feeds are byte-identical to 1.8.0 and
`SEQUENCE` stays at 1.

### Added

- **The brand has a face.** `build_brand.py` now writes `docs/favicon.svg`,
  `docs/icon-180.png` and `docs/icon-512.png` from the house glyph it was
  already drawing for the shop icon, and both pages reference them. Every
  browser tab, bookmark and home screen shortcut was a blank document icon
  before this. The favicon runs the glyph at 0.74 rather than the shop icon's
  0.62: at 16 px the shop version's margin reads as a dark square with something
  indistinct in it.
- **Somewhere to go from the guides page.** It carried 4,642 words across all
  thirty-six tasks and exactly one link, the back arrow, while every calendar
  event deep links into it. Twelve times a year a subscriber landed on the most
  useful page on the site and found no next step. It now ends with the free
  calendars, one quiet line about the kit, and the signup, in that order.
- **A privacy page**, at `docs/privacy.html`. The site collects email addresses
  and hands them to a third party and had no privacy notice at all. It also says
  plainly that nothing here watches visitors, which is true and is worth saying.
- **A branded 404**, at `docs/404.html`, with absolute paths throughout: Pages
  serves it for a missing address at any depth, so relative links would resolve
  against the wrong directory for exactly the people who are already lost.
- **`robots.txt` and `sitemap.xml`**, and a canonical tag on every page. The
  canonicals matter most: the old `viqeaux.github.io` address still resolves,
  and without them it can compete with the real domain for the same content.
- **Structured data.** `Product` for both editions, `FAQPage` on the home page,
  and a `HowTo` for each of the thirty-six tasks on the guides page, generated
  from `STEPS` so it cannot drift from the page it describes. No invented
  ratings or reviews: those go in when Etsy has real ones.
- **The origin on the site.** "I built this for my own house first" now sits
  above the footer, in the same words as the Etsy About section. The site was
  asking $12.99 and $39 from an anonymous voice while the strongest thing in the
  project sat on another website.
- **Three points arguing for the agent edition.** The kit's card had a diagram, a
  sample month and a lifespan chart standing behind it; the $39 product had a
  paragraph. The objections are always the same three, so there are three
  answers: what you actually hand over, how much work it is, and whether you are
  allowed to.
- **A honeypot on the signup**, on both pages. Disabled before submit, so
  MailerLite never receives a field it has no definition for.

### Changed

- **A Content Security Policy on both pages**, plus a referrer policy. GitHub
  Pages cannot set response headers, so it travels in the document. The page
  loads no third-party code today and the point of the policy is to keep that
  true: a pasted widget or an analytics snippet now fails loudly instead of
  quietly reading the signup. `frame-ancestors` is ignored in a meta tag, so
  clickjacking protection is not available on this host at all, which is
  acceptable on a page with no authenticated actions and is written down rather
  than assumed.
- **The subscribe buttons are built as nodes**, not as an HTML string. Every
  address in them comes from `location.href`. It was not reachable on Pages,
  which 404s any path that is not a real file, but the point of the rewrite is
  that it no longer depends on the host to be true.
- **The Android note is a disclosure**, not an open card. How often Google
  Calendar actually intercepts the link is still unmeasured, so this was a
  paragraph of troubleshooting sitting on the buttons for every Android visitor,
  most of whom never needed it. Collapsed it costs one line and is still there
  at the moment someone taps a button and nothing happens.
- **`<main>` and a skip link** on the home page. The guides page already had a
  main landmark; the home page had no way past the header for anyone using a
  keyboard or a screen reader. `main` opens at the hero, because a skip link
  that lands past the `h1` has skipped the content.
- **Titles and descriptions target the search phrasing.** Nobody searches "Gulf
  Coast home maintenance"; they search "Florida home maintenance checklist", and
  every page that currently ranks for this subject is a Florida or state-named
  one. Both pages now name the states. The guides page was titled "How-to
  guides", which targeted nothing, on the page carrying all thirty-six jobs.
  Titles are 54 and 60 characters and descriptions 147 and 142, so nothing
  important falls past where Google truncates. The pages still say Gulf Coast
  throughout: this is how they get found, not what they are called.
- The home page description no longer opens on salt air. One task of thirty-six
  is about salt, while fourteen are heat and humidity and five are hurricane
  season, so leading on salt described a coastal strip rather than the Gulf
  South. Less accurate, and a smaller audience.

### Fixed

- **"What to have to hand" is British.** It was live on the guides page and in
  both Etsy descriptions, while the home page already said "on hand", so the
  site contradicted itself. For a product whose whole claim is knowing this
  coast, that is exactly the tell that undercuts it. Both listings need the
  corrected description pasted in by hand.
- `kit_sections.py` read "Check the skirting and any flood vents are intact",
  which wants a "that" in American usage. This one is inside the kit, so the
  PDFs need rebuilding and re-uploading.

Minor rather than patch: new pages, new capability on the guides page, and a new
section on the home page. No task content changed.

---

## [1.8.0], 2026-08-15

### Added

- **Pinterest, as a channel rather than an afterthought.** `build_pins.py`
  renders six pins at 1000 x 1500 from the real kit pages, the same discipline
  the Etsy photos follow, and [product/pinterest.md](product/pinterest.md)
  carries the boards, the setup order and the copy for every pin. The market
  data has said since the beginning that volume is the binding constraint and
  that discovery cannot come from Etsy search, and this is the first thing built
  against that. Each pin targets one search intent, because a person looking up
  hurricane prep and an agent looking for a closing gift will never type the
  other's words.
- **Open Graph tags on the landing page.** The site had none, so every share of
  it resolved to a grey card and Pinterest had to guess at an image. Absolute
  URLs, since scrapers resolve them against their own host.
- **The Pinterest domain claim.** A `p:domain_verify` tag in the head. Without
  it, pins pointing at the site carry no shop attribution, including the ones
  other people reshare.

### Changed

- The README's file map had drifted: `build_agent_edition.py`,
  `build_agent_listing.py` and `build_brand.py` all shipped without being listed
  in it.

Minor rather than patch: a new capability, and a channel that did not exist
before. No task content changed, so `SEQUENCE` stays at 1 and all three feeds
are byte-identical to 1.7.0.

---

## [1.7.0], 2026-08-15

### Added

- **The realtor edition, and a section on the site that sells it.** A second
  paid product at $39: the full 27 page kit branded with an agent's name,
  brokerage, phone and license number on every page, plus a four page
  leave-behind for the closing table. `realtor closing gift` draws 9,400
  searches a month against 31.3k listings, a ratio of 1:3.3, where nothing else
  in the market data beats 1:21. Minor rather than patch: the site gained a
  section and a second buy path.
- The section sits directly under the kit rather than at the end. The agent who
  needs it is most likely reading the kit card and running into a license
  written for one household, so that card now points at it.
- **`build_agent_edition.py`**, producing four files, each document in a print
  and a fillable version. Run with no arguments, every detail comes out as a
  ruled blank that `build_fillable.py` turns into a form field, so an agent
  types their details once and saves, with no work per order. Pass `--logo` and
  it is baked in at build time, which is the only part that costs anything per
  sale. AcroForm has no image field an ordinary reader will populate, so a logo
  cannot be self-serve however much one would like it to be.
- **Why a four page leave-behind exists at all.** Handing a client 27 pages
  twenty times is 540 sheets, and nobody does that twice. The license was never
  the thing worth paying for, because it cannot be enforced on a PDF. What the
  $12.99 kit genuinely cannot do is fit the job.
- **A `BRAND` block in `build_printables.py`**, disabled by default. With it off
  the kit builds byte-identical to `HEAD`, verified by an A/B against a clean
  checkout.
- **`build_agent_listing.py`** and an `--agent` mode on `build_video.py`, for
  nine listing photos and a 14 second video. Two photos exist only for this
  listing: a footer close-up at twice actual size, the only way to prove the
  branding runs past the cover, and a blank cover beside a filled one, which
  answers the assumption that this is made to order and will be waited on.

### Fixed

- **The buy slot hid every price on the page, not only its own.** With one
  product that was invisible. With two, an empty `AGENT_URL` would have blanked
  the kit's price and download promise as well. Now scoped to the card that owns
  the slot.

### Changed

- The kit's listing copy no longer says an agent edition is coming, in both the
  license paragraph and the client-gifting question. It is here.

## [1.6.0], 2026-08-14

### Added

- **A signup for future releases, at the end of the free calendars.** The site
  has had no way to hear about anything since the kit listed. The MailerLite
  form was still in the markup but inside `#buy-slot`, and the script wipes that
  slot to write the buy button in whenever `SHOP_URL` is set, so the form only
  ever rendered in the one state the site will not be in again. Minor rather
  than patch: this is a capability the live site did not have.
- It is no longer a waitlist for the kit. The heading is "Hear about the next
  one" and the note promises only when there is something new, which is not
  often. The old copy promised one email at launch, the wrong promise for a list
  that outlives the launch.

### Changed

- The ask sits after the three free calendars rather than inside the buy card,
  which is the goodwill moment: someone who has just been handed three free
  things, not someone deciding whether to spend $12.99.
- The block is styled to not read as a fourth tier card. No colored left bar, an
  uncolored heading, no shadow. It keeps the `--paper` ground on purpose: the
  field is defined by its `--rule` border, and on `--paper-2` that border and
  the fill both land within 1.2 of the block behind them, which leaves the input
  invisible until it takes focus.
- `#buy-slot` is empty in the markup now, and the no-listing branch writes "Not
  listed yet" into it rather than falling back to a waitlist that no longer
  exists there.

### Note for the shop owner

- The MailerLite group is still named "Complete edition waitlist" and now
  collects general signups. Renaming it is a change in the MailerLite account,
  not in this repo. The form endpoint is a form ID and does not move when the
  group is renamed, so no code change follows.

## [1.5.4], 2026-08-14

### Changed

- **The free calendars now say so three times over.** The $12.99 kit sits
  directly above them, and a reader scanning down carries that price with them
  and assumes the feeds are priced too. "Free" was in the section only twice
  before, as a small section label and as one word mid-sentence in the deck,
  and both are easy to miss at scanning speed. There is now a solid pill in the
  heading, a deck that opens on it and names the wrong idea outright ("not a
  sample of the kit above and not a trial"), and a badge on each of the three
  tier cards beside the tier name. Six mentions, up from two. The deck also
  swaps "no signup" alone for "no signup, no card", since the card is the thing
  a suspicious reader actually wants ruled out.
- The pill and the badges take their color from `--accent` against `--paper`,
  the pair the topbar link already uses, so they invert with the palette
  instead of needing a dark-scheme variant. 7.4:1 on the light ground and 6.8:1
  on the dark one.

## [1.5.3], 2026-08-14

### Fixed

- **The price and the reassurance line sat left of center on desktop.** Not the
  button, which was centered correctly all along. `.buy p` caps those paragraphs
  at 30rem and centers them with auto side margins, and the shorthand
  `margin: 0 0 1.35rem` added in 1.5.2 zeroed those margins, dropping both
  against the left edge of a wider card. Auto restored on the sides.
- **The button ignored its `min-width`.** An anchor is inline, and min-width
  does not apply to inline elements, so it rendered at 219px rather than the
  272px intended. Now `inline-block`.

### Changed

- The price is the brand's brick red rather than ink, so it reads as a price at
  a glance instead of as more type. It is the palette's existing red, not a
  discount red, and it lifts to the paler variant on the dark scheme.

## [1.5.2], 2026-08-14

The buy card reads as something for sale.

### Changed

- **The price moved to sit with the button.** It had been a small uppercase
  label above the heading, which is exactly how the section eyebrows are
  styled, so it read as a category label rather than a price, and it sat five
  lines from the thing you click. It is now 2.6rem serif immediately above the
  button, with "one time, no subscription" under it.
- **The button carries weight**, wide enough to hold its own against the price
  and with a solid drop edge, so it reads as a control rather than a link.
- **A reassurance line under the button**: instant download, two PDFs, prints
  on letter paper. That is the "what happens if I click" question answered
  where it gets asked.
- A rule separates the description from the price, so the card has a pitch half
  and a purchase half rather than one undifferentiated column.

### Notes

- The waitlist path still works: with `SHOP_URL` empty the price and the
  download promise hide themselves, since advertising a price above a form for
  something nobody can buy would be worse than the old layout.

## [1.5.1], 2026-08-14

Audit pass. Stale claims found and corrected, some of them live.

### Fixed

- **The site said the kit was eighteen pages.** It is twenty-seven, and the
  wrong number sat directly above the buy button. The blurb now also mentions
  the seven conditional sections and the fillable file, neither of which the
  site had caught up with.
- **The listing copy claimed the last page of the PDF points to the free
  calendars.** No such page exists; it died with the removed reportlab builder.
  Both places now point at gulfcoasthomemaintenance.com instead. The same copy
  suggested featuring a phone-calendars photo that was never rendered.
- **The kit footers printed wrong page numbers**, "Page 15" on a sheet that is
  eighteenth of twenty-seven. Footers now carry section names, which cannot go
  stale the way numbers already had, twice.
- The site still described the guides as pairing each task with a video, and
  promised how-to videos on the way. The guides are step-by-step text, and no
  videos exist yet. The guides page footer likewise discussed dead video links
  with zero videos on the page; that line now appears only once one does.
- "See the full edition" button, two product renames behind the buy section it
  scrolls to.

### Removed

- A stray fill-test PDF from `product/`, an unused import, an unused parameter.

### Notes

- The three feeds are byte-identical before and after, verified by hash.
  Subscribers see nothing.
- The corrected kit PDFs need re-uploading to the Etsy listing, and two lines
  of the live description need the same edit as the copy here.

## [1.5.0], 2026-08-14

The kit is on sale, and the site points at it.

### Changed

- **`SHOP_URL` is set**, so the buy slot now shows a button to the Etsy listing
  instead of the waitlist. The waitlist did its job: it collected interest while
  there was nothing to sell, and it steps aside the moment there is.
- **The price on the site is $12.99**, corrected from $7.99. It was written
  before the search data settled the question, and was still sitting in three
  places: the price line, the button label, and a comment.
- The price is now stated once, in the markup. The button no longer repeats it,
  so changing it later means editing one line rather than hunting for the rest.

### Notes

- The button uses the listing URL rather than the shop URL, so buyers land on
  the product rather than a shop front they have to search.
- Still unverified: Android link interception, which needs a real phone.

## [1.4.0], 2026-08-14

A fillable copy of the kit, so a buyer can type into it or print it blank.

### Added

- **`build_fillable.py`**, which produces a second file with 97 real form
  fields: the 34 Watch List blanks, every task checkbox, the first-month
  checklist, the conditional contents page, and the notes lines. Shipped
  alongside the print version rather than replacing it, so anyone printing at
  home still gets clean pages.

  Chrome's print-to-PDF emits no form fields, so they cannot come from the HTML.
  The generator marks each blank, headless Chrome reports where it actually
  landed, and reportlab stamps invisible fields there for pypdf to merge on.
  Measuring rather than calculating means the fields follow the layout when the
  design changes.

### Changed

- The listing now ships two files and says so. The description previously
  stated the file was not fillable, which is no longer true, and `fillable pdf`
  replaces `coastal homeowner` in the tags.

### Notes

- Verified by round trip rather than by eye: values written into fields, saved,
  reopened and read back. Confirmed on real hardware too.
- Desktop readers save form data reliably; some phone apps allow typing but not
  saving. The listing copy says so plainly rather than letting a buyer find out.

## [1.3.0], 2026-08-14

The kit becomes the paid product, and every task gains step by step detail.

### Added

- **Step by step detail for all 36 tasks** in `task_steps.py`, with what to
  have on hand, the order to do it in, and the mistake that costs money. Free on
  the guides page, and printed in the kit. Where a task is genuinely a
  hire-someone job it says so, and the steps become what to ask for.
- **Seven "if you have one" sections** in `kit_sections.py`, kit only: septic,
  well water, pool, generator, raised or pier foundations, storm shutters, and
  waterfront. Written for this coast rather than in general, so the septic page
  leads with the high water table and the pool page says not to drain it before
  a storm.
- **`build_printables.py`**, which lays the kit out in HTML and CSS and renders
  it through headless Chrome. Replaces a parallel reportlab builder from another
  session, which was solving the same problem with a different product strategy.
- **`build_listing_images.py`**, which renders the Etsy photos from the real kit
  pages so a preview cannot show something the file does not contain.
- **The Gulf Coast Year** is now a page in the kit. It was described in the
  listing copy while existing only on the website, which would have been
  misrepresenting the product.

### Changed

- **The calendar is free, the kit is paid.** The three feeds are given away and
  are not sold anywhere; the printable kit lists on Etsy at $12.99. A previous
  session had built the printable as the free download, so the buy slot, the
  section labels, the README and the listing copy all move with it.
- **Every em dash is gone**, 162 of them, from everything generated. Not a find
  and replace: a comma would have left splices wherever a dash joined two
  clauses, so short asides took commas, independent clauses took full stops, and
  definitions took colons.
- **British spellings and vocabulary corrected to American**, 31 in all. The
  product claims local expertise, and a reader in Gulfport being told to go
  under the house with a torch and clear the autumn leaves undercuts that.
- `SEQUENCE` goes to 1. Every event description now carries a link to its guide,
  so this is the first release that changes what subscribers see.

### Fixed

- The Watch List table and the "watch out" callout shared a CSS class name, so
  the table inherited a red left border it was never meant to have.
- A stray space before a period in the Watch List footnote, left by the em dash
  pass where a dash spanned two Python string literals.
- Listing images rendered at actual size in the corner of an oversized canvas.
  The Chrome window has to match the sheet exactly and resolution has to come
  from the device scale factor.

### Notes

- The kit and its HTML are gitignored. This repo is public, and committing the
  PDF would publish the paid product as a free download.
- `SHOP_URL` is still empty. The listing has to exist before the button can
  point anywhere.

## [1.2.0], 2026-08-13

The printable edition. The free download the shop will lead with.

### Added

- **`build_pdf.py`**, which builds the 20-page US Letter PDF: cover, how it
  works, the Gulf Coast year, your first month, the twelve months, the Big
  Ticket Watch List, how to date what you own, the phone calendars, and the
  license. The twelve months come from the same `TASKS` list as the `.ics`
  feeds, so the print edition and the digital one cannot drift apart and say
  different things. The rest comes from `product_content.py`. The built PDF and
  its images are gitignored as build artifacts, a second to regenerate, and
  not served from `docs/`, so committing them would put binaries in the repo
  that nothing reads.
- **Listing images**, rendered from the real pages so a preview cannot show
  something the file does not contain. The first one is composed at 4:3, since
  Etsy crops the search thumbnail to 4:3 and would slice the title off a
  portrait page.
- **`product/etsy-listing.md`**. The listing copy, tags, the reasoning for
  listing it free, and what to do after it goes live.
- Each month task now carries a tick box and a line for the date it was done.
  That is what makes an undated calendar worth keeping rather than reprinting.

### Changed

- The buy slot on the landing page becomes **"Download it free on Etsy"** when
  `SHOP_URL` is set, rather than a buy button. The calendar is the free front
  door; the kit is what will be for sale.

### Fixed

- The seasons diagram on the landing page drew hurricane season running
  through **December**. Six columns, not seven. It now agrees with its own
  caption and with the 183-day figure above it.

### Notes

- The three `.ics` files are byte-identical to 1.1.0, so no `SEQUENCE` bump.
- `SHOP_URL` is still empty. The listing has to exist before the button can
  point anywhere, and an empty shop reads as abandoned.

## [1.1.0], 2026-08-13

Guides, a waitlist, and the move to a real domain.

### Added

- **How-to guides page** at `/guides/`, with a stable anchor for every one of
  the 36 tasks. Calendar events will link here rather than straight to YouTube,
  so a dead video is fixed in one place and the visitor lands on this site
  instead of being handed to Google. Curated links live in `GUIDES` in
  `build_calendars.py`; tasks without one get no link at all, so it can be
  filled in gradually.
- **`check_links.py`**, which finds curated videos that have gone dead. It asks
  YouTube's oEmbed endpoint rather than checking HTTP status, because a deleted
  or private video still serves a healthy page that happens to say "Video
  unavailable". The failure a status check sails straight past.
- **Waitlist for the complete edition**, posting to MailerLite from a native
  form with no third-party code on the page. It sits in the buy slot, so
  setting `SHOP_URL` later replaces it with the buy button.

### Changed

- **Moved to <https://gulfcoasthomemaintenance.com>** with HTTPS enforced. The
  `viqeaux.github.io` address redirects, so existing subscriptions and anything
  already written down keep working untouched.
- The palette moved to `docs/theme.css`, shared by both pages, so the two
  cannot drift apart.

### Notes

- The three `.ics` files are byte-identical to 1.0.0. `GUIDES` is still empty,
  so no event carries a guide link yet, and no `SEQUENCE` bump was needed. The
  first curated video is the change that will require one.
- Still unverified on real hardware: the Apple `webcal://` handoff and Android
  link interception.

## [1.0.0], 2026-08-13

First public release, at `viqeaux.github.io/gulf-coast-home-maintenance`.

### Calendar feeds

- Three subscribe-able `.ics` feeds. Must Do, Should Do, Going Above, with
  twelve all-day events each, recurring yearly with no end date so they match
  the undated print edition.
- Anchored to the 1st of each month, with two deliberate exceptions: **May 1**,
  which leaves room for the 30-day flood insurance waiting period before the
  June 1 season opens, and **November 30**, the season close.
- Every event carries the task, the reason it matters, and the disclaimer.
- Calendar names lead with the tier, because sidebars truncate and the tier is
  the only thing distinguishing the three feeds.
- Tier colors declared for clients that honor them. Google assigns its own
  per subscriber and ignores the file, which is why the name has to carry it.

### Landing page

- Field-guide design: a diagram of the Gulf Coast year showing the hurricane,
  heat, termite and freeze seasons against the May 1 insurance deadline; the
  Big Ticket Watch List as a lifespan chart; a live oak hero.
- Sections alternate between the paper and deep grounds.
- Four ways to subscribe per tier, covering Google and Android, Apple and
  Outlook desktop, direct download, and paste-a-URL clients.
- Detects when it is not on a public HTTPS origin and explains why subscribing
  cannot work there, instead of rendering a button that silently does nothing.
- Android visitors get the route that does not depend on the OS handing the
  link to a browser rather than to the Google Calendar app.

### Build

- All task content lives in one editable list in `build_calendars.py`, which
  handles RFC 5545 escaping and 75-octet folding.
- `optimize_images.py` resizes the photographic master into the served JPEGs.
- `.gitattributes` pins the `.ics` files against line-ending conversion, which
  would otherwise publish a malformed feed from a Windows checkout.

### Known and unverified

- The Apple `webcal://` handoff and the Android link-interception behavior are
  reasoned about but have never been observed on real hardware.
- The Etsy link is not set. `SHOP_URL` in `docs/index.html` is empty, so the
  purchase slot reads "Coming soon".

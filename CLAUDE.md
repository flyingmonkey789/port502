# Port 502 — site guide

Port 502 publishes open research on the security of operational technology (OT).
This repo is the public website at **https://port502.com**, served by GitHub Pages
from `main` / root. Plain static HTML: no framework, no build step.

Owner: Kamden Schewitz. Keep responses condensed. When refining copy, give the
copy options only, without commentary.

## Structure

| Path | Page |
|---|---|
| `index.html` | Home |
| `feed/index.html` | OT security news (nav label: "Live Feed") |
| `weekly/index.html` | OT Security Weekly Recap, newest week (nav label: "Recap"); past weeks in `weekly/YYYY-MM-DD/` |
| `research/index.html` | Research index (H1: "OT Security Reports") |
| `research/open-weight-ai/index.html` | Report: Open-Weight AI Models in Critical Infrastructure |
| `research/ot-security-skills-2026/index.html` | Report: OT Security Job Market Analysis Q4 2026 (charts built in HTML/CSS) |
| `research/ot-security-capital-ma-2026/index.html` | Report: 2026 OT Security Capital & M&A Analysis (built by a script; tables stack on phones) |
| `research/cisa-ics-fix-availability/index.html` | Report: Fix Availability in CISA ICS Advisories |
| `assets/` | Images (report covers) |
| `CNAME` | `port502.com` — do not remove |
| `sitemap.xml`, `robots.txt` | Sitemap for search engines; robots.txt points to it |
| `llms.txt` | Site summary for AI tools |
| `favicon.ico`, `assets/icons/` | Favicon (navy square, white "502") and Apple touch icon; link tags go in every page head |

- Each page is one self-contained HTML file with its own `<style>` and `<script>`.
  Shared styles are duplicated per page; when changing a shared element (nav,
  footer, subscribe, buttons), update every page.
- **Links are relative** (`./`, `../`, `../../`) so the site works on the custom
  domain and on github.io. Never use absolute site URLs for internal links.
- Pages with a cover use `.feat-img` with `background-image:url("<relative>/assets/...")`.

## Design rules

The look is minimal, single-column, editorial. Follow these unless asked otherwise.

- **Layout:** every page is `max-width:1100px`, side padding 24px (20px on phones). Running
  text stays narrower (descriptions ~640–720px, report article column 704px). Breakpoints:
  `960px` (sidebars drop below or hide), `520px` and `440px`. No horizontal page scroll at 320px+.
  - Home: featured report as a side-by-side card, the other reports as 3 cards across.
  - Research index: Published in 2 columns, In progress 4 across (2 under 960px, list on phones).
  - Reports: article (left) + sticky Contents rail (280px, right). Under 960px the rail hides and
    an inline copy of Contents (`.toc-inline`) shows above the article; keep both in sync.
    "More research" is 3 cards across (rows on phones).
- **Corners: square everywhere.** Each page ends its CSS with
  `*,*::before,*::after{border-radius:0 !important}`. Keep it.
- **Color:** black, white and grays only.
  `--text:#000` `--ink:#262626` `--muted:#525252` `--subtle:#737373`
  `--line:#E5E5E5` `--fill:#F2F2F2` `--surface:#FAFAFA`.
  No colored category pills or accent colors. (Report cover art may be in color.)
- **Brand palette (covers, charts, share images, social graphics):**
  ink `#0B1F3A`, signal red `#D7263D`, white `#FFFFFF`, sky `#9CC3E6`.
  Charts: main series `--c1:#0B1F3A`, highlight `--acc:#D7263D`, everything else
  `--mut:#B9CCE0`, light fill `--c1t:#E6EFF8`.
- **Report covers:** big-number style: only a headline stat and a one-line label (no eyebrow,
  source line or accent bar), 2000×1125 JPG in `assets/covers/<slug>.jpg`. The share image
  uses the same design at 2400×1260.
  Backgrounds rotate in publish order: ink → white → signal red → sky → ink…
  (CISA = ink, Capital = white, Job market = red, Open-weight = sky; the next report is ink).
- **Type:** display font `--display` ("SF Pro Rounded", system fallback) for
  H1s, card titles and section titles; `--sans` (Inter/system) for body;
  `--mono` only for small metadata (chapter numbers, counts, CVSS, sources).
  Weights 400–600 only.
- **Stat suffixes:** every stat shows its suffix (K, M, B, %, decimals, fractions) at the same size as the
  number, e.g. "$30K", "65%", "$7.75B". Never shrink or superscript the unit, on the site, covers,
  share images or social graphics.
- **H1:** `clamp(30px,5vw,40px)`, weight 500, line-height 1.12,
  letter-spacing −0.01em. All page H1s must match exactly.
- **Section labels (h2):** small, gray, sentence case (e.g. "Research").
- **Buttons:** primary = black fill, white text; secondary = light gray fill or
  1px outline. On hover a white/outline button turns **black with white text**;
  never dark text on a dark background. Watch the global `button:hover` rule.
- **Spacing:** sections are ~64px apart; related items inside a block use even
  gaps (e.g. heading → field → note at 16px). Left edges align exactly.
- **Nav (top bar, every page):** "Port 502 Research" left; right: Recap, Live Feed,
  Research, and a black **Subscribe** button that opens a centered modal.
  The current page link gets `aria-current="page"`. Under 640px the text links
  hide and a square menu button (`#menuBtn`) opens an accordion (`#mnav`) with
  Home, Recap, Live Feed, Research. Update the menu on every page (and
  `weekly/_template.html`) when adding pages.
- **Footer:** "© 2026 Port 502" left; Research, News, LinkedIn, Contact right
  (Contact is a `<button>` styled exactly like the footer links). Contact opens a modal form (`#contactModal`).
- Keep things simple: Kamden prefers fewer elements, plain copy, no busy meta lines.

## Home page (top to bottom)

Layout follows the Ollama design system (spacing, type scale, structure) but keeps Port 502's
colors and square corners, and everything is left-aligned. 88px between sections.

Hero: text left, data tiles right (stacked under 1100px; tiles hidden at 600px and below).
H1 "Open research on the security <br>of operational technology." (break hidden on phones) →
description "Port 502 helps the people who protect, build, and fund critical infrastructure
stay ahead of what's next." → email signup (bordered input + separate black Subscribe button;
Formspree source "home / hero") → text links "Read the research" / "Read the news →".
Data tiles (`.oh-viz`), each linking to its report, figures from published reports only:
white line chart "CISA ICS advisories with a fix for every product" (82% → 65%, 50% baseline),
signal-red "4% of OT security job postings are entry level", sky "$150M largest disclosed
funding round of 2026" (keep tile labels to two lines).
H2s in order: Weekly Intelligence, Research, Insights, About, News, Start Reading.
"Weekly Intelligence" (`#recap`, between `<!--intel-->` markers, rewritten by `scripts/build_recap.py`
each Friday): date range, "Read the full recap →", then two equal-height boxes:
"This week in numbers" (bars by category) and "The week in brief" (three sentences numbered 01–03 in the
display font, red; each exactly two lines on desktop; from `brief` in `weekly/picks.json`, falling back to
the top three summaries). Then "Research" (featured card side by side, other reports 3 across with a
two-line gray preview under each title) → "Insights" (`#insights`, "All research →"): stat reel of 3
bordered cards (2 on phones; big navy number with its unit (K, M, B, %) at full size, two-line label, short report name), each linking to its report.
16 stats (4 per report) live in the `var S=[...]` array in the page script; it starts from a random set
(no two from the same report) and swaps one card every 20s, paused on hover and for reduced motion.
Only use findings that are in a published report → sources section (`#engine`, no heading yet): 4 rows of 4
data-source boxes spread full width with a line between each pair (stagger comes from label lengths),
all 42px tall with navy pins on each side. White boxes have a line icon; gray boxes (`.eng-s`) glow light
sky in turn on a 7s CSS loop (staggered `animation-delay`), Conference Talks glows red (`.hot`). No script.
Phones show the first two boxes of each row. Sources: Advisories, Frameworks, Threat Feeds, Incident Reports /
Forums, Social Media, Surveys, Conference Talks / Funding Data, Vendor Strategy, Earnings Calls,
Patent Filings / Job Boards, Public Filings, RFI, Government Contract → "About" → "News" (`#news`): the 3 newest
OT Wire stories in three columns split by thin lines (bold title clamped to 3 lines, date + gray
category tag), heading row with "Open the feed →"; every story links to `feed/`, not the source.
It ships with a snapshot and refreshes from the live feed on load, every 5 minutes and on tab
return; stacks under 860px → "Start Reading" → footer.

## News feed (`feed/`)

- Data comes from the OT Wire pipeline in **flyingmonkey789/ot-news-wire**
  (hourly GitHub Action → `docs/feed.json`).
- The page embeds a snapshot, then fetches live data from
  `https://otnewswire.com/feed.json`, falling back to
  `https://raw.githubusercontent.com/flyingmonkey789/ot-news-wire/main/docs/feed.json`.
- Item fields: `url, published, category, source, sector, title, summary, image`.
  Categories come from the data (currently Incidents, Policy, Technology,
  Research, Advisory). Filter chips are built from the data: one full-width row
  on desktop, an even 3-column grid at 600px and below (2 columns at 360px and below). No
  horizontal scrolling and no lone chip on its own line.
- Layout: filters span the card column and search sits over the sidebar; the 12 newest stories as cards in two
  columns (16:9 image, category + sector tags, title, 3-line summary, bold full date + source),
  with a non-scrolling "More stories" sidebar listing the next 19 (date, title, source). A
  full-width "Load more stories" button adds 12 cards at a time. One column under 960px for the sidebar,
  one card column at 600px and below.
- Images: the pipeline stores each story's `og:image` as `image` (cached per story; `images` /
  `image_lookups_per_run` in its `config.yaml`). Stories without one get a navy tile showing
  the source (sky) and category (white). Images load from the publishers' sites.
- "Take it with you" uses the RSS feed `https://otnewswire.com/feed.xml`.
- "How it works" modal: Aggregate Agent, Correlation Agent, Publishing Agent.
  Do not mention "502 Engine" on this page.

## Weekly Recap (`weekly/`)

- Built by `scripts/build_recap.py` from the OT Wire feed. Weeks run Friday–Thursday; the
  GitHub Action `.github/workflows/weekly-recap.yml` builds the week just ended every Friday at 14:17 UTC
  (9:17 am ET) and commits it. Run it by hand from the Actions tab ("Run workflow", optional week).
- Output: `weekly/<friday>/index.html` (permanent) and `weekly/index.html` (newest week), both
  rendered from `weekly/_template.html` (`{{R}}` = relative root). Adds the week to `sitemap.xml`.
  Edit the template, not the generated pages.
- Page: H1 "OT Security Weekly Recap", dek "Making sense of the week's most important OT security
  developments.", date range + stories tracked → "Top three this week" (numbered 01–03) → one H2 per
  category (Incidents, Research, Policy, Technology, Advisory), max 5 stories each, no counts, with
  "See all in the Live Feed →" when trimmed → "From Port 502" (newest report on the research index)
  → subscribe. Right rail: "This week in numbers" (bars by category, Incidents red) then "Past recaps"
  (every other week, newest first; rewritten on all recap pages each build between `<!--past-->` markers).
  Archive starts with Oct 23–29, 2026 (the feed has no earlier weeks).
- Ranking: impact words, primary sources and named sectors score higher; near-duplicate titles
  of the same event are skipped. Overrides in `weekly/picks.json` keyed by the week's first Friday:
  `top` (three urls, in order) and `exclude` (urls to drop, e.g. other coverage of a top story).
  To change a week: edit picks.json, then run the workflow for that week.

## Research

- `research/index.html`: filter chips (All, Risk, Response, Investment),
  "Published" card(s), "In progress" grid (2 columns; compact list on phones).
  In-progress art: flat brand-color tiles with a faint dot grid (`.b-ink`, `.b-white`, `.b-red`,
  `.b-sky`, in cover rotation order) and the area tag; no gradients or extra labels.
  Keep in-progress titles ~22–27 characters and descriptions ~89–90 characters
  so each card wraps to the same number of lines.
- **Adding a report:**
  1. Copy `research/open-weight-ai/` to `research/<slug>/`, replace content.
  2. Make the big-number cover (next color in the rotation) and save it to `assets/covers/<slug>.jpg`.
  3. Move the topic from "In progress" to "Published" on `research/index.html`.
  4. Update the "Research" featured card on `index.html`.
  5. In the report, set `CANONICAL` in the "Summarize with AI" script to
     `https://port502.com/research/<slug>/`.
  6. Add the report's URL to `sitemap.xml` (with today's `lastmod`) and a line to `llms.txt`.
  7. Add a share image to `assets/og/og-<slug>.jpg` (2400×1260, rendered at 2x) (white left half with title,
     cover on the right) and the `og:`/`twitter:` tags in the page head, copied from another report.
  8. Use the title format `<Report title> | Port 502` for `<title>`, `og:title` and `twitter:title`.
  9. Copy the `application/ld+json` block (Article + breadcrumbs) from another report into the
     head and update headline, description, url, image and dates.
  10. Update the "More research" list at the bottom of every report: each report links to the
     three most recent other reports (cover thumbnail, date, title).
- Report layout: breadcrumb, title + subtitle, description, meta line,
  "Summarize with AI" (Claude / ChatGPT / Copilot), cover, collapsible Contents,
  numbered sections, stat boxes, takeaways, controls list, source tags.

## Copy and claims

- Home About section: plain "About" heading + three gray paragraphs (`.os-p`, 820px so the last paragraph is two lines, `text-wrap:pretty`), nothing else:
  "Port 502 Research is an independent research publication exploring the developments, threats,
  and trends shaping the operational technology security landscape." / "Powered by the Port 502
  Engine, an OT-specific context and retrieval engine, we draw on hundreds of sources across the web
  to connect information and surface insights across industrial cybersecurity, emerging threats,
  market intelligence, and industry developments." / "By bringing together information from across
  the OT security ecosystem, Port 502 Research gives readers a broader perspective on the
  technologies, organizations, risks, and developments shaping the industry."
- Only state numbers that can be backed up. Cite sources for every statistic.
- Don't reuse real company logos or trademarked marks in artwork.

## Open items

- Subscribe forms post to Formspree (`https://formspree.io/f/maejnrgr`) via fetch, with a hidden
  `source` field ("<page> / section|popup") and a `_gotcha` honeypot. Beehiiv may replace this later.
- Contact form (`#contactForm`, every page) posts to Formspree (`https://formspree.io/f/xyejzrrz`)
  via fetch, with a hidden `source` field (page name) and a `_gotcha` honeypot.
- Report "Download PDF" button was removed until a PDF exists.
- Readiness assessment page exists outside this repo; not yet added.

## Analytics

- Cloudflare Web Analytics: one beacon script before `</body>` on every page (token
  `e6fac18c877b445e9441591702596c9d`). Add it to every new page.

## Checks before committing

- Open each changed page at 1280px and 390px; no console errors, no horizontal
  scroll, no broken relative links or images.
- Commit to `main`; Pages redeploys automatically.

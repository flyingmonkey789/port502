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
| `feed/index.html` | Redirect to the homepage (the News page was removed Dec 30, 2026) |
| `weekly/index.html` | OT Security Weekly Recap, newest week (not linked from the homepage); past weeks in `weekly/YYYY-MM-DD/` |
| `research/index.html` | Redirect to the homepage research list (`../#research`); the Research index page was removed Dec 30, 2026 |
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
  - Reports (case-study layout): "← All research" back link, centered header (category pill, H1, dek,
    4-cell meta grid: Category / Published / Read time / Data, centered "Summarize with AI"), wide cover,
    then one centered 660px column: Contents card (`.toc-inline`), body, chart cards, takeaway cards,
    source pills. No side rail. "More research" is 3 rounded cards across; subscribe is a rounded gray panel.
    Styles are the "report redesign (case-study style)" block at the end of each report's last `<style>`.
- **Corners:** square everywhere except images, buttons and the report pages' cards/panels. Each page ends its CSS with
  `*,*::before,*::after{border-radius:0 !important}`, then a "rounded images + pill buttons" block that
  rounds images (hero photo and report covers 14px; cover thumbnails 8px) and makes buttons pills (999px).
  Keep both, in that order, on every page and `weekly/_template.html`.
- **Color:** black, white and grays only.
  `--text:#000` `--ink:#262626` `--muted:#525252` `--subtle:#737373`
  `--line:#E5E5E5` `--fill:#F2F2F2` `--surface:#FAFAFA`.
  No colored category pills or accent colors. (Report cover art may be in color.)
- **Image palette (covers, share images, social graphics):** Deep Forest `#0B332C`, Electric Mint
  `#4FE8A8`, Midnight Blue `#0B1D3A` (white for text). Covers: forest bg with mint number and near-white
  label; mint bg with forest number and label; midnight bg with white number and pale-mint label.
  (The older navy/red/sky palette, ink `#0B1F3A`, red `#D7263D`, sky `#9CC3E6`, is still used by the
  charts inside the reports.)
- **Report covers:** big-number style: only a headline stat and a one-line label (no eyebrow,
  source line or accent bar), 2000×1125 JPG in `assets/covers/<slug>.jpg`. The share image
  uses the same design at 2400×1260.
  Backgrounds rotate in publish order: forest → mint → midnight → forest…
  (CISA = forest, Capital = mint, Job market = midnight, Open-weight = forest; the next report is mint).
  Covers are rendered from `/home/claude/covers/big4.html` (themes `f1` forest, `f2` mint, `f3` midnight).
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
- **Buttons:** pill-shaped. Primary = dark green `#0B332C` with white text (hover `#14493F`): nav
  Subscribe, "Read the latest", every submit button. Secondary = white with a 1px `--line` border and
  black text (hover: `--fill` gray): hero Subscribe, the "Summarize with AI" buttons. The dark green is
  the only colored UI element; everything else stays black, white and gray.
- **Spacing:** sections are ~64px apart; related items inside a block use even
  gaps (e.g. heading → field → note at 16px). Left edges align exactly.
- **Nav (top bar, every page, identical to the homepage):** "Port 502 Research" left (18px display),
  links home; right: only the black **Subscribe** button (opens the centered modal). The bar sits 24px
  from the top (`.top{padding:24px 0}`, `.wrap{padding-top:0}`). The menu button and `#mnav` markup
  remain but are hidden on every page (`.menu-btn,.mnav{display:none !important}`). The shared nav CSS
  is the "nav: mirrors the homepage exactly" block at the end of each page's last `<style>`; keep it in
  sync on every page (and `weekly/_template.html`).
- **Footer:** "© 2026 Port 502" left; LinkedIn, Contact right
  (Contact is a `<button>` styled exactly like the footer links). Contact opens a modal form (`#contactModal`).
- Keep things simple: Kamden prefers fewer elements, plain copy, no busy meta lines.

## Home page (top to bottom)

H1 matches every other page; the rest of the page uses deliberately smaller sizes.

- Hero: text left (H1 "Open research on the security of operational technology.", dek, black
  "Read the latest" (`#readLatest`, the page script points it at the first report in the research list,
  so it always opens the newest report) + outlined "Subscribe" button (`#heroSub`, opens the subscribe
  modal), then "Published by Kamden Schewitz" linking to https://kamden.io). Right: photo `.h-img` (`assets/hero/powerline.jpg`, transmission tower
  on a green hill under blue sky), square corners, `object-fit:cover`, stretched to the exact height of
  the text column (top of H1 to bottom of byline; `contain:size;aspect-ratio:auto` keeps the photo from
  setting the row height). Under 960px it drops below the text at 16:10; hidden at 640px and below.
- "Research" (`#research`): every published report, newest first, as list rows (date left, title +
  two-line summary, cover thumbnail right, thin dividers). Each row is `<a data-report href="research/<slug>/">`.
  The first row is the newest report: "Read the latest" and the recap's "From Port 502" both read it.
- About: two gray paragraphs.
- The homepage does not show or link to the Weekly Recap (removed Dec 30, 2026); `build_recap.py` finds
  no `<!--recap-->` markers there and leaves the homepage alone.
- Footer: © 2026 Port 502; LinkedIn, Contact (modal). Subscribe and Contact modals, Cloudflare beacon.

## News feed

- The News page (`feed/`) was removed; `feed/index.html` redirects home. Stories still come from the
  OT Wire pipeline in **flyingmonkey789/ot-news-wire** (`https://otnewswire.com/feed.json`, fallback
  raw GitHub `docs/feed.json`; RSS `https://otnewswire.com/feed.xml`), which feeds the Weekly Recap.

## Weekly Recap (`weekly/`)

- Built by `scripts/build_recap.py` from the OT Wire feed. Weeks run Friday–Thursday; the
  GitHub Action `.github/workflows/weekly-recap.yml` builds the week just ended every Friday at 14:17 UTC
  (9:17 am ET) and commits it. Run it by hand from the Actions tab ("Run workflow", optional week).
- Output: `weekly/<friday>/index.html` (permanent) and `weekly/index.html` (newest week), both
  rendered from `weekly/_template.html` (`{{R}}` = relative root). Adds the week to `sitemap.xml`.
  Edit the template, not the generated pages.
- Page: H1 "OT Security Weekly Recap", dek "Making sense of the week's most important OT security
  developments.", date range + stories tracked → "Top three this week" (numbered 01–03) → one H2 per
  category (Incidents, Research, Policy, Technology, Advisory), max 5 stories each, no counts → "From Port 502" (newest report: first row of the homepage research list)
  → subscribe. Right rail: "This week in numbers" (bars by category, Incidents red) then "Past recaps"
  (every other week, newest first; rewritten on all recap pages each build between `<!--past-->` markers).
  Archive starts with Oct 23–29, 2026 (the feed has no earlier weeks).
- Ranking: impact words, primary sources and named sectors score higher; near-duplicate titles
  of the same event are skipped. Overrides in `weekly/picks.json` keyed by the week's first Friday:
  `top` (three urls, in order) and `exclude` (urls to drop, e.g. other coverage of a top story).
  To change a week: edit picks.json, then run the workflow for that week.

## Research

- **Adding a report:**
  1. Copy `research/open-weight-ai/` to `research/<slug>/`, replace content.
  2. Make the big-number cover (next color in the rotation) and save it to `assets/covers/<slug>.jpg`.
  3. Add a row for it at the top of the homepage research list (`#research` in `index.html`):
     date, title, two-line summary, cover thumbnail. The first row is treated as the newest report.
  4. (Reports' breadcrumb "Research" links to `../../#research`.)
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

#!/usr/bin/env python3
"""Build the OT Security Weekly Recap from the OT Wire feed.

Weeks run Friday to Thursday and publish Friday morning. By default this builds the most
recent finished week. Writes weekly/<friday>/index.html, refreshes weekly/index.html (latest week) and adds the
week to sitemap.xml.

    python3 scripts/build_recap.py                 # last finished week
    python3 scripts/build_recap.py --week 2026-12-04
    python3 scripts/build_recap.py --feed path/to/feed.json

Editorial overrides live in weekly/picks.json, keyed by the week's first Friday:
    {"2026-12-04": {"top": [url, url, url], "exclude": [url, ...]}}
"top" fixes the top three (in order); "exclude" drops stories (e.g. duplicates of a top story).
"""
from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import re
import urllib.request
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WEEKLY = ROOT / "weekly"
SITE = "https://port502.com"
FEEDS = [
    "https://otnewswire.com/feed.json",
    "https://raw.githubusercontent.com/flyingmonkey789/ot-news-wire/main/docs/feed.json",
]
CATEGORIES = ["Incidents", "Research", "Policy", "Technology", "Advisory"]
PER_CATEGORY = 5

# Ranking signals: primary or specialist sources, and words that signal real-world impact.
PRIMARY = {
    "cisa", "dragos", "kaspersky ics cert", "reuters", "bleepingcomputer", "utility dive",
    "industrial cyber", "securityweek", "the record", "mandiant", "claroty", "nozomi networks",
    "cpo magazine", "executivegov", "sans", "fbi", "nsa", "ncsc",
}
IMPACT = [
    "halt", "shut", "offline", "disrupt", "restart", "resum", "breach", "exposed", "compromis",
    "ransomware", "ban", "enforce", "takes effect", "mandate", "malware", "targets", "warn",
    "exploit", "zero-day", "outage",
]
STOP = set("a an and the of to in on for with by at from as is are was were after its it this that how what new".split())
E = html.escape


def load_feed(path: str | None) -> list[dict]:
    if path:
        return json.loads(Path(path).read_text())
    for url in FEEDS:
        try:
            with urllib.request.urlopen(url, timeout=30) as r:
                data = json.loads(r.read())
            if isinstance(data, list) and data:
                return data
        except Exception as ex:  # noqa: BLE001
            print(f"feed fetch failed: {url}: {ex}")
    raise SystemExit("could not load the feed")


def last_finished_friday(today: dt.date) -> dt.date:
    """First day of the most recent Friday–Thursday week that ended before today."""
    end = today - dt.timedelta(days=(today.weekday() - 3) % 7 or 7)  # last Thursday before today
    return end - dt.timedelta(days=6)


def week_label(mon: dt.date) -> str:
    sun = mon + dt.timedelta(days=6)
    if mon.month == sun.month:
        return f"{mon:%B} {mon.day}–{sun.day}, {sun.year}"
    if mon.year == sun.year:
        return f"{mon:%B} {mon.day} – {sun:%B} {sun.day}, {sun.year}"
    return f"{mon:%B} {mon.day}, {mon.year} – {sun:%B} {sun.day}, {sun.year}"


def short_label(mon: dt.date) -> str:
    sun = mon + dt.timedelta(days=6)
    if mon.month == sun.month:
        return f"{mon:%b} {mon.day} – {sun.day}, {sun.year}"
    return f"{mon:%b} {mon.day} – {sun:%b} {sun.day}, {sun.year}"


def tokens(s: str) -> set[str]:
    return {w for w in re.findall(r"[a-z0-9]+", s.lower()) if w not in STOP and len(w) > 2}


def same_event(a: dict, b: dict) -> bool:
    ta, tb = tokens(a["title"]), tokens(b["title"])
    if not ta or not tb:
        return False
    return len(ta & tb) / min(len(ta), len(tb)) >= 0.5


def score(i: dict) -> tuple:
    text = (i.get("title", "") + " " + i.get("summary", "")).lower()
    s = sum(2 for k in IMPACT if k in text)
    s += 3 if i.get("source", "").lower() in PRIMARY else 0
    s += 1 if i.get("sector") and i["sector"] != "Cross-sector" else 0
    s += 2 if i.get("category") in ("Incidents", "Advisory") else 0
    return (s, i.get("published", ""))


def pick(items: list[dict], n: int, taken: list[dict]) -> list[dict]:
    out: list[dict] = []
    for i in sorted(items, key=score, reverse=True):
        if any(same_event(i, t) for t in taken + out):
            continue
        out.append(i)
        if len(out) == n:
            break
    return out


def day(i: dict) -> str:
    d = dt.date.fromisoformat(i["published"][:10])
    return f"{d:%b} {d.day}"


def tags(i: dict, with_category: bool) -> str:
    t = f'<span class="wk-tag">{E(i["category"])}</span>' if with_category else ""
    if i.get("sector") and i["sector"] != "Cross-sector":
        t += f'<span class="wk-tag">{E(i["sector"])}</span>'
    return t


def story(i: dict, with_category: bool = False) -> str:
    return (f'<li><a href="{E(i["url"])}" target="_blank" rel="noopener">'
            f'<span class="wk-rt">{E(i["title"])}</span><span class="wk-rs">{E(i.get("summary", ""))}</span>'
            f'<span class="wk-rm"><time>{day(i)}</time><span>{E(i.get("source", ""))}</span>{tags(i, with_category)}</span></a></li>')


def latest_research() -> dict | None:
    """First published report on research/index.html."""
    s = (ROOT / "research/index.html").read_text()
    m = re.search(r'<a class="feat" href="\.\./research/([^/"]+)/".*?<span class="feat-t">(.*?)</span>\s*<span class="feat-d">(.*?)</span>', s, re.S)
    if not m:
        return None
    return {"slug": m.group(1), "title": m.group(2).strip(), "desc": m.group(3).strip()}


def build(feed: list[dict], mon: dt.date) -> None:
    sun = mon + dt.timedelta(days=6)
    key = mon.isoformat()
    picks = {}
    pf = WEEKLY / "picks.json"
    if pf.exists():
        picks = json.loads(pf.read_text()).get(key, {})
    exclude = set(picks.get("exclude", []))
    week_all = [i for i in feed if mon.isoformat() <= i.get("published", "")[:10] <= sun.isoformat()
                and i.get("category") in CATEGORIES]
    if not week_all:
        raise SystemExit(f"no stories for week of {key}")
    counts = Counter(i["category"] for i in week_all)  # numbers reflect everything tracked
    wk = [i for i in week_all if i["url"] not in exclude]

    by_url = {i["url"]: i for i in wk}
    top = [by_url[u] for u in picks.get("top", []) if u in by_url][:3]
    if len(top) < 3:
        top += pick([i for i in wk if i not in top], 3 - len(top), top)

    R = "{{R}}"
    top_html = "".join(
        f'<li><a href="{E(i["url"])}" target="_blank" rel="noopener"><span class="wk-n">0{n}</span><span class="wk-tb">'
        f'<span class="wk-rt">{E(i["title"])}</span><span class="wk-rs">{E(i.get("summary", ""))}</span>'
        f'<span class="wk-rm"><time>{day(i)}</time><span>{E(i.get("source", ""))}</span>{tags(i, True)}</span></span></a></li>'
        for n, i in enumerate(top, 1))

    cats = ""
    for c in CATEGORIES:
        pool = [i for i in wk if i["category"] == c and i not in top]
        chosen = pick(pool, PER_CATEGORY, top)
        if not chosen:
            continue
        more = (f'<a class="wk-more" href="{R}feed/">See all in the Live Feed →</a>' if len(pool) > len(chosen) else "")
        cats += (f'    <section class="wk-sec">\n      <h2 class="wk-h">{c}</h2>\n'
                 f'      <ul class="wk-list">{"".join(story(i) for i in chosen)}</ul>{more}\n    </section>\n\n')

    mx = max(counts.values())
    bars = "".join(f'<li><span class="wk-bl">{c}</span><span class="wk-bt"><i style="width:{counts[c] / mx * 100:.0f}%"></i></span><b>{counts[c]}</b></li>'
                   for c in CATEGORIES if counts[c])

    past = week_keys(exclude=key)
    past_html = "    <!--past-->{{PAST}}<!--/past-->\n"
    rr = latest_research()
    research_html = ""
    if rr:
        research_html = (f'    <section class="wk-sec">\n      <h2 class="wk-h">From Port 502</h2>\n'
                         f'      <a class="wk-r" href="{R}research/{rr["slug"]}/"><span class="wk-rc" style="background-image:url(\'{R}assets/covers/{rr["slug"]}.jpg\')"></span>'
                         f'<span><span class="wk-rk">Latest research</span><span class="wk-rtt">{rr["title"]}</span><span class="wk-rd">{rr["desc"]}</span></span></a>\n    </section>\n')

    label = week_label(mon)
    body = f'''  <div class="wk-grid">
  <div class="wk-main">
    <p class="crumbs"><a href="{R}">Home</a> / <a href="{R}weekly/">Recap</a></p>
    <h1>OT Security Weekly Recap</h1>
    <p class="dek">Making sense of the week's most important OT security developments.</p>
    <p class="wk-meta"><b>{label}</b><span>{len(week_all)} stories tracked</span></p>

    <section class="wk-sec">
      <h2 class="wk-h">Top three this week</h2>
      <ol class="wk-top">{top_html}</ol>
    </section>

{cats}{research_html}  </div>
  <aside class="wk-rail">
    <div class="wk-box"><h2 class="wk-bh">This week in numbers</h2><ul class="wk-bars">{bars}</ul><p class="wk-note">Stories tracked by the Live Feed, by category.</p></div>
{past_html}  </aside>
  </div>
'''
    tpl = (WEEKLY / "_template.html").read_text()
    title = f"OT Security Weekly Recap: {label} | Port 502"
    desc = f"The most important OT security developments of {label}: the top three stories and the top five in incidents, research, policy, technology and advisories."

    def render(prefix: str, url: str) -> str:
        page = tpl.replace("{{BODY}}", body).replace("{{TITLE}}", E(title)).replace("{{DESC}}", E(desc)).replace("{{URL}}", url)
        return page.replace("{{R}}", prefix)

    (WEEKLY / key).mkdir(exist_ok=True)
    (WEEKLY / key / "index.html").write_text(render("../../", f"{SITE}/weekly/{key}/"))
    newest = max([key] + past)
    if key == newest:
        # The landing page is the newest week; its canonical points at the dated page.
        (WEEKLY / "index.html").write_text(render("../", f"{SITE}/weekly/{key}/"))
        update_home(label, len(week_all), counts, picks.get("brief") or [i.get("summary") or i["title"] for i in top])
    add_to_sitemap(f"{SITE}/weekly/{key}/", sun, "0.6")
    add_to_sitemap(f"{SITE}/weekly/", sun, "0.8", replace_lastmod=(key == newest))
    refresh_past()
    print(f"built weekly/{key}/ ({len(wk)} stories; top: {', '.join(i['title'][:40] for i in top)})")


def week_keys(exclude: str | None = None) -> list[str]:
    """Dated recap folders, newest first."""
    return sorted((p.name for p in WEEKLY.iterdir() if p.is_dir() and re.fullmatch(r"\d{4}-\d{2}-\d{2}", p.name)
                   and p.name != exclude), reverse=True)


def past_block(current: str, prefix: str) -> str:
    others = week_keys(exclude=current)
    if not others:
        return ""
    items = "".join(f'<li><a href="{prefix}weekly/{k}/">{short_label(dt.date.fromisoformat(k))}</a></li>' for k in others)
    return f'<div class="wk-box"><h2 class="wk-bh">Past recaps</h2><ul class="wk-past">{items}</ul></div>'


def refresh_past() -> None:
    """Rewrite the "Past recaps" list on every recap page so each links to all the others."""
    pages = [(WEEKLY / k / "index.html", k, "../../") for k in week_keys()]
    keys = week_keys()
    if keys:
        pages.append((WEEKLY / "index.html", keys[0], "../"))
    for path, k, prefix in pages:
        if not path.exists():
            continue
        s = path.read_text()
        s2 = re.sub(r"<!--past-->.*?<!--/past-->", lambda m: f"<!--past-->{past_block(k, prefix)}<!--/past-->", s, flags=re.S)
        if s2 != s:
            path.write_text(s2)


def update_home(label: str, total: int, counts: Counter, brief: list[str]) -> None:
    """Write the Weekly Intelligence block on the homepage (between <!--intel--> markers).
    The brief comes from picks.json "brief" (three sentences, two lines each on desktop);
    without one it falls back to the top three stories' summaries."""
    mx = max(counts.values())
    bars = "".join(f'<li><span>{c}</span><span class="hr-bt"><i style="width:{counts[c] / mx * 100:.0f}%"></i></span><b>{counts[c]}</b></li>'
                   for c in CATEGORIES if counts[c])
    items = "".join(f'<li><span class="hr-n">0{n}</span><span>{E(t)}</span></li>' for n, t in enumerate(brief[:3], 1))
    block = f'''<!--intel-->
  <section class="os hr" id="recap" aria-labelledby="hrH">
    <div class="hr-head"><h2 class="os-h" id="hrH">Weekly Intelligence</h2><a class="hn-all" href="weekly/">Read the full recap →</a></div>
    <p class="hr-sub"><b>{label}</b>{total} stories tracked</p>
    <div class="hrE"><div class="hr-box"><h3 class="hr-bh">This week in numbers</h3><ul class="hr-bars">{bars}</ul><p class="hr-note">Stories tracked by the Live Feed, by category.</p></div><div class="hr-box"><h3 class="hr-bh">The week in brief</h3><ol class="hr-br">{items}</ol></div></div>
  </section>
  <!--/intel-->'''
    home = ROOT / "index.html"
    s = home.read_text()
    home.write_text(re.sub(r"<!--intel-->.*?<!--/intel-->", lambda m: block, s, count=1, flags=re.S))


def add_to_sitemap(url: str, lastmod: dt.date, priority: str, replace_lastmod: bool = False) -> None:
    sm = ROOT / "sitemap.xml"
    s = sm.read_text()
    entry = f"  <url><loc>{url}</loc><lastmod>{lastmod.isoformat()}</lastmod><priority>{priority}</priority></url>\n"
    if f"<loc>{url}</loc>" in s:
        if replace_lastmod:
            s = re.sub(rf"(<loc>{re.escape(url)}</loc><lastmod>)[^<]*", rf"\g<1>{lastmod.isoformat()}", s)
    else:
        s = s.replace("</urlset>", entry + "</urlset>")
    sm.write_text(s)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--week", help="Friday that starts the week to build (YYYY-MM-DD)")
    ap.add_argument("--feed", help="local feed.json instead of fetching")
    a = ap.parse_args()
    mon = dt.date.fromisoformat(a.week) if a.week else last_finished_friday(dt.date.today())
    if mon.weekday() != 4:
        raise SystemExit("--week must be a Friday")
    build(load_feed(a.feed), mon)


if __name__ == "__main__":
    main()

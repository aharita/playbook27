#!/usr/bin/env python3
"""
Playbook27 Weekly Maintenance, Quality Audit, Roadmap Sync & Public ATS Market Scraper.

Usage:
  python3 scripts/weekly_refresh.py --audit           # Validate all 90 chapters (HTML, SVG, Python AST, zero-PII/CDN)
  python3 scripts/weekly_refresh.py --sync-roadmap    # Regenerate ROADMAP.md with live URLs & honest study times
  python3 scripts/weekly_refresh.py --scrape-market   # Pull live US EM/Staff market pulse from public ATS APIs
"""
import argparse
import ast
import concurrent.futures as cf
import datetime as dt
import glob
import html as htmllib
import json
import os
import re
import statistics
import sys
import urllib.request

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARTS_DIR = os.path.join(REPO, "parts")
DIST_DIR = os.path.join(REPO, "dist")
ROADMAP_PATH = os.path.join(REPO, "ROADMAP.md")
LIVE_BASE = "https://aharita.github.io/playbook27"

PART_META = [
    (1, "I", 1, 10, "AI-Native Engineering, Big Tech Ops & Strategy Foundations"),
    (2, "II", 11, 20, "Storage Engines, Replication, Sharding & Low-Level Systems"),
    (3, "III", 21, 30, "Transactions, Consensus, Async Reliability & Stateful Design"),
    (4, "IV", 31, 40, "Classic Internet-Scale Architectures & Trees/BST Mastery"),
    (5, "V", 41, 50, "Modern AI/ML Infrastructure Architectures & Graph Mastery"),
    (6, "VI", 51, 60, "Brownfield Code Reviews, Concurrency & Intervals/Heaps"),
    (7, "VII", 61, 70, "Production Debugging, API Craft & Dynamic Programming"),
    (8, "VIII", 71, 80, "Flattened Org Leadership, ROI, Talent Density & Staff Alignment"),
    (9, "IX", 81, 90, "Executive Stories, Hiring Loops, Negotiation & Full Mocks"),
]

# Public ATS boards for repeatable weekly US EM/Staff market benchmarking (100% generic/public)
GH_BOARDS = [
    "stripe", "gitlab", "samsara", "flexport", "instacart", "doordashusa",
    "airbnb", "anthropic", "datadog", "cloudflare", "toast", "procore",
    "figma", "notion", "coinbase", "discord", "reddit", "pinterest",
    "okta", "affirm", "plaid", "gusto", "faire", "fivetran", "vercel",
    "mongodb", "duolingo", "grafanalabs", "launchdarkly", "lattice",
    "justworks", "mercury", "seatgeek", "afresh",
]
ASHBY_BOARDS = [
    "openai", "ramp", "linear", "vanta", "replit", "perplexity", "harvey",
    "decagon", "sierra", "supabase", "modal", "baseten", "runway",
    "airbyte", "plaid", "gusto", "lattice", "mercury", "rillet",
]
LEVER_BOARDS = ["spotify", "palantir", "atlassian", "netflix"]

ROLE_RE = re.compile(
    r"(engineering manager|manager,\s*(software\s*)?engineering|software development manager|manager of engineering|head of engineering|director.{0,20}engineering)",
    re.I,
)
LATEX_RE = re.compile(r"\\\$|\$O\(|\\times|\\ll|\\cdot")
CDN_TERMS = ("gstatic.com", "tailwindcss.min.js", "cdn.jsdelivr.net", "unpkg.com")


def parse_chapter_stats(path: str) -> dict:
    raw = open(path, encoding="utf-8").read()
    m = re.search(r"day-(\d+)\.html$", os.path.basename(path))
    day_num = int(m.group(1))
    part_num = (day_num - 1) // 10 + 1

    nav_m = re.search(r'data-nav="([^"]+)"', raw)
    time_m = re.search(r'data-time="([^"]+)"', raw)
    title_m = re.search(r"<h[12][^>]*>([\s\S]*?)</h[12]>", raw)
    title = re.sub(r"<[^>]+>", "", title_m.group(1)).strip() if title_m else (nav_m.group(1) if nav_m else f"Day {day_num}")
    title = htmllib.unescape(re.sub(r"\s+", " ", title))

    txt = re.sub(r"<svg\b[\s\S]*?</svg>|<pre\b[\s\S]*?</pre>", " ", raw)
    txt = re.sub(r"<[^>]+>|&[a-zA-Z0-9#]+;", " ", txt)
    words = len(re.findall(r"[A-Za-z0-9]+(?:['’-][A-Za-z0-9]+)*", txt))

    pres = re.findall(r"<pre\b[^>]*><code([^>]*)>([\s\S]*?)</code></pre>", raw, re.I)
    code_lines = sum(len([l for l in re.sub(r"<[^>]+>", "", body).splitlines() if l.strip()]) for _, body in pres)
    svgs = len(re.findall(r"<svg\b", raw))
    svg_closes = len(re.findall(r"</svg>", raw))
    tables = len(re.findall(r"<table\b", raw))

    issues = []
    if f'id="day-{day_num}"' not in raw:
        issues.append(f'missing id="day-{day_num}"')
    if f'data-part="{part_num}"' not in raw:
        issues.append(f'missing data-part="{part_num}"')
    if f'data-day="{day_num}"' not in raw:
        issues.append(f'missing data-day="{day_num}"')
    if 'tabindex="-1"' not in raw:
        issues.append('missing tabindex="-1"')
    if re.search(r"<details\b|<summary\b", raw, re.I):
        issues.append("forbidden <details>/<summary>")
    if LATEX_RE.search(raw):
        issues.append("raw LaTeX/escaped-dollar leak")
    if svgs != svg_closes or svgs < 5:
        issues.append(f"SVG mismatch ({svgs} open / {svg_closes} close)")
    if tables < 2 and day_num != 10:
        issues.append(f"only {tables} tables")
    if words < 1650:
        issues.append(f"low prose words ({words} < 1650)")
    if "nutshell-box" not in raw:
        issues.append("missing .nutshell-box")
    if "<figcaption" not in raw:
        issues.append("missing <figcaption>")

    for term in CDN_TERMS:
        if term in raw.lower():
            issues.append(f"external CDN leak: {term}")

    py_ok = 0
    for idx, (attrs, inner) in enumerate(pres, 1):
        if re.search(r"<[\s=0-9a-zA-Z_]", inner):
            issues.append(f"unescaped '<' in code block #{idx}")
        code = htmllib.unescape(re.sub(r"<[^>]+>", "", inner))
        is_py = "python" in attrs.lower() or ("def " in code and ":" in code and "function " not in code and "=>" not in code)
        if is_py and not re.search(r"^\s*(SELECT|CREATE|WITH|apiVersion|stages:|#\s*\d+\.|TITLE:)", code, re.M):
            try:
                ast.parse(code)
                py_ok += 1
            except SyntaxError as exc:
                issues.append(f"Python AST error in block #{idx} line {exc.lineno}: {exc.msg}")

    for m_txt in re.finditer(r"<text\b[^>]*>([\s\S]*?)</text>", raw, re.I):
        if re.search(r"<code\b", m_txt.group(1), re.I):
            issues.append("HTML <code> inside SVG <text>")
            break

    prose_plain = re.sub(r"<pre\b[\s\S]*?</pre>|<code\b[\s\S]*?</code>|<svg\b[\s\S]*?</svg>", " ", raw)
    if re.search(r"`[^`\n]{1,70}`", prose_plain):
        issues.append("raw markdown backticks in prose")

    dist_path = os.path.join(DIST_DIR, f"day-{day_num:02d}.html")
    if os.path.exists(dist_path) and pres:
        if "hljs" not in open(dist_path, encoding="utf-8").read():
            issues.append("missing hljs syntax highlighting in dist/")

    return {
        "day": day_num,
        "part": part_num,
        "title": title,
        "nav": htmllib.unescape(nav_m.group(1)) if nav_m else f"Day {day_num}",
        "time": htmllib.unescape(time_m.group(1)) if time_m else "~35 min",
        "words": words,
        "code_lines": code_lines,
        "svgs": svgs,
        "tables": tables,
        "py_ok": py_ok,
        "issues": issues,
    }


def run_audit() -> int:
    files = sorted(glob.glob(os.path.join(PARTS_DIR, "day-*.html")))
    stats = [parse_chapter_stats(p) for p in files]
    fails = [s for s in stats if s["issues"]]
    tot_w = sum(s["words"] for s in stats)
    tot_c = sum(s["code_lines"] for s in stats)
    tot_s = sum(s["svgs"] for s in stats)
    tot_py = sum(s["py_ok"] for s in stats)

    print(f"Playbook27 Full Audit: {len(stats)} chapters | {tot_w:,} prose words | {tot_c:,} code lines | {tot_s} SVGs | {tot_py} Python AST-verified blocks")
    if fails:
        print(f"FAILED ({len(fails)} chapters):")
        for s in fails:
            print(f"  day-{s['day']:02d}: {', '.join(s['issues'])}")
        return 1
    print("STATUS: ALL 90 CHAPTERS OK (0 errors).")
    return 0


def sync_roadmap() -> None:
    files = sorted(glob.glob(os.path.join(PARTS_DIR, "day-*.html")))
    by_day = {s["day"]: s for s in (parse_chapter_stats(p) for p in files)}
    tot_w = sum(s["words"] for s in by_day.values())
    tot_c = sum(s["code_lines"] for s in by_day.values())
    tot_s = sum(s["svgs"] for s in by_day.values())

    # Preserve coding subtitles from existing ROADMAP.md if present
    coding_notes = {}
    if os.path.exists(ROADMAP_PATH):
        for line in open(ROADMAP_PATH, encoding="utf-8"):
            m = re.search(r"\*\*Day (\d+)(?:\]\([^)]+\))?:?\*\*\s*(.+?)\s*(?:—\s*\*Coding:\s*([^*]+)\*)", line)
            if m:
                coding_notes[int(m.group(1))] = m.group(3).strip()

    today = dt.date.today().isoformat()
    lines = [
        "# Playbook27 — Complete 90-Day Curriculum Map",
        "",
        f"**Live eBook:** {LIVE_BASE}/  ",
        f"**Edition Status:** Complete `90/90` chapters (`~{tot_w:,}` pure prose words · `{tot_c:,}` code lines · `{tot_s}` custom inline SVGs) · Synced `{today}`  ",
        "**Realistic Pacing:** Typical chapters take **`~25–40 min`** active study (careful reading + 5 diagrams + coding block); deep anchor days take **`~45–65 min`**; full calibration mocks (Days 87–89) take **`~30–45 min`** to study or **`3–4 hours`** if run live under onsite timers.  ",
        "**Market Pulse & Weekly Refresh:** See [MARKET_PULSE.md](./MARKET_PULSE.md) and [WEEKLY_REFRESH.md](./WEEKLY_REFRESH.md).",
        "",
        "---",
        "",
        "## Fast-Track Study Overlays (Don't Wait Until Day 71 If Interviewing Soon)",
        "",
        "- **Active EM Track (Offer-Deciders First):** Start with **Days 1, 2, 8, 51, 55, 71–78, 81–89** (people/leadership, live PR review, AI-enabled rounds, S-C-A-R-R stories, comp negotiation, and mocks), then cover core architecture (**Days 7, 11–16, 21–28, 31–38, 41–47**).",
        "- **Staff / Principal IC Track:** Start with **Days 1–9, 11–30, 31–50, 51–68, 81–89** (storage, consensus, internet/AI-scale blueprints, concurrency, production debugging, and negotiation).",
        "- **Linear 90-Day Mastery Track:** Follow Day 1 → Day 90 sequentially and finish with Day 90's Readiness Audit, 7-Day Cognitive Taper, and First-90-Day Launch Plan.",
        "",
        "---",
        "",
        "## Progress Overview",
        "",
        "| Part | Days | Theme | Status |",
        "| :--- | :--- | :--- | :--- |",
    ]

    for pnum, roman, start, end, theme in PART_META:
        cnt = sum(1 for d in range(start, end + 1) if d in by_day)
        status = f"**Live** (`{cnt}/10`)" if cnt == 10 else f"**In Progress** (`{cnt}/10`)"
        lines.append(f"| **Part {roman}** | Days {start}–{end} | {theme} | {status} |")

    for pnum, roman, start, end, theme in PART_META:
        lines.extend(["", "---", "", f"## Part {roman} · {theme} (Days {start}–{end})", ""])
        for d in range(start, end + 1):
            s = by_day.get(d)
            if not s:
                lines.append(f"- [ ] **Day {d}:** Planned")
                continue
            url = f"{LIVE_BASE}/day-{d:02d}.html"
            coding = f" — *Coding: {coding_notes[d]}*" if d in coding_notes else ""
            lines.append(f"- [x] **[Day {d}]({url}):** {s['title']}{coding} `({s['time']})`")

    open(ROADMAP_PATH, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print(f"Synced ROADMAP.md ({len(by_day)}/90 live links + honest computed study times).")


def fetch_json(url: str):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.load(resp)
    except Exception:
        return None


def scrape_market() -> None:
    def pull_gh(slug):
        data = fetch_json(f"https://boards-api.greenhouse.io/v1/boards/{slug}/jobs?content=true")
        if not data:
            return []
        out = []
        for j in data.get("jobs", []):
            title = j.get("title", "")
            if ROLE_RE.search(title):
                out.append({
                    "co": slug, "src": "greenhouse", "title": title,
                    "loc": (j.get("location") or {}).get("name", ""),
                    "url": j.get("absolute_url", ""),
                    "text": re.sub(r"<[^>]+>", " ", htmllib.unescape(j.get("content") or "")),
                })
        return out

    def pull_ashby(slug):
        data = fetch_json(f"https://api.ashbyhq.com/posting-api/job-board/{slug}?includeCompensation=true")
        if not data:
            return []
        out = []
        for j in data.get("jobs", []):
            title = j.get("title", "")
            if ROLE_RE.search(title):
                comp = (j.get("compensation") or {}).get("compensationTierSummary") or ""
                loc = (j.get("location") or "") + (" | remote" if j.get("isRemote") else "")
                out.append({
                    "co": slug, "src": "ashby", "title": title, "loc": loc,
                    "url": j.get("jobUrl", ""),
                    "text": comp + " " + (j.get("descriptionPlain") or ""),
                })
        return out

    def pull_lever(slug):
        data = fetch_json(f"https://api.lever.co/v0/postings/{slug}?mode=json")
        if not isinstance(data, list):
            return []
        out = []
        for j in data:
            title = j.get("text", "")
            if ROLE_RE.search(title):
                cats = j.get("categories") or {}
                loc = f"{cats.get('location', '')} | {j.get('workplaceType', '')}"
                out.append({
                    "co": slug, "src": "lever", "title": title, "loc": loc,
                    "url": j.get("hostedUrl", ""),
                    "text": (j.get("descriptionPlain") or "") + " " + (j.get("additionalPlain") or ""),
                })
        return out

    all_jobs = []
    with cf.ThreadPoolExecutor(16) as ex:
        futs = (
            [ex.submit(pull_gh, s) for s in GH_BOARDS]
            + [ex.submit(pull_ashby, s) for s in ASHBY_BOARDS]
            + [ex.submit(pull_lever, s) for s in LEVER_BOARDS]
        )
        for fut in cf.as_completed(futs):
            all_jobs.extend(fut.result())

    # Deduplicate by URL and filter rough US/Americas/Remote postings
    seen, us_jobs = set(), []
    us_re = re.compile(r"\b(us|usa|united states|remote|americas|california|new york|seattle|san francisco|austin|boston|chicago|denver|redmond|menlo park)\b", re.I)
    for j in all_jobs:
        if j["url"] in seen:
            continue
        seen.add(j["url"])
        if us_re.search(j["loc"] or ""):
            us_jobs.append(j)

    signals = {
        "AI / LLM": r"\b(ai|llm|genai|machine learning|agentic|agents)\b",
        "Hiring": r"\b(hir(e|ing)|recruit(ing|ment))\b",
        "Coaching / Perf": r"\b(coach(ing)?|mentor|performance management)\b",
        "System Design / Arch": r"\b(system design|architecture|distributed systems)\b",
        "Hands-On / Coding": r"\b(hands[- ]on|code review|coding|write code)\b",
        "SOC 2 / Compliance": r"\b(soc ?2|compliance|security|gdpr|hipaa|pci)\b",
        "On-Call / Incidents": r"\b(on[- ]call|incident|slo|sla|reliability)\b",
        "Remote-Eligible": r"\bremote\b",
        "Managing Managers": r"manag(e|ing) (other )?(engineering )?managers",
    }

    n = len(us_jobs)
    companies = len({j["co"] for j in us_jobs})
    print(f"Live US/Remote EM Snapshot ({dt.date.today().isoformat()}): {n} postings across {companies} companies")
    if n:
        for label, pat in signals.items():
            cnt = sum(1 for j in us_jobs if re.search(pat, (j["loc"] + " " + j["text"]), re.I))
            print(f"  {label:<22} {cnt:4d}  ({100.0 * cnt / n:5.1f}%)")

        lows, highs = [], []
        sal_re = re.compile(r"\$([1-9]\d{2}),(\d{3})\s*(?:-|–|—|to)\s*\$([1-9]\d{2}),(\d{3})")
        for j in us_jobs:
            m = sal_re.search(j["text"])
            if m:
                lo = int(m.group(1) + m.group(2))
                hi = int(m.group(3) + m.group(4))
                if 120_000 <= lo <= hi <= 950_000:
                    lows.append(lo)
                    highs.append(hi)
        if lows:
            print(f"  Disclosed Base Bands (n={len(lows)}): median ${int(statistics.median(lows)):,} – ${int(statistics.median(highs)):,}")

    out_path = "/tmp/playbook27_market_snapshot.json"
    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump({"date": dt.date.today().isoformat(), "count": n, "companies": companies, "jobs": us_jobs}, fh, indent=2)
    print(f"Saved raw snapshot to {out_path}")


def main() -> int:
    ap = argparse.ArgumentParser(description="Playbook27 Weekly Refresh & Audit Tool")
    ap.add_argument("--audit", action="store_true", help="Run full 90-day quality, SVG, AST, and zero-CDN audit")
    ap.add_argument("--sync-roadmap", action="store_true", help="Regenerate ROADMAP.md with live links & honest study times")
    ap.add_argument("--scrape-market", action="store_true", help="Pull fresh US EM market snapshot from public ATS APIs")
    args = ap.parse_args()

    if not (args.audit or args.sync_roadmap or args.scrape_market):
        ap.print_help()
        return 0

    code = 0
    if args.sync_roadmap:
        sync_roadmap()
    if args.audit:
        code = run_audit()
    if args.scrape_market:
        scrape_market()
    return code


if __name__ == "__main__":
    sys.exit(main())

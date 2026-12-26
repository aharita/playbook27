#!/usr/bin/env python3
"""
Playbook27 Weekly Maintenance, Quality Audit, Roadmap Sync & Public ATS Market Scraper.

Usage:
  python3 scripts/weekly_refresh.py --audit           # Validate all 90 chapters (HTML, SVG, Python AST, zero-PII/CDN)
  python3 scripts/weekly_refresh.py --sync-roadmap    # Regenerate ROADMAP.md + TOPIC_MAP.md with live URLs & study times
  python3 scripts/weekly_refresh.py --sync-topic-map  # Regenerate TOPIC_MAP.md (fast 90-day topic & reverse-concept index)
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
import tempfile
import urllib.request
import xml.etree.ElementTree as ET

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARTS_DIR = os.path.join(REPO, "parts")
DIST_DIR = os.path.join(REPO, "dist")
ROADMAP_PATH = os.path.join(REPO, "ROADMAP.md")
TOPIC_MAP_PATH = os.path.join(REPO, "TOPIC_MAP.md")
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

GH_BOARDS = [
    "stripe", "gitlab", "samsara", "flexport", "instacart", "doordashusa",
    "airbnb", "anthropic", "datadog", "cloudflare", "toast",
    "figma", "coinbase", "discord", "reddit", "pinterest",
    "okta", "affirm", "gusto", "faire", "fivetran", "vercel",
    "mongodb", "duolingo", "grafanalabs", "launchdarkly", "lattice",
    "justworks", "mercury", "seatgeek", "afresh",
]
ASHBY_BOARDS = [
    "openai", "ramp", "linear", "vanta", "replit", "perplexity", "harvey",
    "decagon", "sierra", "supabase", "modal", "baseten", "runway",
    "airbyte", "plaid", "notion", "rillet",
]
LEVER_BOARDS = ["spotify", "palantir"]

ROLE_RE = re.compile(
    r"(engineering manager|manager,\s*(software\s*)?engineering|software development manager|manager of engineering|head of engineering|director.{0,20}engineering)",
    re.I,
)
NON_SOFTWARE_ROLE_RE = re.compile(
    r"\b(legal|sales|solutions?|customer|field|support|hardware|mechanical|electrical|manufacturing)\s+(sales\s+)?engineering\b"
    r"|\b(sourcing|assistant|program management|project management)\b",
    re.I,
)

SEGMENT_SPLIT_RE = re.compile(r"[;|•]|\s+or\s+")
NON_US_PLACE_RE = re.compile(
    r"\b(canada|ontario|british columbia|quebec|alberta|toronto|vancouver|montreal|waterloo|india|bengaluru|bangalore|gurugram|hyderabad|pune"
    r"|ireland|dublin|cork|united kingdom|uk|england|london|germany|berlin|munich|france|paris|spain|madrid|barcelona|poland|warsaw"
    r"|netherlands|amsterdam|sweden|stockholm|portugal|lisbon|singapore|mexico|israel|tel aviv|japan|tokyo|australia|sydney|brazil"
    r"|emea|apac|latam)\b|,\s*(ON|BC|QC|AB)\b",
    re.I,
)
US_PLACE_RE = re.compile(
    r"\b(united states|usa|san francisco|new york|nyc|seattle|austin|boston|chicago|denver|los angeles|palo alto|sunnyvale"
    r"|mountain view|bellevue|redmond|menlo park|oakland|portland|pittsburgh|atlanta|dallas|foster city|san jose|washington"
    r"|california|texas|colorado|massachusetts|illinois|oregon|pennsylvania|west coast|east coast|north america|americas"
    r"|global|worldwide|anywhere)\b",
    re.I,
)
US_TOKEN_RE = re.compile(
    r"\bUS\b|\bU\.S\.|,\s*(AL|AK|AZ|AR|CA|CO|CT|DC|DE|FL|GA|HI|ID|IL|IN|IA|KS|KY|LA|ME|MD|MA|MI|MN|MS|MO|MT|NE|NV|NH|NJ|NM|NY|NC|ND|OH|OK|OR|PA|RI|SC|SD|TN|TX|UT|VT|VA|WA|WV|WI|WY)\b"
)

BOILERPLATE_RE = re.compile(
    r"equal (employment )?opportunity|accommodation|fair chance|e-verify|background check|privacy (notice|policy)|applicable law"
    r"|protected (veteran|class|characteristic)|pay transparency|salary range|base (pay|salary)|compensation range|benefits"
    r"|criminal histor|arrest|conviction|visa sponsor",
    re.I,
)

CODE_LANGUAGES = r"(?:Python|Java|Kotlin|Rust|TypeScript|JavaScript|Ruby|Scala|C\+\+|C#|Node(?:\.js)?|Elixir|Swift|PHP)"
GO_RE = (
    r"\bGolang\b"
    r"|(?:[,/(]\s*|\b(?:and|or|in|with|using|like)\s+)Go(?=\s*(?:[,/).;:]|$)|\s+(?:and|or|services?|microservices|backend|code|programming)\b)"
    rf"|\bGo(?=\s*[/,]\s*{CODE_LANGUAGES})"
)
MARKET_SIGNALS = [
    ("AI / LLM fluency or delivery", [r"(?i)\b(ai|llms?|genai|generative ai|machine learning|agentic|ai agents?)\b"]),
    ("Hiring & talent calibration", [r"(?i)\b(hir(e|ing)|recruit(ing|ment)?)\b"]),
    ("Performance mgmt & coaching", [r"(?i)\b(coach(ing)?|mentor(ing|ship)?|performance (management|reviews?)|career (growth|development))\b"]),
    ("System design & architecture", [r"(?i)\b(system design|architectur(e|al)|distributed systems?)\b"]),
    ("Hands-on / coding credibility", [r"(?i)\b(hands[- ]on|code reviews?|coding|writ(e|ing) code)\b"]),
    ("Cross-functional alignment", [r"(?i)\bcross[- ]functional"]),
    ("Compliance / SOC 2", [r"(?i)\b(soc ?2|compliance|gdpr|hipaa|pci|fedramp|iso ?27001|regulat(ory|ed|ors?))\b"]),
    ("On-call / incident command", [r"(?i)\b(on[- ]call|incidents?|post-?mortems?|slos?|slas?)\b"]),
    ("Go", [GO_RE]),
    ("AI tools in engineering workflow", [
        r"(?i)\b(copilot|cursor|claude code|codex|windsurf|coding agents?|ai[- ]native"
        r"|ai[- ](assisted|augmented|powered|enabled|first|driven) (development|engineering|coding|software|sdlc|workflows?|tooling|tools)"
        r"|ai (coding )?(tools?|tooling|assistants?)|agentic (coding|development|engineering|workflows?))\b"
    ]),
    ("Engineering metrics / DORA", [
        r"(?i)\b(dora|(engineering|delivery|team|productivity|operational) metrics|cycle time|lead time|deployment frequency|change failure rate|mttr|time to restore)\b"
    ]),
    ("Python", [r"(?i)\bpython\b"]),
    ("Payments / FinTech", [
        r"(?i)\b(payments?|fintech|financial (services|infrastructure|institutions?|technology)|ledgers?|banking|money movement|lending|card (issuing|networks?|processing))\b"
    ]),
    ("TypeScript / React", [r"(?i)\btypescript\b", r"\bReact\b"]),
    ("Manages other managers", [
        r"(?i)\b(manag(e|es|ing) (other |a team of |multiple |both )?(engineering |senior )?managers|managers? of managers"
        r"|lead(s|ing)? (other |a team of |multiple )?(engineering )?managers|through (other |their )?managers)\b"
    ]),
]
REMOTE_SIGNAL = "Remote-eligible"
TENURE_RE = re.compile(
    r"(\d{1,2})\s*\+?\s*(?:-\s*\d{1,2}\s*\+?\s*)?(?:or more\s+)?years?['’]?\s+(?:of\s+)?[a-z,/&\- ]{0,40}?"
    r"(?:people[- ]manag\w+|manag(?:ing|ement|er)\b|leading (?:engineering|software|technical|teams|a team)|leadership experience|people leadership)",
    re.I,
)
SALARY_RE = re.compile(
    r"\$\s?(\d{2,3},\d{3}|\d{2,3}(?:\.\d+)?\s?[kK])(?:\.\d{2})?\s*(?:USD)?\s*(?:-|–|—|to)\s*\$?\s?(\d{2,3},\d{3}|\d{2,3}(?:\.\d+)?\s?[kK])"
)
MARKET_PULSE_PATH = os.path.join(REPO, "MARKET_PULSE.md")
LATEX_RE = re.compile(r"\\\$|\$O\(|\\times|\\ll|\\cdot")
CDN_TERMS = ("gstatic.com", "tailwindcss.min.js", "cdn.jsdelivr.net", "unpkg.com")
XML_KEEP_ENTITIES = {"amp", "lt", "gt", "quot", "apos"}


def _decode_non_xml_entities(svg_str: str) -> str:
    def repl(m):
        name = m.group(1)
        if name in XML_KEEP_ENTITIES:
            return m.group(0)
        ch = htmllib.entities.html5.get(name + ";")
        if ch is None:
            return m.group(0)
        if ch == "&":
            return "&amp;"
        if ch == "<":
            return "&lt;"
        if ch == ">":
            return "&gt;"
        return ch
    return re.sub(r"&([A-Za-z][A-Za-z0-9]+);", repl, svg_str)


def _check_svg_geometry(svg_str: str, s_idx: int) -> list:
    errs = []
    try:
        root = ET.fromstring(_decode_non_xml_entities(svg_str))
    except Exception as exc:
        return [f"SVG#{s_idx} XML parse error: {exc}"]

    vb_parts = [float(x) for x in re.split(r"[\s,]+", root.attrib.get("viewBox", "").strip()) if x]
    if len(vb_parts) != 4:
        return [f"SVG#{s_idx} missing/invalid viewBox"]
    vb_x, vb_y, vb_w, vb_h = vb_parts
    boxes = []

    def walk(node, tx=0.0, ty=0.0, rot=False):
        tf = node.attrib.get("transform", "")
        is_rot = rot or ("rotate(" in tf)
        dx = dy = 0.0
        for tm in re.finditer(r"translate\(\s*([+-]?[\d.]+)(?:[\s,]+([+-]?[\d.]+))?\s*\)", tf):
            dx += float(tm.group(1))
            dy += float(tm.group(2)) if tm.group(2) else 0.0
        ntx, nty = tx + dx, ty + dy
        tag = node.tag.split("}")[-1]
        if tag == "text" and not is_rot:
            txt = "".join(node.itertext()).strip()
            if txt:
                tspans = [c for c in node if c.tag.split("}")[-1] == "tspan"]
                fs_m = re.search(r"[\d.]+", node.attrib.get("font-size", "11"))
                fs = float(fs_m.group(0)) if fs_m else 11.0
                anchor = node.attrib.get("text-anchor", "start")
                cw = 0.60 if "mono" in node.attrib.get("font-family", "").lower() else 0.54
                try:
                    x = float(node.attrib.get("x", "0")) + ntx
                    y = float(node.attrib.get("y", "0")) + nty
                except ValueError:
                    x, y = ntx, nty
                multi = tspans and any(("dy" in t.attrib or "y" in t.attrib) for t in tspans)
                if multi:
                    ls = ["".join(t.itertext()).strip() for t in tspans if "".join(t.itertext()).strip()]
                    est_w = len(max(ls, key=len)) * fs * cw if ls else 0
                else:
                    est_w = len(txt) * fs * cw
                if anchor == "middle":
                    x0, x1 = x - est_w / 2.0, x + est_w / 2.0
                elif anchor == "end":
                    x0, x1 = x - est_w, x
                else:
                    x0, x1 = x, x + est_w
                if x0 < vb_x - 3 or x1 > vb_x + vb_w + 3 or y < vb_y + 4 or y > vb_y + vb_h + 2:
                    errs.append(f"SVG#{s_idx} text OOB (x=[{x0:.0f},{x1:.0f}], y={y:.0f}, vb={vb_w:.0f}x{vb_h:.0f}): {txt[:40]!r}")
                if not multi:
                    boxes.append((x0, y - fs * 0.75, x1, y + fs * 0.15, txt[:28]))
        for ch in node:
            walk(ch, ntx, nty, is_rot)

    walk(root)
    for i in range(len(boxes)):
        ax0, ay0, ax1, ay1, at = boxes[i]
        for j in range(i + 1, len(boxes)):
            bx0, by0, bx1, by1, bt = boxes[j]
            ox, oy = min(ax1, bx1) - max(ax0, bx0), min(ay1, by1) - max(ay0, by0)
            if ox > 10 and oy > 4:
                errs.append(f"SVG#{s_idx} text overlap ({ox:.0f}x{oy:.0f}px): {at!r} vs {bt!r}")
    return errs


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
                tree = ast.parse(code)
                py_ok += 1
                if "Optional[" in code and not re.search(r"\bOptional\b(?=\s*(?:,|from|import|$|\n))", code.split("def ")[0]):
                    if "from typing import" not in code or "Optional" not in code.split("def ")[0]:
                        issues.append(f"missing `Optional` import in Python block #{idx}")
                if "from __future__ import annotations" not in code:
                    for node in ast.walk(tree):
                        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.AnnAssign)):
                            anns = [node.annotation] if isinstance(node, ast.AnnAssign) else ([node.returns] + [a.annotation for a in node.args.args + node.args.kwonlyargs])
                            if any(ann and any(isinstance(sub, ast.BinOp) and isinstance(sub.op, ast.BitOr) for sub in ast.walk(ann)) for ann in anns):
                                issues.append(f"PEP 604 `|` annotation without `from __future__ import annotations` in Python block #{idx}")
                                break
            except SyntaxError as exc:
                issues.append(f"Python AST error in block #{idx} line {exc.lineno}: {exc.msg}")

    # SVG XML, viewBox text overflow, and overlap gates
    for s_idx, m_svg in enumerate(re.finditer(r"<svg\b[\s\S]*?</svg>", raw, re.I), 1):
        issues.extend(_check_svg_geometry(m_svg.group(0), s_idx))

    # Readability gate: flag overly dense wall-of-text paragraphs (> 165 words)
    prose_only_raw = re.sub(r"<(?:svg|pre|script|style)\b[\s\S]*?</(?:svg|pre|script|style)>", " ", raw, flags=re.I)
    for m_p in re.finditer(r"<p\b[^>]*>([\s\S]*?)</p>", prose_only_raw, flags=re.I):
        pw = len(re.findall(r"[A-Za-z0-9]+(?:['’-][A-Za-z0-9]+)*", htmllib.unescape(re.sub(r"<[^>]+>", " ", m_p.group(1)))))
        if pw > 165:
            issues.append(f"long wall-of-text paragraph ({pw}w > 165w)")
            break

    for m_txt in re.finditer(r"<text\b[^>]*>([\s\S]*?)</text>", raw, re.I):
        if re.search(r"<code\b", m_txt.group(1), re.I):
            issues.append("HTML <code> inside SVG <text>")
            break

    prose_plain = re.sub(r"<pre\b[\s\S]*?</pre>|<code\b[\s\S]*?</code>|<svg\b[\s\S]*?</svg>", " ", raw)
    if re.search(r"`[^`\n]{1,70}`", prose_plain):
        issues.append("raw markdown backticks in prose")
    if any(re.search(r"`[^`\n]{1,70}`", m_svg.group(0)) for m_svg in re.finditer(r"<svg\b[\s\S]*?</svg>", raw)):
        issues.append("raw markdown backticks inside SVG (use <tspan> in <text>, plain text in <desc>)")

    code_min_m = re.search(r'data-time="[^"]*?(\d+)m code', raw)
    if code_min_m:
        stale_labels = [m_lbl.group(1) for m_lbl in re.finditer(r"Coding Block[^<]{0,14}~(\d+)[ -]Min", raw) if m_lbl.group(1) != code_min_m.group(1)]
        if stale_labels:
            issues.append(f"coding-block label ~{stale_labels[0]} min disagrees with data-time ({code_min_m.group(1)}m code)")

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


FORWARD_DEPLOYED_OVERLAY = [
    "## Forward Deployed Overlay (What the 90 Days Already Cover, and a Fourteen-Day Plan for the Gaps)",
    "",
    "A forward deployed engineer works inside a customer's organization and ships there. Openings rose 4.6× in the year to October 2026, to about 1,500 against about 65,000 in software engineering (Day 1, Table 1.6). This overlay opens that door with chapters you would study anyway. Sources and pay bands are in [MARKET_PULSE.md](./MARKET_PULSE.md), Section 3.",
    "",
    "| What the role asks for | Chapters that cover it |",
    "| :--- | :--- |",
    "| The case for the role, and how to position for it | Days 1, 85 |",
    "| Turning an ambiguous request into a spec with acceptance criteria | Days 2, 77 |",
    "| Building with models: context, tools and MCP, retrieval, agents | Days 3, 4, 41, 43 |",
    "| Evaluations the customer agrees to as the acceptance test | Days 5, 49 |",
    "| Guardrails, red-teaming and a safe rollout | Days 9, 47 |",
    "| The customer's security review: data residency, auth, SOC 2 and ISO evidence | Days 19, 53, 67 |",
    "| Cost and return of a deployment | Days 6, 73 |",
    "| Working fast in unfamiliar code with a coding agent | Days 8, 58 |",
    "| Stories told in the first person, with the customer's reason | Days 81–83 |",
    "",
    "**The fourteen-day plan for the gaps.** Eight things are what the role adds and what no chapter teaches: discovery, scoping and pricing, demo craft, the customer's environment, running production with the customer, executive communication, the services-or-product decision, and leading such a team. The plan is a proposal built from the research behind this overlay and has not been tested. The times are estimates and total about 28 hours. Run every day on one case: a real, messy process you know well, with a colleague playing the customer on days 3, 7, 11 and 12. For ten days, merge days 1 and 2, 3 and 4, 6 and 7, 8 and 9.",
    "",
    "| Day | Focus | Read | Make | Time |",
    "| :--- | :--- | :--- | :--- | :--- |",
    "| 1 | What the role is and is not | The Pragmatic Engineer on forward deployed engineers; OpenAI's own account | A checklist for telling a product-feeding role from a delivery role, and a 90-second answer to \"why this role\" | 1.5 h |",
    "| 2 | The economics | a16z, *Services-Led Growth* and *The Palantirization of Everything*, read as a pair | A verdict on two target employers: does field work feed the product? | 1.5 h |",
    "| 3 | Discovery: asking | Peter Cohan, *Doing Discovery* (2022) | Notes from a 45-minute mock discovery call on your case | 2 h |",
    "| 4 | Discovery: framing | Latent Space on forward deployed practice | A one-page problem statement (baseline, target, owner, decision date) and one decomposition drill spoken aloud | 2 h |",
    "| 5 | Scoping and contracting | Peter Block, *Flawless Consulting*, 4th ed. (2023), contracting chapters | A two-page scope with evaluation thresholds as acceptance criteria, a list of what is out, and a written reply to a scope-creep request | 2.5 h |",
    "| 6 | Demo: build | None | A working prototype for that scope, built in one timed session on realistic synthetic data | 3 h |",
    "| 7 | Demo: deliver | Peter Cohan, *Great Demo!*, 3rd ed. (2023) | A recorded seven-minute demo to a colleague playing a sceptical operations director | 1 h |",
    "| 8 | Customer environment: identity and network | SCIM (RFC 7643 and 7644); a cloud provider's private connectivity documentation | Single sign-on and provisioning working against a free identity-provider tenant; one deployment diagram in three variants (vendor-hosted, customer network, air-gapped) | 2.5 h |",
    "| 9 | Customer environment: security review | AICPA Trust Services Criteria; ISO/IEC 42001:2023; your model vendor's data-retention documentation | A completed security questionnaire for the demo: location, retention, training use, sub-processors, deprovisioning, audit logging | 2 h |",
    "| 10 | Messy data | Palantir's Ontology documentation | An entity model for the case with rules for resolving duplicates; one drill debugging unfamiliar code, reading all of it first | 2 h |",
    "| 11 | Production with the customer | Days 5 and 49 of this book; Jeff Hiatt, *ADKAR* (2006) | A 30-case golden set labelled with your colleague, agreed pass thresholds, a one-page return model with a measured baseline, an adoption plan for the first 20 users | 2.5 h |",
    "| 12 | Executive communication | Barbara Minto, *The Pyramid Principle* | A one-page brief with the answer first, a bad-news role-play, and one past project retold customer outcome first with explicit \"I\" lines | 2 h |",
    "| 13 | Product loop and leading the team | First Round Review on hiring forward deployed engineers | Three field notes written as product requirements (generalize, configure or refuse); a staffing plan for three engagements with five engineers | 2 h |",
    "| 14 | Capstone | OpenAI's and Anthropic's published interview guidance | A full mock loop with a partner (decomposition, demo, scope defence, values) and a written gap list | 2 h |",
    "",
    "**Loop practice.** Reported loops keep a practical coding stage and add a no-code decomposition of a customer problem, work in an unfamiliar codebase, and a take-home build with a recorded walkthrough. A values or hiring-manager round often decides. Practice the decomposition aloud: user, data, constraint and measure of success before any design. Ask the recruiter which rounds apply and whether AI tools are allowed. Round details are candidate reports, mostly from one prep publisher, and no loop for the manager role is documented.",
]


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
            m = re.search(r"\*\*\[?Day (\d+)(?:\]\([^)]+\))?:?\*\*\s*(.+?)\s*(?:—\s*\*Coding:\s*([^*]+)\*)", line)
            if m:
                coding_notes[int(m.group(1))] = m.group(3).strip()

    today = dt.date.today().isoformat()
    mins = [int(m.group(1)) for m in (re.search(r"~(\d+) min", s.get("time", "")) for s in by_day.values()) if m]
    lines = [
        "# Playbook27 — Complete 90-Day Curriculum Map",
        "",
        f"**Live eBook:** {LIVE_BASE}/  ",
        f"**Edition Status:** Complete `90/90` chapters (`~{tot_w:,}` pure prose words · `{tot_c:,}` code lines · `{tot_s}` custom inline SVGs) · Synced `{today}`  ",
        f"**Realistic Pacing:** All **`90/90`** chapters are complete (`{min(mins)}–{max(mins)} min` active study guide per day, median `{sorted(mins)[len(mins) // 2]} min`; **`{sum(1 for m in mins if m >= 50)}/90`** run `50–70 min`). The three full calibration mocks (Days 87–89) pair a concise study guide with **`3–4 hours`** of timed practice using built-in round countdown timers.  ",
        "**Market Pulse & Weekly Refresh:** See [MARKET_PULSE.md](./MARKET_PULSE.md) and [WEEKLY_REFRESH.md](./WEEKLY_REFRESH.md).",
        "",
        "---",
        "",
        "## Fast-Track Study Overlays (Don't Wait Until Day 71 If Interviewing Soon)",
        "",
        "- **Active EM Track (Offer-Deciders First):** Start with **Days 1, 2, 8, 51, 58, 71–78, 81–89** (people/leadership, live PR review, AI-enabled rounds, S-C-A-R-R stories, comp negotiation, and mocks), then cover core architecture (**Days 7, 11–16, 21–28, 31–38, 41–47**).",
        "- **Staff / Principal IC Track:** Start with **Days 1–9, 11–30, 31–50, 51–68, 81–89** (storage, consensus, internet/AI-scale blueprints, concurrency, production debugging, and negotiation).",
        "- **Linear 90-Day Mastery Track:** Follow Day 1 → Day 90 sequentially and finish with Day 90's Readiness Audit, 7-Day Cognitive Taper, and First-90-Day Launch Plan.",
        "- **Forward Deployed Overlay (Third Door):** Read **Days 1 and 85** for the evidence and the positioning, then **Days 2–6, 8, 9, 19, 41, 43, 47, 49, 53, 58, 67, 73, 77, 81–83**, then the fourteen-day plan for the gaps in the overlay section below. The EM / Staff target does not change.",
        "",
        "---",
        "",
        *FORWARD_DEPLOYED_OVERLAY,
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
    sync_topic_map()


TOPIC_INDEX_PATTERNS = [
    ("AI-Native SDD / AGENTS.md / Brownfield AI", r"\bAGENTS\.md\b|\bSPEC\.md\b|Spec-Driven|brownfield AI"),
    ("Context Engineering & KV-Cache Economics", r"Context Rot|KV-Cache|prompt caching|context assembl"),
    ("MCP Protocol & Tool Sandboxing", r"\bModel Context Protocol\b|\bMCP\b|Lethal Trifecta|2026-07-28"),
    ("AI Evals, Judges, CUPED & Experimentation", r"LLM-as-a-Judge|\bCUPED\b|\bSRM\b|sample ratio mismatch|\beval gate"),
    ("AI FinOps, Inference Serving & Quantization", r"\bPagedAttention\b|\bRadixAttention\b|\bFP8\b|\bNVFP4\b|Tokenomics|\bFinOps\b"),
    ("RAG, Hybrid Search & Permissioned ACLs", r"\bZanzibar\b|\bOpenFGA\b|\bBM25\b|Reciprocal Rank Fusion|\bRRF\b"),
    ("Durable Agents, Guardrails & Post-Training", r"durable\b[^.]{0,30}\bagent|Firecracker|\bDPO\b|\bGRPO\b|speculative safety"),
    ("Storage Engines, MVCC & Online DDL", r"\bLSM-Tree\b|\bMVCC\b|\bAutovacuum\b|pg_repack|lock_timeout|CREATE INDEX CONCURRENTLY"),
    ("Replication, Sharding, Hot Keys & Geo", r"Consistent Hash|Singleflight|XFetch|Dynamo Quorum|\bCRDT\b|Shuffle Sharding"),
    ("Transactions, Raft Consensus, Outbox & Ledgers", r"Write Skew|Fencing Token|\bRaft\b|Transactional Outbox|Double-Entry"),
    ("Kafka, Rate Limiters, IDs & Tail Latency", r"\bKRaft\b|KIP-848|Token Bucket|\bGCRA\b|UUIDv7|Snowflake|Tail at Scale"),
    ("Classic System Design Blueprints (D31–39)", r"Flash-Sale|News Feed|Job Scheduler|ClickHouse|H3 Hexagon|FastCDC"),
    ("Concurrency, PR Audits & Stripe Practicals", r"\bSKIP LOCKED\b|Reader-Writer|3\.14t|Bug Squash|Accept-Language"),
    ("Production Debugging, OTel & Networking", r"Flamegraph|PgBouncer|\bndots\b|\bconntrack\b|\bQUIC\b|\bAnycast\b"),
    ("API Craft, Testing, Chaos & Offline PWAs", r"\bRFC 9457\b|\bPact\b|Chaos Mesh|Core Web Vitals|\bOPFS\b"),
    ("Security, Supply Chain, GDPR & SOC 2", r"\bSLSA\b|\bCycloneDX\b|\bSigstore\b|Crypto-Shredding|\bGDPR\b|\bSOC 2\b"),
    ("EM Ops: Spans, DX Core 4, P&L, PIP & Layoffs", r"DX Core 4|60 / 20 / 20|Hero-Engineer|Skill vs\. Will|\bRIF\b|Task-Relevant Maturity"),
    ("Stories, Comp, Hiring Loops & Full Mocks", r"\bS-C-A-R-R\b|16 Leadership Principles|Year 3–4|Calibration Mock"),
    ("2027 Watch: Agent2Agent (A2A) & MCP Tasks/Skills", r"\bA2A\b|Agent2Agent|Agent Card|MCP Skills|tasks extension"),
    ("2027 Watch: EU AI Act, ISO 42001, Shadow AI & ZDR", r"EU AI Act|ISO ?42001|NIST AI RMF|shadow AI|zero data retention|\bZDR\b"),
    ("2027 Watch: OTel GenAI Semantic Conventions", r"gen_ai\.|GenAI semantic"),
    ("2027 Watch: Async/Worktree Agents & Reasoning Budgets", r"\bworktree\b|background agent|thinking token|reasoning_effort|test-time compute"),
    ("2027 Watch: Junior Ladder, Remote Teams & IDPs", r"career ladder|junior engineer|remote[- ]first|distributed team|proximity bias|Internal Developer Platform|Golden Path"),
]


def _clean_map_text(raw: str) -> str:
    txt = htmllib.unescape(re.sub(r"<[^>]+>", " ", raw))
    return re.sub(r"\s+", " ", txt).strip()


def _shorten_label(text: str, max_len: int) -> str:
    text = re.sub(r"^(?:Figure\s+\d+\.\d+\s*[—:\-–.]\s*|Day\s+\d+\s*[—:\-–]\s*)", "", text, flags=re.I).strip()
    if len(text) <= max_len:
        return text
    cut = text[: max_len - 1].rsplit(" ", 1)[0]
    return (cut if cut else text[: max_len - 1]).rstrip(",;:") + "…"


def _extract_day_map_entry(path: str, stats: dict) -> dict:
    raw = open(path, encoding="utf-8").read()
    body = re.sub(r"<pre\b[\s\S]*?</pre>|<svg\b[\s\S]*?</svg>", " ", raw)

    # Substantive H3 topics (strip numbering first so retention/reading filter catches all variants)
    raw_h3 = [_clean_map_text(m.group(1)) for m in re.finditer(r"<h3\b[^>]*>([\s\S]*?)</h3>", body, re.I)]
    topics = []
    for h in raw_h3:
        h = re.sub(r"^\d+\.\s*", "", h)
        if re.search(r"^(?:Optional Further Reading|(?:Final\s+)?3-Minute Rapid Retention Check\b)", h, re.I):
            continue
        topics.append(_shorten_label(h, 24))

    # Code listings from .code-caption, falling back to preceding header bars (Days 86-90)
    code_labels = []
    for m in re.finditer(r'<pre\b[^>]*class="[^"]*book-code', raw):
        ctx = raw[max(0, m.start() - 420) : m.start()]
        cap = re.findall(r'<p\b[^>]*class="[^"]*code-caption[^"]*"[^>]*>([\s\S]*?)</p>', ctx, re.I)
        if cap:
            lbl = _clean_map_text(cap[-1])
        else:
            spans = re.findall(r"<span\b[^>]*>([\s\S]*?)</span>", ctx[-320:], re.I)
            lbl = _clean_map_text(spans[0]) if spans else ""
        if lbl:
            lbl = re.sub(r"^Listing\s+\d+\.\d+[a-z]?\s*[·—:\-–]\s*", "", lbl)
            code_labels.append(_shorten_label(lbl, 28))

    # Concise SVG titles from <svg><title>...</title>, falling back to <figcaption>
    svgs = []
    for m in re.finditer(r"<figure\b[\s\S]*?</figure>", raw, re.I):
        fig = m.group(0)
        tm = re.search(r"<title\b[^>]*>([\s\S]*?)</title>", fig, re.I)
        cm = re.search(r"<figcaption\b[^>]*>([\s\S]*?)</figcaption>", fig, re.I)
        txt = _clean_map_text(tm.group(1)) if tm else (_clean_map_text(cm.group(1)) if cm else "")
        if txt:
            svgs.append(_shorten_label(txt, 17))

    return {
        **stats,
        "plain": _clean_map_text(raw),
        "topics": topics,
        "codes": code_labels,
        "svgs": svgs,
    }


def sync_topic_map() -> None:
    files = sorted(glob.glob(os.path.join(PARTS_DIR, "day-*.html")))
    entries = [_extract_day_map_entry(p, parse_chapter_stats(p)) for p in files]
    by_day = {e["day"]: e for e in entries}
    tot_w = sum(e["words"] for e in entries)
    tot_c = sum(e["code_lines"] for e in entries)
    tot_svg_cnt = sum(e["svgs"] for e in (parse_chapter_stats(p) for p in files))
    today = dt.date.today().isoformat()

    lines = [
        "# Playbook27 — Single-File 90-Day Topic & Concept Map",
        "",
        "> Auto-generated from `parts/day-01.html` … `parts/day-90.html` via `python3 scripts/weekly_refresh.py --sync-topic-map` (also runs on `--sync-roadmap`). Read this file first instead of parsing 90 HTML files individually.",
        "",
        f"**Edition:** `90/90` chapters · `~{tot_w:,}` prose words · `{tot_c:,}` code lines · `{tot_svg_cnt}` SVGs · Synced `{today}` · [Live eBook]({LIVE_BASE}/)",
        "",
        "## 1. Part Overview",
        "",
        "| Part | Days | Theme | Chapters | Prose Words |",
        "| :--- | :--- | :--- | :---: | :---: |",
    ]
    for pnum, roman, start, end, theme in PART_META:
        p_entries = [by_day[d] for d in range(start, end + 1) if d in by_day]
        pw = sum(e["words"] for e in p_entries)
        lines.append(f"| **Part {roman}** | D{start:02d}–D{end:02d} | {theme} | {len(p_entries)}/10 | {pw:,} |")

    lines.extend(["", "## 2. Cross-Topic Reverse Index (Coverage & 2027 Watchlist)", "", "| Domain / Signal | Days Found |", "| :--- | :--- |"])
    for label, pat in TOPIC_INDEX_PATTERNS:
        rx = re.compile(pat, re.I)
        hits = [f"D{e['day']:02d}" for e in entries if rx.search(e["plain"])]
        hit_str = ", ".join(hits) if hits else "— *(0 days — potential 2027 gap)*"
        lines.append(f"| **{label}** | {hit_str} |")

    lines.extend(["", "## 3. Complete 90-Day Chapter Index (links → `parts/day-NN.html`)"])
    for pnum, roman, start, end, theme in PART_META:
        lines.extend(["", f"### Part {roman} · {theme} (Days {start}–{end})"])
        for d in range(start, end + 1):
            e = by_day.get(d)
            if not e:
                continue
            short_time = re.sub(r"\s*\([^)]*\)", "", e["time"]).strip()
            topics_str = "; ".join(e["topics"]) if e["topics"] else "—"
            code_str = "; ".join(e["codes"]) if e["codes"] else "—"
            svg_str = "; ".join(e["svgs"]) if e["svgs"] else "—"
            lines.append(
                f"- **[Day {d:02d}](./parts/day-{d:02d}.html)** (`{e['words']:,}w` · `{short_time}`): {_shorten_label(e['title'], 58)}  \n"
                f"  *Topics:* {topics_str}  \n"
                f"  *Code:* {code_str}  \n"
                f"  *SVGs:* {svg_str}"
            )

    content = "\n".join(lines) + "\n"
    open(TOPIC_MAP_PATH, "w", encoding="utf-8").write(content)
    print(f"Synced TOPIC_MAP.md ({len(entries)} chapters, {len(lines)} lines, {len(content.encode('utf-8')):,} bytes).")


def fetch_json(url: str):
    for attempt in range(2):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=25) as resp:
                return json.load(resp)
        except Exception:
            if attempt:
                raise


def plain_text(raw: str) -> str:
    text = raw or ""
    for _ in range(2):
        text = htmllib.unescape(text)
    text = re.sub(r"(?i)<\s*(br|/p|/li|/div|/h[1-6]|/tr|/ul|/ol)\s*/?>", "\n", text)
    text = re.sub(r"<[^>]+>", " ", text).replace("\xa0", " ")
    lines = (re.sub(r"[ \t]+", " ", line).strip() for line in text.split("\n"))
    return "\n".join(line for line in lines if line)


def role_text(text: str) -> str:
    sentences = re.split(r"\n|(?<=[.!?])\s+", text)
    return "\n".join(sentence for sentence in sentences if not BOILERPLATE_RE.search(sentence))


def us_and_remote(place_names, remote_flag):
    segments = [seg.strip() for name in place_names for seg in SEGMENT_SPLIT_RE.split(name or "") if seg.strip()]
    candidates = [seg for seg in segments if not NON_US_PLACE_RE.search(seg)]
    is_us = any(US_PLACE_RE.search(seg) or US_TOKEN_RE.search(seg) for seg in candidates)
    is_remote = is_us and (remote_flag or any(re.search(r"remote", seg, re.I) for seg in candidates))
    return is_us, is_remote


def money(token: str) -> float:
    token = token.replace(",", "").strip()
    return float(token[:-1]) * 1000 if token[-1] in "kK" else float(token)


def base_salary_range(structured_ranges, text):
    text_ranges = [(money(m.group(1)), money(m.group(2))) for m in SALARY_RE.finditer(text)]
    for low, high in list(structured_ranges) + text_ranges:
        if low and high and 120_000 <= low <= high <= 950_000:
            return int(low), int(high)
    return None


def tenure_bucket(text: str):
    match = TENURE_RE.search(text)
    if not match:
        return None
    years = int(match.group(1))
    if years <= 1:
        return "1 year"
    if years <= 3:
        return "2–3 years"
    if years <= 5:
        return "4–5 years"
    return "6+ years"


def pull_greenhouse(slug):
    data = fetch_json(f"https://boards-api.greenhouse.io/v1/boards/{slug}/jobs?content=true&pay_transparency=true")
    out = []
    for j in data.get("jobs", []):
        offices = j.get("offices") or []
        out.append({
            "co": slug, "src": "greenhouse", "title": j.get("title", ""), "url": j.get("absolute_url", ""),
            "places": [(j.get("location") or {}).get("name", "")] + [o.get("name") for o in offices] + [o.get("location") for o in offices],
            "remote_flag": False,
            "pay_ranges": [
                (r.get("min_cents", 0) / 100, r.get("max_cents", 0) / 100)
                for r in (j.get("pay_input_ranges") or []) if r.get("currency_type") == "USD"
            ],
            "text": plain_text(j.get("content")),
        })
    return out


def pull_ashby(slug):
    data = fetch_json(f"https://api.ashbyhq.com/posting-api/job-board/{slug}?includeCompensation=true")
    out = []
    for j in data.get("jobs", []):
        comp = j.get("compensation") or {}
        country = ((j.get("address") or {}).get("postalAddress") or {}).get("addressCountry")
        out.append({
            "co": slug, "src": "ashby", "title": j.get("title", ""), "url": j.get("jobUrl", ""),
            "places": [j.get("location"), country] + [loc.get("location") for loc in (j.get("secondaryLocations") or [])],
            "remote_flag": j.get("workplaceType") == "Remote",
            "pay_ranges": [
                (c.get("minValue"), c.get("maxValue")) for c in (comp.get("summaryComponents") or [])
                if c.get("compensationType") == "Salary" and c.get("currencyCode") == "USD"
            ],
            "text": plain_text((comp.get("compensationTierSummary") or "") + "\n" + (j.get("descriptionPlain") or "")),
        })
    return out


def pull_lever(slug):
    data = fetch_json(f"https://api.lever.co/v0/postings/{slug}?mode=json")
    out = []
    for j in data:
        cats = j.get("categories") or {}
        salary = j.get("salaryRange") or {}
        lists = "\n".join(f"{item.get('text', '')}\n{item.get('content', '')}" for item in (j.get("lists") or []))
        out.append({
            "co": slug, "src": "lever", "title": j.get("text", ""), "url": j.get("hostedUrl", ""),
            "places": (cats.get("allLocations") or [cats.get("location")]) + (["United States"] if j.get("country") == "US" else []),
            "remote_flag": j.get("workplaceType") == "remote",
            "pay_ranges": [(salary.get("min"), salary.get("max"))] if salary.get("currency") == "USD" else [],
            "text": plain_text("\n".join([j.get("descriptionPlain") or "", lists, j.get("additionalPlain") or "", j.get("salaryDescriptionPlain") or ""])),
        })
    return out


def us_engineering_management_postings():
    pulls = [(pull_greenhouse, s) for s in GH_BOARDS] + [(pull_ashby, s) for s in ASHBY_BOARDS] + [(pull_lever, s) for s in LEVER_BOARDS]
    postings, failed_boards = {}, []
    with cf.ThreadPoolExecutor(12) as pool:
        futures = {pool.submit(pull, slug): slug for pull, slug in pulls}
        for future in cf.as_completed(futures):
            try:
                board_jobs = future.result()
            except Exception as exc:
                failed_boards.append(f"{futures[future]} ({exc})")
                continue
            for job in board_jobs:
                if not ROLE_RE.search(job["title"]) or NON_SOFTWARE_ROLE_RE.search(job["title"]):
                    continue
                is_us, is_remote = us_and_remote(job["places"], job["remote_flag"])
                if not is_us:
                    continue
                key = (job["co"], job["title"].strip().lower(), hash(job["text"]))
                if key in postings:
                    postings[key]["remote"] = postings[key]["remote"] or is_remote
                    continue
                job["remote"] = is_remote
                job["signal_text"] = role_text(job["text"])
                postings[key] = job
    return list(postings.values()), failed_boards


def scrape_market() -> None:
    us_jobs, failed_boards = us_engineering_management_postings()
    n = len(us_jobs)
    companies = len({j["co"] for j in us_jobs})
    today = dt.date.today().isoformat()
    for board in sorted(failed_boards):
        print(f"WARNING: board skipped, sample is smaller than usual: {board}")
    if not n:
        print("No postings found; check network access before trusting any comparison.")
        return

    rows = [(label, [sum(1 for j in us_jobs if re.search(p, j["signal_text"])) for p in patterns]) for label, patterns in MARKET_SIGNALS]
    rows.append((REMOTE_SIGNAL, [sum(1 for j in us_jobs if j["remote"])]))
    rows.sort(key=lambda row: -row[1][0])

    print(f"## 1. Empirical Skill Demand (`n = {n}` Live US Engineering-Management Postings Across {companies} Companies, `{today}`)\n")
    print("| Requirement / Signal | Postings | Share |")
    print("|---|---:|---:|")
    for label, counts in rows:
        count_cell = " / ".join(str(c) for c in counts)
        share_cell = " / ".join(f"{100.0 * c / n:.1f}%" for c in counts)
        print(f"| **{label}** | {count_cell} | **{share_cell}** |")

    buckets = [b for b in (tenure_bucket(j["signal_text"]) for j in us_jobs) if b]
    if buckets:
        modal = max(set(buckets), key=buckets.count)
        print(f"\n- **Modal People-Management Tenure:** `{modal}` (`{buckets.count(modal)} / {len(buckets)}` postings specifying tenure).")
    ranges = [r for r in (base_salary_range(j["pay_ranges"], j["text"]) for j in us_jobs) if r]
    if ranges:
        low = int(statistics.median(r[0] for r in ranges))
        high = int(statistics.median(r[1] for r in ranges))
        print(f"- **Disclosed US Base Salary Median (`n = {len(ranges)}` postings, base pay only before bonus & equity):** **`${low:,}` (low) – `${high:,}` (high)**.")

    out_path = os.path.join(tempfile.gettempdir(), "playbook27_market_snapshot.json")
    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump({"date": today, "count": n, "companies": companies, "failed_boards": failed_boards, "jobs": us_jobs}, fh, indent=2)
    print(f"\nSaved raw snapshot to {out_path}")


def main() -> int:
    ap = argparse.ArgumentParser(description="Playbook27 Weekly Refresh & Audit Tool")
    ap.add_argument("--audit", action="store_true", help="Run full 90-day quality, SVG, AST, and zero-CDN audit")
    ap.add_argument("--sync-roadmap", action="store_true", help="Regenerate ROADMAP.md and TOPIC_MAP.md with live links & study times")
    ap.add_argument("--sync-topic-map", action="store_true", help="Regenerate TOPIC_MAP.md only (90-day topic & concept index)")
    ap.add_argument("--scrape-market", action="store_true", help="Pull fresh US EM market snapshot from public ATS APIs")
    args = ap.parse_args()

    if not (args.audit or args.sync_roadmap or args.sync_topic_map or args.scrape_market):
        ap.print_help()
        return 0

    code = 0
    if args.sync_roadmap:
        sync_roadmap()
    elif args.sync_topic_map:
        sync_topic_map()
    if args.audit:
        code = run_audit()
    if args.scrape_market:
        scrape_market()
    return code


if __name__ == "__main__":
    sys.exit(main())

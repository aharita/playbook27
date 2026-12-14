# Playbook27 — Architecture Spec & Weekly Refresh Playbook

This document replaces the legacy `PROJECT_CONTEXT_AND_PROMPT.md` as the single technical reference for maintaining **Playbook27** (`https://aharita.github.io/playbook27/`) and refreshing its market/interview intelligence every week.

---

## 1. Site Architecture & Non-Negotiable Quality Gates

- **Source Chapters:** `parts/day-01.html` through `parts/day-90.html` (one `<article id="day-N" tabindex="-1" data-part="P" data-nav="..." data-time="...">` per file).
- **Build Pipeline:** `npm run build` (`node build.js`) compiles `dist/index.html`, `dist/day-01.html` … `dist/day-90.html`, build-time `highlight.js` syntax coloring, minified Tailwind v4 `dist/styles.css`, and `dist/.nojekyll`.
- **Automated Hard Gates (enforced by `build.js` + `scripts/weekly_refresh.py --audit`):**
  1. Zero `<details>` / `<summary>` inside chapter files (`parts/day-*.html`). *(Collapsible accordions are permitted only in `shell.html` navigation.)*
  2. Zero raw LaTeX / escaped-dollar leaks (`\$`, `$O(`, `\times`, `\ll`, `\cdot`) in `.html` files — always write plain `$` in HTML.
  3. Zero unescaped `<` inside `<pre><code>` blocks (must use `&lt;`), and **100% valid Python AST** on all Python coding blocks.
  4. Zero HTML `<code>` tags inside SVG `<text>` elements (use `<tspan font-family="ui-monospace, monospace">`).
  5. Zero leaked raw Markdown backticks (`` `foo` ``) anywhere in a chapter: prose uses `<code class="inline-code">`, SVG `<text>` uses `<tspan font-family="ui-monospace, monospace">`, SVG `<desc>` / `<title>` use plain text.
  6. Exactly **5 custom inline SVGs** with `<figcaption>`, `>= 2` responsive tables, `.nutshell-box`, retention Q&As, further-reading links, and standard `.day-complete-box` (`data-day="N"`) per chapter.
  7. **Strict Zero PII & Zero External CDNs:** Never commit personal names, contact details, past employer names, or private career notes to this public repository.
  8. Every "Coding Block · ~N Minutes" label matches the `Nm code` value in that chapter's `data-time`. `data-time` is the single source for study time; never hand-type a different number in a heading.

### Where Content Lives (Guides vs. Material)

- **The chapter HTMLs are the only home of study material.** They are what gets built, cached, and read. Facts, numbers, diagrams, and cross-references are written and corrected there.
- **The Markdown files are guides, not copies.** `WEEKLY_REFRESH.md` holds the rules and lessons below, `MARKET_PULSE.md` holds the refreshed market data and its chapter map, and both `ROADMAP.md` and `TOPIC_MAP.md` are generated from the HTMLs by `--sync-roadmap` (or `--sync-topic-map` for `TOPIC_MAP.md` alone). Never edit `ROADMAP.md` or `TOPIC_MAP.md` by hand; change the chapter or the generator in `scripts/weekly_refresh.py`, and read `TOPIC_MAP.md` first as the single-file index before auditing topics across chapters.

### Lessons From Past Audits (Manual Checks the Gates Cannot Automate)

1. **Cross-references drift.** A "(Day N)" pointer must name the chapter that actually teaches the topic. The `2026-12-05` review found 10 wrong pointers (for example 2PC cited as Day 22 instead of Day 24, Skill vs. Will cited as Day 78 instead of Day 75, AI guardrails cited as Part IV instead of Part V). When adding or moving a pointer, confirm the target against the chapter's `data-nav`.
2. **Chapter maps in `MARKET_PULSE.md` drift the same way.** After any chapter is renumbered or retitled, re-check Section 1's "Playbook27 Chapters" column and the fast-track day lists.
3. **A fix applied to one label must be applied to every copy of it.** The honest study times were corrected in `data-time`, the header, and the nutshell, but the per-section coding label kept the old boilerplate `~12 Minutes` in 53 chapters. Gate 8 now enforces this.
4. **A gate that skips a region hides mistakes in it.** The backtick gate excluded SVGs, so 37 leaks survived in 22 chapters' diagrams. Gate 5 now covers SVGs.
5. **Interview-policy and pay facts repeat across chapters.** When one changes, search every chapter for it (Days 1, 8, 58, 84, 86–90 carry most of them), not only the days listed in the changelog.
6. **The published market table must be reproducible by the committed script.** The `2026-12-02` table could not be: dead boards failed silently, Greenhouse HTML was double-escaped so most pay ranges were missed, any "remote" counted as US, and "Go" matched the verb. The patterns now live in `MARKET_SIGNALS`. If you change one, say so in the changelog, because shares before and after are not comparable.
7. **Chapters quote market numbers rounded.** Write "about 85%" or "roughly $250k–$325k", never a decimal, so a weekly move of a point or two needs no chapter edit.
8. **A policy claim needs an official page.** Amazon and Google publish no AI-in-interview rule, so the guide says "assume no AI, confirm with the recruiter", not "strict no-AI policy". Round names and loop lengths that only appear in candidate reports are labelled as such.

9. **Protocol, pricing and tool-version facts go stale too.** The `2026-12-05` Part I review wrote Day 4's MCP lifecycle from memory and described the `initialize` handshake, which the `2026-07-28` specification had removed. Anything a vendor can change (a protocol revision, a price multiplier, a default lifetime, an action or runtime version) is checked against its primary source before it goes into a chapter. Section 2, Step 2b lists the ones the guide depends on.
10. **Study time is a target, not a guess.** Each day aims at about an hour (50–70 minutes) counting reading, diagrams and the coding block. Reading minutes come from prose words at about 110 a minute, and `ROADMAP.md` reports how many chapters are at the target. Close a gap with deeper explanation and missing topics, not extra drills.

---

## 2. 15-Minute Weekly Refresh Protocol

Run this routine once a week (e.g., Sunday evening or Monday morning — works great with a recurring `/schedule` automation):

### Step 1 — Pull Fresh Live ATS Job-Market Data (~15 sec)
```bash
python3 scripts/weekly_refresh.py --scrape-market
```
This queries about 50 public Greenhouse, Ashby, and Lever job boards, keeps US software engineering-management postings, and prints a paste-ready Section 1 table (signal shares, modal tenure, median disclosed base pay). It warns about any board that failed, and saves the raw postings as `playbook27_market_snapshot.json` in your temp folder. Paste the numbers into `MARKET_PULSE.md` Section 1 and keep the chapter column.

### Step 2 — Spot-Check Fast-Moving Official Interview Policies (~5 min)
Verify whether any major employer changed its official AI-in-interview, RTO, or loop-format rules:
- **Meta:** `https://www.metacareers.com/hiring-process/` (CoderPad AI models, design interview tooling)
- **Anthropic:** `https://www.anthropic.com/candidate-ai-guidance` (official candidate AI usage policy)
- **Shopify:** `https://www.shopify.com/careers/candidate-guide` (Life Story, IDE+AI pair programming, remote policy)
- **Amazon:** `https://atoz.amazon/en-us/jobs/hiring-process/interview-prep/software-development-manager`
- **Google / Stripe / Toast:** Check 1–2 live US EM postings for in-person/remote and real-time AI statements.

### Step 2b — Spot-Check Fast-Moving Technical Facts (monthly is enough)
- **MCP specification:** `https://modelcontextprotocol.io/specification/versioning` and the latest changelog (Day 4; last checked against `2026-07-28`).
- **Prompt-caching prices and lifetimes:** `https://platform.claude.com/docs/en/build-with-claude/prompt-caching` (Days 3, 6).
- **Stripe idempotency-key retention:** `https://docs.stripe.com/api/idempotent_requests` (Days 8, 26).
- **GitHub Actions majors:** the latest releases of `actions/checkout` and `actions/setup-node` (Day 9's listing and this repo's `.github/workflows/deploy.yml`).
- **Node.js LTS line:** `https://nodejs.org/en/about/previous-releases` (the deploy workflow's `node-version`).
- **Toolchain:** `npm outdated` and `npm audit` should both come back clean.

### Step 3 — Apply Surgical Updates Only Where Reality Changed (~5 min)
1. Update `MARKET_PULSE.md` with the new `Last Refreshed` date, updated numbers, and a one-row entry in **Section 3 (Weekly Refresh Changelog)**.
2. Only touch Playbook27 chapter files when an interview format, AI policy, framework/protocol version, or salary band meaningfully shifted (most commonly **Days 1, 8, 84, 86, 87, 88, 89**).
3. Keep personal job-search notes, real-name story banks, and employer-specific applications strictly in your private local `CAREER_STRATEGY.md` outside this repo.

### Step 4 — Sync Roadmap, Audit All 90 Days & Deploy (~2 min)
```bash
python3 scripts/weekly_refresh.py --sync-roadmap
npm run build
python3 scripts/weekly_refresh.py --audit
git status
git add -A && git commit -m "Weekly refresh (YYYY-MM-DD): update market pulse & loop policies" && git push origin main
```
GitHub Actions (`.github/workflows/deploy.yml`) builds, runs the same audit, and publishes `dist/` to `https://aharita.github.io/playbook27/` within ~30 seconds.

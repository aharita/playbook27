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
  5. Zero leaked raw Markdown backticks (`` `foo` ``) in HTML prose (use `<code class="inline-code">`).
  6. Exactly **5 custom inline SVGs** with `<figcaption>`, `>= 2` responsive tables, `.nutshell-box`, retention Q&As, further-reading links, and standard `.day-complete-box` (`data-day="N"`) per chapter.
  7. **Strict Zero PII & Zero External CDNs:** Never commit personal names, contact details, past employer names, or private career notes to this public repository.

---

## 2. 15-Minute Weekly Refresh Protocol

Run this routine once a week (e.g., Sunday evening or Monday morning — works great with a recurring `/schedule` automation):

### Step 1 — Pull Fresh Live ATS Job-Market Data (~15 sec)
```bash
python3 scripts/weekly_refresh.py --scrape-market
```
This queries public Greenhouse, Ashby, and Lever job boards across 50+ US tech/AI/scale-up employers, computes fresh US EM/Staff skill frequencies, remote share, and disclosed base salary ranges, and saves a timestamped snapshot in `/tmp/playbook27_market_snapshot.json` while printing the delta vs. `MARKET_PULSE.md`.

### Step 2 — Spot-Check Fast-Moving Official Interview Policies (~5 min)
Verify whether any major employer changed its official AI-in-interview, RTO, or loop-format rules:
- **Meta:** `https://www.metacareers.com/hiring-process/` (CoderPad AI models, design interview tooling)
- **Anthropic:** `https://www.anthropic.com/candidate-ai-guidance` (official candidate AI usage policy)
- **Shopify:** `https://www.shopify.com/careers/candidate-guide` (Life Story, IDE+AI pair programming, remote policy)
- **Amazon:** `https://atoz.amazon/en-us/jobs/hiring-process/interview-prep/software-development-manager`
- **Google / Stripe / Toast:** Check 1–2 live US EM postings for in-person/remote and real-time AI statements.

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
GitHub Actions (`.github/workflows/deploy.yml`) builds and publishes `dist/` to `https://aharita.github.io/playbook27/` within ~30 seconds.

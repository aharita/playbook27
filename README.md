# Playbook27 — The 2027 Technical Generalist (90-Day Study eBook)

A complete, self-contained **90-day multi-page study eBook** for Engineering Managers who remain strong Software Engineers (keeping both **M1/M2 Technical EM** and **L6/L7 Staff IC** doors open). Each day targets about an hour of study (roughly 50–70 minutes; [ROADMAP.md](./ROADMAP.md) lists the current time per chapter). Every daily chapter includes deep first-principles explanations, **5 custom inline SVG visuals** (450 total), responsive trade-off tables, build-time syntax-highlighted code, an inline coding block, a rapid retention check, and local progress persistence — with **zero external CDNs**.

- **Live eBook:** https://aharita.github.io/playbook27/
- **90-Day Curriculum & Fast-Track Map:** [ROADMAP.md](./ROADMAP.md)
- **Full 90-Day Topic & Concept Map:** [TOPIC_MAP.md](./TOPIC_MAP.md)
- **Live US EM/Staff Market Benchmarks & AI Interview Policies:** [MARKET_PULSE.md](./MARKET_PULSE.md)
- **Architecture & Weekly Refresh Protocol:** [WEEKLY_REFRESH.md](./WEEKLY_REFRESH.md)

## Reader Experience
- **6 Eye-Friendly Reading Themes + Auto:** Kindle Sepia, Forest Sage, Tokyo Night, Nord Frost, Gruvbox Warm, and Catppuccin Mocha (defaulting Auto light → Sepia, Auto dark → Tokyo Night).
- **Upgraded Left & Center Navigation:** Collapsible 9-part chapter accordion with live `/` search filter, per-part completion badges, Focus Mode (`[`), mobile slide-out chapter drawer, sticky center reading bar with compositor scroll progress, dynamic "On This Page" section outline, and `Alt+←`/`Alt+→` chapter stepping.
- **Live `Aa` Display & Layout Controls:** Zero-FOUC `localStorage`-persisted sliders for **Font Size** (`13–24px`), **Line Height** (`1.35–2.20`), **Reading Width** (`540–1200px`), **Vertical Height & Spacing** (`0.65×–1.55×`), **Code Font Size** (`11–18px`), Typeface (`Sans`/`Serif`/`Mono`), Alignment (`Left`/`Justify`), and 1-click presets (`Kindle`, `Standard`, `Compact`, `Wide`).

## Local Development & Weekly Maintenance

```bash
npm install                            # Node 22 or newer (CI builds on Node 26 Active LTS)
npm run build                          # Compiles dist/ + validates all 90 chapters
npm run dev                            # Serves http://127.0.0.1:8765/ with hot reload

python3 scripts/weekly_refresh.py --audit          # Full 90-day HTML/SVG/Python-AST/PII audit
python3 scripts/weekly_refresh.py --sync-roadmap   # Sync honest study times & live links in ROADMAP.md + TOPIC_MAP.md
python3 scripts/weekly_refresh.py --sync-topic-map # Regenerate TOPIC_MAP.md (single-file 90-day topic & concept index)
python3 scripts/weekly_refresh.py --scrape-market  # Pull fresh US EM/Staff ATS market snapshot
```

## Repository Structure
- `parts/day-01.html` … `parts/day-90.html` — 90 self-contained daily chapters (~360k+ prose words, 450 SVGs, every Python block syntax-checked and copy-paste runnable)
- `shell.html` & `src/styles.css` — Responsive reader shell, 6 themes, `⌘K` offline full-book search, Active-Recall Quiz Mode (`hidden="until-found"`), Copy-Code buttons, mock countdown timers, collapsible navigation, and `Aa` typography/layout controls
- `build.js` — Static multi-page builder with build-time `highlight.js`, Tailwind v4 minification, and automated quality gates
- `scripts/weekly_refresh.py` — Repeatable audit, `ROADMAP.md` / `TOPIC_MAP.md` synchronizer, and public ATS market-pulse scraper
- `.github/workflows/deploy.yml` — Builds, runs the 90-chapter audit, and publishes `dist/` to GitHub Pages on every push to `main` (a failed audit blocks the deploy)

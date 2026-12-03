# The 2027 Technical Generalist — 90-Day Self-Contained Study eBook

## 1. User Profile & Core Goal (Public-Safe Generic Framing — Never Commit PII/Employer Names)
- **Reader Profile:** Veteran Engineering Manager (~20 yrs software engineering) with deep hands-on strength across full-stack web/offline-first React & TypeScript PWAs, Ruby on Rails + Sidekiq, C#/.NET, PostgreSQL/PostGIS, Redis, AWS/Azure, mobile delivery, B2B event ingestion, SOC 2 compliance, and zero-downtime phased migrations.
- **Target Positioning (2027):** The **Π-Shaped Technical Generalist** keeping **Big Tech M1/M2 Technical EM** and **L6/L7 Staff/Principal IC** doors open simultaneously.
- **5 Deliberate Career Unlocks Woven Throughout Days 1–90:**
  1. **Production AI Systems** (evals, MCP/OAuth security, RAG ACLs, tokenomics, GPU/LLM gateways).
  2. **Hyper-Scale Distributed Systems** (bridging single-DB Rails/Postgres/Sidekiq mental models to 100K+ QPS sharding, replication lag, consensus, multi-region failover, and offline-first conflict sync).
  3. **Enterprise Cloud FinOps & P&L / Build-vs-Buy Modeling** (scaling infra retirements into multi-million-dollar compute, storage, egress, and GPU cost architecture).
  4. **3 AM High-Scale SRE & Observability** (user-journey SLOs, multi-window burn-rate alerts, OpenTelemetry tracing, load shedding, PRRs, and blameless postmortems).
  5. **Wider-Span Leadership (12–15+ / Managing Through Leads) & Transferability** (establishing cold credibility in a new org, delegating critical-path code, executive RFCs/6-pagers, and legacy sunsetting).
- **Stack Convention:** Production service/infra code in **TypeScript** (or SQL/YAML where natural); 20% coding blocks in **Python** (cleanest universal interview syntax) with inline dry-run traces and visual pointer diagrams.

---

## 2. Format & UI/UX Architecture (Complete 90-Day Edition)
1. **Sequential 90-Day Daily eBook (`Day 1` → `Day 90`, One Day Per Page):**
   - Multi-page static site (`index.html` Cover/TOC + `day-01.html` .. `day-90.html` with Previous/Next pagination), GitHub Pages–ready (self-contained Tailwind v4 `dist/styles.css` + build-time `highlight.js` syntax colors + `.nojekyll` + `.github/workflows/deploy.yml`, zero external CDN).
   - **1-Hour Daily Pace (80% Reading / 20% Inline Coding), Comprehensive-in-a-Nutshell:** Every day is 100% self-contained right on that single page (`>= 1,650` pure prose words, targeting `~1,850–2,500` words + **exactly 5 custom inline SVGs** + `>= 2` responsive tables + annotated syntax-colored code + 20% Python coding block + 3-minute rapid retention check + optional further reading links + 1 native `localStorage` completion checkbox).
2. **Zero Collapsible Content Inside Chapters:**
   - **Never** use `<details>` or `<summary>` inside `parts/day-NN.html` (enforced by `build.js`). Every chapter concept, diagram, code block, and Q&A stays directly visible on the page.
3. **Calm, Eye-Friendly Reader Shell (`shell.html` + `src/styles.css`):**
   - **6 Low-Glare Reading Themes + Auto:** Kindle Sepia, Forest Sage, Tokyo Night, Nord Frost, Gruvbox Warm, and Catppuccin Mocha (defaulting Auto light → Sepia, Auto dark → Tokyo Night).
   - **Upgraded Left & Center Navigation:** Collapsible 9-part sidebar accordion with live `/` chapter search filter, per-part completion counts, desktop Focus Mode (`[`), mobile `<dialog>` chapter drawer, single-row sticky center topbar with scroll progress bar, dynamic "On This Page" section outline, and Prev/Next stepper (`Alt+←/→`).
   - **Live `Aa` Display & Layout Controls:** Instant zero-FOUC persisted adjustments for Font Size (`13–24px`), Line Height (`1.35–2.20`), Reading Width (`540–1200px`), Vertical Height & Spacing (`0.65×–1.55×`), Code Font Size (`11–18px`), Typeface (`Sans`/`Serif`/`Mono`), Alignment (`Left`/`Justify`), and 1-click reading presets (`Kindle`, `Standard`, `Compact`, `Wide`).

---

## 3. Verified 2026–2027 Research & Source Baseline
- **AI Adoption vs. Trust & 2026 Market Reality (171 Live US EM Postings Audited Dec 2026 + DORA/Stack Overflow):** ~89.5% of live US EM postings require AI/LLM fluency, 69% system design, 61.4% hands-on coding, 37.4% compliance/SOC 2, and 33.3% are remote-eligible; only 0.6% require managing managers (M2/Director track). DORA's 5th metric (**Deployment Rework Rate**) paired with **DX Core 4** guards against "tokenmaxxing."
- **Verified Official Career-Site Loops & AI Policies (Collected Dec 2026):**
  - *Meta (M1/M2, E5/E6):* Built-in CoderPad AI assistant (Claude, ChatGPT, Gemini, Meta models) expected in **both coding AND Mermaid Markdown Design interviews** (zero external AI); plus Project Retrospective and People/XFN.
  - *Google (L6/L7):* In-person onsite interviews required on most US EM postings; strict no-AI technical rounds; L6 EM PR Code Review, 2 large-scale System Designs (90m at L7), cross-org strategy, Googliness & Leadership, blind HC.
  - *Amazon (SDM, PE):* 60-min tech screen (30m LP + 30m Design) → **Writing Assessment (2 days before loop)** → five 55-min rounds across System Design, TPM/Product, Operational Excellence, People, and STAR across 16 LPs + Bar Raiser.
  - *Microsoft (M4/M5 SEM):* Explicit `3 days / week in-office` work site, pragmatic coding, Azure/AI platform architecture, Growth Mindset, and executive "As-Appropriate" (AA) round.
  - *Shopify (Remote - Americas):* Fast 30-day loop with **Life Story**, hands-on **pair programming in your own IDE using AI**, and Systems Design (reflexive AI usage mandate).
  - *Anthropic:* Official Candidate AI Guidance — AI encouraged for resume/prep, **strictly no AI** in live interviews/take-homes unless permitted; Colab/CodeSignal coding (docs lookup allowed), high-agency safety & research-infra alignment.
  - *Stripe & Remote Scale-Ups (Toast, Samsara, Vanta, Coinbase, Plaid, Procore):* Practical Bug Squash & API Integration rounds, financial idempotency, React/TS/Rails/Go full-stack player-coach depth (note: Toast strictly bans real-time AI in interviews).

---

## 4. Modular 9-Part Architecture (Complete — 90 Days Live in `parts/day-01.html` .. `parts/day-90.html`)
Every day lives in its own file (`parts/day-01.html` through `parts/day-90.html`) and compiles via `npm run build` (`node build.js`) into the self-contained multi-page GitHub Pages site in `dist/` (deployed automatically via `.github/workflows/deploy.yml` to `https://aharita.github.io/playbook27/`). See `ROADMAP.md` for the complete 90-day chapter index across Parts I–IX.

---

## 5. Maintenance & Verification Commands

```bash
# Build all 90 daily pages + Cover/TOC + minified Tailwind CSS bundle into dist/
npm run build

# Run local hot-reload preview server at http://127.0.0.1:8765/
node server.js
```

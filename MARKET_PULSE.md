# Playbook27 — Live Market Pulse & 2026–2027 Interview Loop Matrix

**Last Refreshed:** `2026-12-19`  
**Refresh Cadence:** Weekly (see [WEEKLY_REFRESH.md](./WEEKLY_REFRESH.md) and `python3 scripts/weekly_refresh.py --scrape-market`)  
**Scope:** Public, anonymized US Engineering Manager & Staff SWE market benchmarks from live ATS job boards (Greenhouse, Ashby, Lever) and official company career pages.

---

## 1. Empirical Skill Demand (`n = 172` Live US Engineering-Management Postings Across 40 Companies)

| Requirement / Signal | Postings | Share | Playbook27 Chapters |
|---|---:|---:|---|
| **Hiring & talent calibration** | 159 | **92.4%** | Day 84 |
| **AI / LLM fluency or delivery** | 145 | **84.3%** | Parts I & V (Days 1–9, 41–50) |
| **Performance mgmt & coaching** | 132 | **76.7%** | Days 71, 74–75, 80, 82 |
| **System design & architecture** | 122 | **70.9%** | Parts II–V (Days 11–50) |
| **Hands-on / coding credibility** | 91 | **52.9%** | Part VI + Daily Coding Blocks |
| **On-call / incident command** | 76 | **44.2%** | Days 7, 9, 18, 61–63, 66, 70, 89 |
| **AI tools in engineering workflow** | 69 | **40.1%** | Days 2, 8, 58, 72 |
| **Cross-functional alignment** | 68 | **39.5%** | Days 73, 76–78 |
| **Payments / FinTech** | 61 | **35.5%** | Days 26, 34, 52, 56, 89 |
| **Compliance / SOC 2** | 50 | **29.1%** | Days 4, 19, 47, 53, 67 |
| **Remote-eligible** | 44 | **25.6%** | Days 1, 71, 85–86 |
| **Python** | 36 | **20.9%** | Universal Coding Track (Days 1–90) |
| **Go** | 26 | **15.1%** | Part VI Concurrency (Days 54–55) |
| **TypeScript / React** | 22 / 15 | **12.8% / 8.7%** | Days 14, 24, 68 |
| **Manages other managers** | 9 | **5.2%** | M2 / Director Track only (Day 71) |
| **Engineering metrics / DORA** | 2 | **1.2%** | Days 2, 72 |

- **Modal People-Management Tenure:** `2–3 years` (`56 / 103` postings specifying tenure).
- **Disclosed US Base Salary Median (`n = 145` postings, base pay only before bonus & equity):** **`$239,000` (low) – `$329,400` (high)**.
- **How to read this:** a share is the fraction of postings whose text mentions the signal, after dropping legal, pay and benefits boilerplate. The patterns are `MARKET_SIGNALS` in `scripts/weekly_refresh.py`. A mention is not a hard requirement, so chapters quote these rounded ("about 85%").

---

## 2. Official AI-in-Interview & Work-Mode Matrix (Verified `2026-12-05`)

Work mode, AI policy and pay come from official career pages and live postings. Signature rounds are compiled from candidate reports and are not published by the employers, so confirm them with the recruiter.

| Employer | Official Work Mode | Official Live Interview AI Policy | Signature Rounds | Verified US Base Range (+ Bonus/Equity) |
|---|---|---|---|---|
| **Meta** | Onsite / Hybrid | **Built-In AI Expected:** CoderPad AI (Claude, ChatGPT, Gemini, Meta models) in **both coding & Mermaid Markdown design**; zero external AI | Split Coding, AI Brownfield, Product/ML Arch, Project Retro, People | `$184k–$257k` (M1) · `$219k–$301k` (M2) |
| **Google** | Hybrid / Onsite (**in-person interviews "in most instances"**) | No AI allowance published; treat live rounds as **No-AI** | 2 Large-Scale Designs (90m L7), Live EM PR Code Review, Cross-Org Strategy, G&L, Blind HC | `$207k–$300k` (+20% bonus target) |
| **Amazon** | Onsite | No AI rule on the official prep pages; treat the live loop as **No-AI**; pre-loop Writing Assessment discussed live | 60m Screen → **Writing Assessment (2d pre-loop)** → five 55m rounds (Design, TPM/Prod, Ops, People, 16 LPs + Bar Raiser) | `$184.9k–$250.2k` (+ sign-on & RSUs) |
| **Microsoft** | **3 days / week in-office** (some teams 4) | Team-dependent (Azure + AI eval/deploy preferred) | Pragmatic Coding, Cloud/AI Arch, Growth Mindset, Executive AA Round | `$119.8k–$234.7k` (M4) · `$142.8k–$274.8k` (M5); Bay/NYC `$160.2k–$261k` · `$188k–$304.2k` |
| **Shopify** | **Remote - Americas** | **AI Expected in Own IDE:** *"hands-on pair programming interview in your own IDE using AI"* | Fast loop (*"be ready to interview within the week"*): **Life Story**, IDE Pair Programming with AI, Systems Design | Flex Comp (custom cash/equity mix) |
| **Stripe** | At least 50% of each month in-office (select Remote US/CA roles) | Confirm per stage (practical craft focus) | Real-Repo Bug Squash, API Integration from Docs, Financial Idempotency Design, Written Rigor | `$236k–$354k` (EM) · `$258.6k–$387.8k` (ML EM) |
| **Anthropic** | SF / Seattle / NYC (select Remote-Friendly) | **Strict No-AI Live (`Jul 2025` official guide):** Encouraged for resume/prep; banned in live rounds & take-homes unless permitted | Colab/CodeSignal (docs lookup OK), Systems/Eval Scale, High-Agency Safety & Collaboration | `$320k–$485k` (most EM roles) · up to `$850k` (Inference / Research infra) |
| **OpenAI** | SF / Hybrid | Practical systems & streaming velocity | State Machines / Debugging, Inference/API Architecture, High-Velocity Execution | `$293k–$445k` (most EM roles) · up to `$555k` (specialist) |
| **Toast** | **Remote - US** (Zone A/B/C) | **Strict No Real-Time AI** (`careers.toasttab.com/ai-in-hiring`) | Full-Stack Player-Coach (React + JVM), Multi-Product API Design, Leadership | `$193k–$309k` (Zone A) · `$168k–$269k` (Zone B) · `$151k–$242k` (Zone C) |
| **Samsara** | **Remote - US / Canada** | Standard technical/EM loop; AI product delivery valued | Full-Stack (React/TS/Go/Python), Architecture Review, People/Delivery | `$162k–$290k` (Sr. Manager) |
| **Remote Scale-Up Peers** | **Remote - US** | Varies by team — always confirm 72h prior | Practical coding, PR review, Postgres/distributed architecture, SOC 2/ownership | `$189k–$340k` (Airbnb, Affirm, Coinbase, Vanta, Mercury, Grafana, Reddit, Discord) · Plaid (hybrid SF/NYC) `$216k–$400k` |

---

## 3. Weekly Refresh Changelog

| Date | What Changed | Playbook27 Chapters Updated |
|---|---|---|
| `2026-12-19` | Refreshed live ATS pulse (`n = 172` US EM postings across 40 companies; AI tools in engineering workflow crossed **40.1%**; `$239k–$329.4k` median disclosed US base; 25.6% remote-eligible); bumped CI/docs to **Node.js 26 Active LTS** and `highlight.js 11.13.0` (0 vulns); added precision notes on flagship `0.05×` cache reads, MCP `Mcp-Method`/`Mcp-Name` + `MRTR`, and Stripe API v2 30-day idempotency retention. | Days 3, 4, 9, 26 + `.github/workflows/deploy.yml`, `README.md`, `package.json` |
| `2026-12-14` | Refreshed live ATS pulse (`n = 177` US EM postings across 41 companies; modal `2–3 yr` tenure; `$239k–$325k` median disclosed US base; 24.9% remote-eligible) and closed all 6 2027 topic-review gaps (`A2A`/MCP `Tasks` & `Skills`, EU AI Act `Art. 50` + `Dec 2, 2027` Annex III / ISO 42001 / `ZDR`, OTel `gen_ai.*`, async `git worktree` coding fleets + merge queues, test-time compute economics, and Part VIII remote / junior-ladder / IDP playbooks). | Days 2, 4, 6, 7, 8, 19, 42, 43, 44, 47, 58, 63, 67, 71, 74, 76, 83, 84 + `TOPIC_MAP.md` + `ROADMAP.md` |
| `2026-12-05` | Scraper rebuilt and its method pinned (`MARKET_SIGNALS`): dead boards removed, structured pay fields used, non-US and non-software roles excluded. Section 1 re-run on 195 postings; shares are **not comparable** with the `2026-12-02` row (Go was over-counted at 37.4%, managing managers under-counted at 0.6%). Section 2 re-verified on official pages: Amazon and Google publish no AI-in-interview rule, Shopify's "Destination 90", "Craft Assessment" and "30-day loop" could not be confirmed and were removed, Microsoft bands split by level. | Days 1, 86, 89 (numbers now quoted rounded) |
| `2026-12-02` | Initial baseline from 171 live US EM postings (46 companies) + official career-page audit (Meta CoderPad Mermaid+AI design, Anthropic official no-AI live policy, Shopify Remote-Americas IDE+AI loop, Amazon 5×55m + 2d writing assessment, Microsoft 3d/wk office, Toast strict no-AI rule, US base bands). | Days 1, 8, 86, 87, 89 + `ROADMAP.md` honest study times |

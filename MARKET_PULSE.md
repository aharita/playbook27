# Playbook27 — Live Market Pulse & 2026–2027 Interview Loop Matrix

**Last Refreshed:** `2026-12-02`  
**Refresh Cadence:** Weekly (see [WEEKLY_REFRESH.md](./WEEKLY_REFRESH.md) and `python3 scripts/weekly_refresh.py --scrape-market`)  
**Scope:** Public, anonymized US Engineering Manager & Staff SWE market benchmarks from live ATS job boards (Greenhouse, Ashby, Lever) and official company career pages.

---

## 1. Empirical Skill Demand (`n = 171` Live US EM Postings Across 46 Companies)

| Requirement / Signal | Postings | Share | Playbook27 Chapters |
|---|---:|---:|---|
| **AI / LLM fluency or delivery** | 153 | **89.5%** | Parts I & V (Days 1–9, 41–50) |
| **Hiring & talent calibration** | 146 | **85.4%** | Day 84 |
| **Performance mgmt & coaching** | 133 | **77.8%** | Days 76–78, 82 |
| **System design & architecture** | 118 | **69.0%** | Parts II–V (Days 11–50) |
| **Hands-on / coding credibility** | 105 | **61.4%** | Part VI + Daily Coding Blocks |
| **Cross-functional alignment** | 80 | **46.8%** | Days 73, 75, 79–80 |
| **Compliance / SOC 2** | 64 | **37.4%** | Days 4, 47, 56 |
| **On-call / incident command** | 64 | **37.4%** | Days 7, 9, 61–70, 89 |
| **Go (highest backend language)** | 64 | **37.4%** | Part VI Concurrency (Day 56) |
| **AI tools in engineering workflow** | 58 | **33.9%** | Days 2, 8, 72 |
| **Remote-eligible** | 57 | **33.3%** | Days 1, 85–86 |
| **Engineering metrics / DORA** | 29 | **17.0%** | Days 2, 72, 74 |
| **Python** | 26 | **15.2%** | Universal Coding Track (Days 1–90) |
| **Payments / FinTech** | 25 | **14.6%** | Days 26, 34, 88–89 |
| **TypeScript / React** | 20 / 16 | **11.7% / 9.4%** | Days 14, 67–68 |
| **Managing managers required** | 1 | **0.6%** | M2 / Director Track only (Day 71) |

- **Modal People-Management Tenure:** `2–3 years` (`56 / 97` postings specifying tenure).
- **Disclosed US Base Salary Median (`n = 139` postings, base pay only before bonus & equity):** **`$250,000` (low) – `$330,000` (high)**.

---

## 2. Official AI-in-Interview & Work-Mode Matrix (Verified `2026-12-02`)

| Employer | Official Work Mode | Official Live Interview AI Policy | Signature Rounds | Verified US Base Range (+ Bonus/Equity) |
|---|---|---|---|---|
| **Meta** | Onsite / Hybrid | **Built-In AI Expected:** CoderPad AI (Claude, ChatGPT, Gemini, Meta models) in **both coding & Mermaid Markdown design**; zero external AI | Split Coding, AI Brownfield, Product/ML Arch, Project Retro, People | `$184k–$257k` (M1) · `$219k–$301k` (M2) |
| **Google** | Hybrid / Onsite (**in-person interviews required**) | **Strict No-AI** live technical rounds | 2 Large-Scale Designs (90m L7), Live EM PR Code Review, Cross-Org Strategy, G&L, Blind HC | `$207k–$300k` (+20% bonus target) |
| **Amazon** | Onsite | **No-AI live loop**; pre-loop Writing Assessment discussed live | 60m Screen → **Writing Assessment (2d pre-loop)** → five 55m rounds (Design, TPM/Prod, Ops, People, 16 LPs + Bar Raiser) | `$184.9k–$250.2k` (+ sign-on & RSUs) |
| **Microsoft** | **3 days / week in-office** | Team-dependent (Azure + AI eval/deploy preferred) | Pragmatic Coding, Cloud/AI Arch, Growth Mindset, Executive AA Round | `$119.8k–$274.8k` US (`$160.2k–$304.2k` Bay/NYC) |
| **Shopify** | **Remote - Americas** (+ Destination 90) | **AI Expected in Own IDE:** *"hands-on pair programming in your own IDE using AI"* | Fast 30-day loop: **Life Story**, Craft Assessment, IDE Pair Programming, Systems Design | Flex Comp (custom cash/equity mix) |
| **Stripe** | 50% in-office (select Remote US/CA roles) | Confirm per stage (practical craft focus) | Real-Repo Bug Squash, API Integration from Docs, Financial Idempotency Design, Written Rigor | `$236k–$354k` (EM) · `$258.6k–$387.8k` (ML EM) |
| **Anthropic** | SF / Seattle / NYC (select Remote-Friendly) | **Strict No-AI Live (`Jul 2025` official guide):** Encouraged for resume/prep; banned in live rounds & take-homes unless permitted | Colab/CodeSignal (docs lookup OK), Systems/Eval Scale, High-Agency Safety & Collaboration | `$320k–$485k` (Platform/Enterprise) · `$405k–$850k` (Infra/Research) |
| **OpenAI** | SF / Hybrid | Practical systems & streaming velocity | State Machines / Debugging, Inference/API Architecture, High-Velocity Execution | `$293k–$445k` (Core/API) · `$510k–$536k` (Exp) |
| **Toast** | **Remote - US** (Zone A/B/C) | **Strict No Real-Time AI** (`careers.toasttab.com/ai-in-hiring`) | Full-Stack Player-Coach (React + JVM), Multi-Product API Design, Leadership | `$193k–$309k` (Zone A) · `$151k–$242k` (Zone C) |
| **Samsara** | **Remote - US / Canada** | Standard technical/EM loop; AI product delivery valued | Full-Stack (React/TS/Go/Python), Architecture Review, People/Delivery | `$155k–$290k` |
| **Remote Scale-Up Peers** | **Remote - US / Global** | Varies by team — always confirm 72h prior | Practical coding, PR review, Postgres/distributed architecture, SOC 2/ownership | `$189k–$310k` (Airbnb, Affirm, Coinbase, Vanta, Mercury, Grafana, Plaid `$264k–$400k`) |

---

## 3. Weekly Refresh Changelog

| Date | What Changed | Playbook27 Chapters Updated |
|---|---|---|
| `2026-12-02` | Initial baseline from 171 live US EM postings (46 companies) + official career-page audit (Meta CoderPad Mermaid+AI design, Anthropic official no-AI live policy, Shopify Remote-Americas IDE+AI loop, Amazon 5×55m + 2d writing assessment, Microsoft 3d/wk office, Toast strict no-AI rule, US base bands). | Days 1, 8, 86, 87, 89 + `ROADMAP.md` honest study times |

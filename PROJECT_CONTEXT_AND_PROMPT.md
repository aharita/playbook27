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

## 2. Format & Strict UI/UX Rules (Hard Requirements)
1. **Sequential 90-Day Daily eBook (`Day 1` → `Day 90`, One Day Per Page):**
   - Multi-page static site (`index.html` Cover/TOC + `day-01.html` .. `day-90.html` with Previous/Next pagination), GitHub Pages–ready (self-contained Tailwind v4 `dist/styles.css` + build-time `highlight.js` syntax colors + `.nojekyll` + `.github/workflows/deploy.yml`, zero external CDN).
   - **1-Hour Daily Pace (80% Reading / 20% Inline Coding), Comprehensive-in-a-Nutshell:** Every day is 100% self-contained right on that single page (~48 min deep reading + ~12 min inline coding block, ~2,000–2,800 words + 2–3 custom SVG visuals + tables + annotated syntax-colored code + dry-run traces + 3-minute retention check) with zero mandatory external chores:
     1. **In a Nutshell** (4-bullet executive summary at the top),
     2. **3–4 Custom SVG Visuals Per Day** (every day mixes data charts/curves/Pareto graphs, architecture or security diagrams, and a visual algorithm/memory diagram for the 20% coding block),
     3. **Deep First-Principles Reading, Trade-Off Tables & Failure Postmortems** (80% of the hour),
     4. **Inline 20% Coding Block (~12 min)** (annotated syntax-highlighted algorithm/pattern + dry-run trace + senior follow-up right on the page),
     5. **3-Minute Rapid Retention Check** (3 crisp Q&As directly visible—zero `<details>`),
     6. **Optional Further Reading Links** (2–3 quiet authoritative links at the bottom ONLY if extending the topic),
     7. **1 Native Completion Checkbox** (`Mark Day N Complete`, persisted in `localStorage`).
2. **ZERO Collapsible Panels:**
   - **Never** use `<details>` or `<summary>` drawers that require clicking to open. Every word, diagram, code block, and rubric must be directly visible on the page.
3. **ZERO Cluttered Controllers:**
   - No sliders, no track-switcher buttons, no radar controls, no filter pills.
   - The **only** interactive inputs are the **90 native completion checkboxes** (one per Day, saved automatically to `localStorage` with a live `X / 90` progress bar, a `"Next up: Jump to Day N"` link, and a quiet two-click reset link in the footer).
4. **Spacious Book-Reader Typography & Layout:**
   - Book-reader layout with a clean sticky left sidebar TOC (`scroll-target-group: auto` + `IntersectionObserver` scrollspy fallback) and a calm `max-w-[740px]` (`65ch` prose measure) reading column.
   - `1.0625rem` (`17px`) fluid/rem typography, `1.75` unitless line-height, `text-wrap: balance` on headings, `text-wrap: pretty` on body copy, generous whitespace, numbered SVG figures & code listings, zero nested-boxes-inside-boxes clutter.
   - Semantic CSS variables (light/dark adaptive) + standalone fallback tokens if opened directly in a regular browser outside Antigravity.

---

## 3. Verified 2026–2027 Research & Source Baseline
- **AI Adoption vs. Trust (Stack Overflow 2026 & DORA 2025/2026):** ~85–90% daily AI adoption, ~6.6% blind trust on high-stakes code. AI is an amplifier—DORA added a 5th metric, **Deployment Rework Rate**, paired with **DX Core 4** (Speed, Effectiveness, Quality, Impact) to prevent "tokenmaxxing" (measuring raw LOC or token burn).
- **Org Flattening:** EM spans widened from 6–8 to 12–15+ direct reports; pure coordinator/Jira managers are compressed while technical/player-coach EMs command top compensation.
- **Verified 2026–2027 Big Tech & AI Interview Loops (10 Employers):**
  - *Meta (M1/M2, E5/E6):* Split coding (1 traditional no-AI + 1 ~60m 3-panel CoderPad brownfield AI round with chat-only AI), Feed/ML or Product Architecture design, Project Retrospective, People Management.
  - *Google (L6/L7):* In-person onsite components returned; L6 EM PR Code Review round, 2 internet/AI-scale System Designs (90m at L7), RRK, multi-year cross-org strategy, Googliness & Leadership.
  - *Amazon (SDM, PE):* Cost/Ops/3 AM-heavy AWS System Design scored via LPs, pre-onsite written narrative essay, 16 LPs, Bar Raiser.
  - *Microsoft (L63–L66 EM/PE):* Team-driven loop, pragmatic coding, Azure/enterprise maintainability & security, Growth Mindset, 100-day plans, executive "As-Appropriate" (AA) round.
  - *Apple (EM/ICT5+):* Decentralized 4–8 round team loops (no central committee), **Privacy by Design**, strict memory/battery/bandwidth constraints, HW/SW craft.
  - *NVIDIA (EM/Systems):* High-bar hands-on systems authenticity (C++/memory layout/multithreading/OS, GPU compute & distributed training clusters, perf profiling).
  - *Anthropic & OpenAI:* High-agency multi-file repos, concurrency/security, LLM inference/KV-cache/RAG/evals architecture, safety & researcher alignment.
  - *Stripe & Series B–D Scale-ups:* Multi-stage practical parsers/state machines, real-repo Bug Squash, idempotent ledgers, unit economics & player-coach execution.
- **Verified Up-to-Date Editions Synthesized Into the Book:**
  - *Designing Data-Intensive Applications, 2nd Edition* (Feb 2026, Kleppmann & Riccomini — Ch. 6 Replication, Ch. 7 Sharding, Ch. 8 Transactions, Ch. 10 Consensus, Ch. 12 Stream Processing).
  - *AI Engineering* (2025, Chip Huyen), Anthropic's *Building Effective Agents* & *Effective Context Engineering for AI Agents*, and Hamel Husain & Shreya Shankar's *Error-Analysis-First AI Evals*.
  - *NeetCode 250* core patterns (taught inline with dry-run traces & visual pointer diagrams—zero required external visits).

---

## 4. Modular 9-Part Architecture (Balanced for Big Tech + AI — 90 Days, 1 File Per Day)
Each day lives in `parts/day-XX.html` (~2,000–2,700 pure prose words, 4–5 custom SVGs, 2–3 tables, syntax-highlighted code, 20% inline coding block, retention check, optional links) and compiles via `npm run build` (`build.js`) into multi-page GitHub Pages output in `dist/` (deployed at `https://aharita.github.io/playbook27/`):

- **Part I (Days 1–10) · AI-Native Engineering, Big Tech Ops & Strategy Foundations:** 10-company loops & leveling (Day 1), SDD/Fitness Functions/Topologies (Day 2), Context Engineering & GPU KV-Cache Math (Day 3), MCP Security/OAuth 2.1/MicroVMs (Day 4), Production AI Evals/Online Drift/`pass^k` (Day 5), AI Tokenomics + Cloud FinOps Cost Audits (Day 6), Resilient Clients + 3 AM SRE/SLOs/Error Budgets/Load Shedding (Day 7), Google EM Code Review + Meta 3-Panel Brownfield AI Coding (Day 8), Red-Teaming + Rollout Ladders + Google/Amazon PRRs & Blameless Postmortems (Day 9), Executive RFCs, Amazon 6-Pagers, Legacy Sunsetting & Conway's Law Strategy (Day 10) + Hash Maps, Sliding Windows & Two Pointers.
- **Part II (Days 11–20) · Storage Engines, Replication, Sharding & Low-Level Systems:** B-Trees/LSM/Vector ANN + Hybrid Search, OS Page Cache/Memory/Concurrency Primitives (NVIDIA/Apple/Core Infra), Replication Lag Anomalies, Multi-Leader & Leaderless Quorums, Sharding/Consistent Hashing, Hot-Key Salting/Singleflight Stampedes, Multi-Region Active-Active Failover & Privacy-by-Design Data Residency + Two-Pointer/Prefix/Window mastery.
- **Part III (Days 21–30) · Transactions, Distributed Consensus, Async Reliability & Stateful Design:** Isolation Levels/MVCC/Write Skew, Pessimistic vs Optimistic Locking, Raft/Paxos/Fencing Tokens, Transactional Outbox & CDC, Atomic Idempotency Keys & Ledger Accounting, Backpressure/Queues/DLQs, Capacity Math & Latency Budgets + 9 Stateful Data Structure Designs (LRU, LFU, Time-KV, Trie, Snapshot Array, Rate Limiter, Twitter).
- **Part IV (Days 31–40) · Classic Internet-Scale Architectures & Trees/BST Mastery:** Full Worked Blueprints (#1 Ticketmaster Flash Sale, #2 Global Social Feed Fan-Out, #3 Distributed Job Scheduler & Cron, #4 Multi-Region Payment Ledger & Idempotency, #5 Real-Time Analytics / Heavy Hitters + Count-Min Sketch) with 3 AM Ops + Cloud FinOps cost breakdowns + Complete Trees & BST Mastery (8 patterns + visual diagrams).
- **Part V (Days 41–50) · Modern AI/ML Infrastructure Architectures & Graph Mastery:** Full Worked AI Blueprints (#6 Enterprise Permissioned Hybrid RAG & ACL Filtering, #7 Multi-Tenant LLM Gateway & Token Rate Limiter, #8 Durable Multi-Step AI Agent Orchestrator & MicroVM Sandboxes, #9 GPU Training Data Ingestion & Checkpointing Pipeline, #10 Real-Time Semantic Search & Personalization) + Complete Graph Algorithms Mastery (BFS/DFS, Kahn's Topo Sort, Union-Find, Dijkstra, MST).
- **Part VI (Days 51–60) · Brownfield Coding, Code Review Deep Dives, Concurrency & Intervals/Heaps:** Deep multi-file code review workshops (Distributed Cache Races, Payment/Ledger Bugs, Memory Leaks, Auth/Crypto Flaws), Concurrency/Lock-Free/Thread-Pool Architecture (Apple/NVIDIA/Go/Java/Python), Stripe-style Staged API/Rule Engine Walkthroughs + Intervals & Heaps Mastery.
- **Part VII (Days 61–70) · Practical Coding Craft, Debugging Systems & Binary Search / Stacks / DP:** Production debugging playbooks (CPU flamegraphs, heap dumps, tail-latency p99 tracing, connection pool starvation), API Design & Backward Compatibility, Testing Pyramid & Chaos Engineering + Binary Search on Answer Space, Monotonic Stacks & Core 1D Dynamic Programming.
- **Part VIII (Days 71–80) · Flattened Org Leadership, Business ROI, Talent Density & Staff Alignment:** Operating with 12–15+ Direct Reports, DX Core 4 × DORA 5 Metrics & Preventing "Tokenmaxxing," Business ROI & Headcount P&L Accountability, Eliminating Hero-Engineer Silos & Succession Planning, Skill-vs-Will Underperformance & 30-Day PIP Playbook, Breaking Staff IC Deadlocks, Pushing Back on Product Scope Creep & Microsoft 100-Day Plans.
- **Part IX (Days 81–90) · Executive Stories, Hiring Loops, Negotiation & Full Calibration Mocks:** 12 Worked S-C-A-R-R Executive Stories mapped to Amazon 16 LPs / Google Googliness / Meta People / Apple Craft, Designing Modern AI-Era Hiring Loops, Dual-Track Resume & Compensation Negotiation, and 3 Full End-to-End Simulated Big Tech + AI Calibration Mocks (Meta M1/E6, Google L6/L7, Amazon SDM / Anthropic EM).

---

## 5. Copy-Paste Continuation Prompt (For New Sessions in This Workspace)

```text
Read PROJECT_CONTEXT_AND_PROMPT.md and shell.html in this workspace first.
We are building the 90-Day Self-Contained Study eBook ("The 2027 Technical Generalist") part by part so every single Day (Day 1 through Day 90) has full, self-contained textbook depth—teaching 100% of the concepts, SVG diagrams, worked code, architecture trade-offs, and exercises directly inside that Day's entry.

Strict rules:
- Zero <details>/<summary> collapsible panels (everything directly visible).
- Zero noisy controllers/sliders/filter pills (only 1 completion checkbox per Day, persisted in localStorage).
- Spacious, calm book-reader typography.

Check which files already exist in parts/, write the next 10-day part (e.g., parts/part-01-days-01-10.html) with deep textbook explanations, SVG diagrams, and code listings, and run `node build.js` to update dist/ebook-90-days.html.
```

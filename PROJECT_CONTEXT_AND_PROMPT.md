# The 2027 Technical Generalist — 90-Day Self-Contained Study eBook

## 1. User Profile & Core Goal
- **Reader:** An Engineering Manager who is also a strong hands-on Software Engineer.
- **Target Positioning (2027):** The **Π-Shaped Technical Generalist** ("Jack of All Trades, Master of Architecture & Execution") — broad working fluency across AI-native engineering, practical coding/debugging, code review, 80/20 DSA, and modern engineering metrics, anchored by deep mastery in **Distributed + AI System Architecture** and **High-Leverage Engineering Execution**. Keeps Technical EM, Player-Coach EM, Staff IC, and Head of Engineering doors open simultaneously.
- **Existing Subscription:** Reader already has **NeetCode** access (NeetCode 250 + System Design + Databases + AI Engineering). Pair coding exercises with NeetCode problem numbers, while **teaching 100% of the concepts, templates, architectures, code walkthroughs, and EM frameworks directly inside each Day** so external books are optional.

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
- **2026–2027 Interview Loops:**
  - *Meta (M1/M2, E6):* Multi-file AI-enabled CoderPad + modified classics, scale System Design, Project Retrospective, People Management.
  - *Google (L6/L7):* Internal Gemini coding pilots + EM Code Review round (Correctness → Security → Perf → Tests → Coaching tone), Internet-scale System Design, Leadership + architecture history.
  - *Amazon (SDM, PE):* Written narrative assessment, Cost/Ops-heavy System Design, 16 LPs, Bar Raiser.
  - *Anthropic & OpenAI:* High-agency multi-file repos, concurrency/security, LLM inference/KV-cache/RAG/evals architecture, safety & researcher alignment.
  - *Stripe & Series B–D Scale-ups:* Multi-stage practical parsers/state machines, real-repo Bug Squash, idempotent architecture, player-coach execution.
- **Verified Up-to-Date Editions Synthesized Into the Book:**
  - *Designing Data-Intensive Applications, 2nd Edition* (Feb 2026, Kleppmann & Riccomini — Ch. 6 Replication, Ch. 7 Sharding, Ch. 8 Transactions, Ch. 10 Consensus, Ch. 12 Stream Processing).
  - *AI Engineering* (2025, Chip Huyen), Anthropic's *Building Effective Agents* & *Effective Context Engineering for AI Agents* ("context rot" & prompt-cached layered context), and Hamel Husain & Shreya Shankar's *Error-Analysis-First AI Evals*.
  - *NeetCode 250* (57 curated high-ROI problems) + *NeetCode System Design*.

---

## 4. Modular 9-Part Architecture (Work by Parts — Zero Timeouts!)
Each part lives in `parts/part-XX.html` (10 complete, textbook-depth Days per file) and compiles via `node build.js` into `dist/ebook-90-days.html`:

- **Part 1 (Days 1–10):** The 2027 Landscape, Spec-Driven Development, Context Engineering, MCP Tool Servers, Error-Analysis Evals, Tokenomics & Building the `PR-Guard` Capstone (+ 6 core Hash Map / Sliding Window problems).
- **Part 2 (Days 11–20):** Storage Engines (B-Tree, LSM, Vector HNSW + BM25 Hybrid), Replication, Consistency Anomalies, Sharding, Hot-Key Salting & Stampedes (+ 8 Two-Pointer / Sliding Window / Prefix Sum problems).
- **Part 3 (Days 21–30):** Transactions, Isolation Levels, Write Skew, Locking, Transactional Outbox, Atomic Idempotency Keys, Backpressure & Latency Math (+ 9 Stateful Data Structure Design problems: LRU, Time-KV, Trie, Twitter, Snapshot Array).
- **Part 4 (Days 31–40):** Full Worked Classic Architectures (#1 Ticketmaster Flash Sale, #2 Global Feed Fan-Out, #3 Distributed Job Scheduler & Rate Limiter) + Complete Trees & BST Mastery (8 problems + full templates).
- **Part 5 (Days 41–50):** Full Worked AI Architectures (#4 Enterprise Permissioned Hybrid RAG, #5 Multi-Tenant LLM Gateway & Token Limiter, #6 Durable Multi-Step Agent Orchestrator) + Complete Graph Algorithms Mastery (10 problems: BFS, Kahn's Topo Sort, Union-Find, Dijkstra).
- **Part 6 (Days 51–60):** AI-Enabled Coding Protocol, Masterclass in Annotated EM Code Reviews (Concurrency, IDOR, SQLi, Retry Storms, Leaks) + Intervals & Heaps Mastery (7 problems).
- **Part 7 (Days 61–70):** Binary Search on Answer Space, Monotonic Stacks, Basic 1D Dynamic Programming (9 problems) + Multi-Stage Stripe-Style Practical Coding Walkthroughs & Real-Repo Bug Squashing.
- **Part 8 (Days 71–80):** Flattened Org Operating System (12–15+ reports, DACI), DX Core 4 × DORA 5 Metrics, Skill-vs-Will Underperformance & 30-Day PIP Playbook, Breaking Staff IC Deadlocks, Pushing Back on Scope Creep & Strategic Narrative Memos.
- **Part 9 (Days 81–90):** Complete 12 Worked S-C-A-R-R Executive Stories, Modern Hiring Rubric Design, Positioning/Resume Framing, Pre-Interview Warmup Sheet & 3 Full Simulated Calibration Mock Scripts.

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

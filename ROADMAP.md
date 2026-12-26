# Playbook27 — Complete 90-Day Curriculum Map

**Live eBook:** https://aharita.github.io/playbook27/  
**Edition Status:** Complete `90/90` chapters (`~367,314` pure prose words · `6,634` code lines · `450` custom inline SVGs) · Synced `2026-12-26`  
**Realistic Pacing:** All **`90/90`** chapters are complete (`50–68 min` active study guide per day, median `50 min`; **`90/90`** run `50–70 min`). The three full calibration mocks (Days 87–89) pair a concise study guide with **`3–4 hours`** of timed practice using built-in round countdown timers.  
**Market Pulse & Weekly Refresh:** See [MARKET_PULSE.md](./MARKET_PULSE.md) and [WEEKLY_REFRESH.md](./WEEKLY_REFRESH.md).

---

## Fast-Track Study Overlays (Don't Wait Until Day 71 If Interviewing Soon)

- **Active EM Track (Offer-Deciders First):** Start with **Days 1, 2, 8, 51, 58, 71–78, 81–89** (people/leadership, live PR review, AI-enabled rounds, S-C-A-R-R stories, comp negotiation, and mocks), then cover core architecture (**Days 7, 11–16, 21–28, 31–38, 41–47**).
- **Staff / Principal IC Track:** Start with **Days 1–9, 11–30, 31–50, 51–68, 81–89** (storage, consensus, internet/AI-scale blueprints, concurrency, production debugging, and negotiation).
- **Linear 90-Day Mastery Track:** Follow Day 1 → Day 90 sequentially and finish with Day 90's Readiness Audit, 7-Day Cognitive Taper, and First-90-Day Launch Plan.
- **Forward Deployed Overlay (Third Door):** Read **Days 1 and 85** for the evidence and the positioning, then **Days 2–6, 8, 9, 19, 41, 43, 47, 49, 53, 58, 67, 73, 77, 81–83**, then the fourteen-day plan for the gaps in the overlay section below. The EM / Staff target does not change.

---

## Forward Deployed Overlay (What the 90 Days Already Cover, and a Fourteen-Day Plan for the Gaps)

A forward deployed engineer works inside a customer's organization and ships there. Openings rose 4.6× in the year to October 2026, to about 1,500 against about 65,000 in software engineering (Day 1, Table 1.6). This overlay opens that door with chapters you would study anyway. Sources and pay bands are in [MARKET_PULSE.md](./MARKET_PULSE.md), Section 3.

| What the role asks for | Chapters that cover it |
| :--- | :--- |
| The case for the role, and how to position for it | Days 1, 85 |
| Turning an ambiguous request into a spec with acceptance criteria | Days 2, 77 |
| Building with models: context, tools and MCP, retrieval, agents | Days 3, 4, 41, 43 |
| Evaluations the customer agrees to as the acceptance test | Days 5, 49 |
| Guardrails, red-teaming and a safe rollout | Days 9, 47 |
| The customer's security review: data residency, auth, SOC 2 and ISO evidence | Days 19, 53, 67 |
| Cost and return of a deployment | Days 6, 73 |
| Working fast in unfamiliar code with a coding agent | Days 8, 58 |
| Stories told in the first person, with the customer's reason | Days 81–83 |

**The fourteen-day plan for the gaps.** Eight things are what the role adds and what no chapter teaches: discovery, scoping and pricing, demo craft, the customer's environment, running production with the customer, executive communication, the services-or-product decision, and leading such a team. The plan is a proposal built from the research behind this overlay and has not been tested. The times are estimates and total about 28 hours. Run every day on one case: a real, messy process you know well, with a colleague playing the customer on days 3, 7, 11 and 12. For ten days, merge days 1 and 2, 3 and 4, 6 and 7, 8 and 9.

| Day | Focus | Read | Make | Time |
| :--- | :--- | :--- | :--- | :--- |
| 1 | What the role is and is not | The Pragmatic Engineer on forward deployed engineers; OpenAI's own account | A checklist for telling a product-feeding role from a delivery role, and a 90-second answer to "why this role" | 1.5 h |
| 2 | The economics | a16z, *Services-Led Growth* and *The Palantirization of Everything*, read as a pair | A verdict on two target employers: does field work feed the product? | 1.5 h |
| 3 | Discovery: asking | Peter Cohan, *Doing Discovery* (2022) | Notes from a 45-minute mock discovery call on your case | 2 h |
| 4 | Discovery: framing | Latent Space on forward deployed practice | A one-page problem statement (baseline, target, owner, decision date) and one decomposition drill spoken aloud | 2 h |
| 5 | Scoping and contracting | Peter Block, *Flawless Consulting*, 4th ed. (2023), contracting chapters | A two-page scope with evaluation thresholds as acceptance criteria, a list of what is out, and a written reply to a scope-creep request | 2.5 h |
| 6 | Demo: build | None | A working prototype for that scope, built in one timed session on realistic synthetic data | 3 h |
| 7 | Demo: deliver | Peter Cohan, *Great Demo!*, 3rd ed. (2023) | A recorded seven-minute demo to a colleague playing a sceptical operations director | 1 h |
| 8 | Customer environment: identity and network | SCIM (RFC 7643 and 7644); a cloud provider's private connectivity documentation | Single sign-on and provisioning working against a free identity-provider tenant; one deployment diagram in three variants (vendor-hosted, customer network, air-gapped) | 2.5 h |
| 9 | Customer environment: security review | AICPA Trust Services Criteria; ISO/IEC 42001:2023; your model vendor's data-retention documentation | A completed security questionnaire for the demo: location, retention, training use, sub-processors, deprovisioning, audit logging | 2 h |
| 10 | Messy data | Palantir's Ontology documentation | An entity model for the case with rules for resolving duplicates; one drill debugging unfamiliar code, reading all of it first | 2 h |
| 11 | Production with the customer | Days 5 and 49 of this book; Jeff Hiatt, *ADKAR* (2006) | A 30-case golden set labelled with your colleague, agreed pass thresholds, a one-page return model with a measured baseline, an adoption plan for the first 20 users | 2.5 h |
| 12 | Executive communication | Barbara Minto, *The Pyramid Principle* | A one-page brief with the answer first, a bad-news role-play, and one past project retold customer outcome first with explicit "I" lines | 2 h |
| 13 | Product loop and leading the team | First Round Review on hiring forward deployed engineers | Three field notes written as product requirements (generalize, configure or refuse); a staffing plan for three engagements with five engineers | 2 h |
| 14 | Capstone | OpenAI's and Anthropic's published interview guidance | A full mock loop with a partner (decomposition, demo, scope defence, values) and a written gap list | 2 h |

**Loop practice.** Reported loops keep a practical coding stage and add a no-code decomposition of a customer problem, work in an unfamiliar codebase, and a take-home build with a recorded walkthrough. A values or hiring-manager round often decides. Practice the decomposition aloud: user, data, constraint and measure of success before any design. Ask the recruiter which rounds apply and whether AI tools are allowed. Round details are candidate reports, mostly from one prep publisher, and no loop for the manager role is documented.

---

## Progress Overview

| Part | Days | Theme | Status |
| :--- | :--- | :--- | :--- |
| **Part I** | Days 1–10 | AI-Native Engineering, Big Tech Ops & Strategy Foundations | **Live** (`10/10`) |
| **Part II** | Days 11–20 | Storage Engines, Replication, Sharding & Low-Level Systems | **Live** (`10/10`) |
| **Part III** | Days 21–30 | Transactions, Consensus, Async Reliability & Stateful Design | **Live** (`10/10`) |
| **Part IV** | Days 31–40 | Classic Internet-Scale Architectures & Trees/BST Mastery | **Live** (`10/10`) |
| **Part V** | Days 41–50 | Modern AI/ML Infrastructure Architectures & Graph Mastery | **Live** (`10/10`) |
| **Part VI** | Days 51–60 | Brownfield Code Reviews, Concurrency & Intervals/Heaps | **Live** (`10/10`) |
| **Part VII** | Days 61–70 | Production Debugging, API Craft & Dynamic Programming | **Live** (`10/10`) |
| **Part VIII** | Days 71–80 | Flattened Org Leadership, ROI, Talent Density & Staff Alignment | **Live** (`10/10`) |
| **Part IX** | Days 81–90 | Executive Stories, Hiring Loops, Negotiation & Full Mocks | **Live** (`10/10`) |

---

## Part I · AI-Native Engineering, Big Tech Ops & Strategy Foundations (Days 1–10)

- [x] **[Day 1](https://aharita.github.io/playbook27/day-01.html):** The 2027 Engineering Shift, Π-Shaped Positioning & Modern Interview Loops — *Coding: LC #1 Two Sum & LC #49 Group Anagrams* `(~65 min (53m read · 12m code))`
- [x] **[Day 2](https://aharita.github.io/playbook27/day-02.html):** Spec-Driven Development (SDD), Agent Governance & Machine-Verifiable Invariants — *Coding: LC #347 Top K Frequent Elements* `(~55 min (39m read · 16m code))`
- [x] **[Day 3](https://aharita.github.io/playbook27/day-03.html):** Context Engineering, KV-Cache Prefix Economics & Defeating "Context Rot" — *Coding: LC #238 Product of Array Except Self & LC #560 Subarray Sum Equals K* `(~55 min (31m read · 24m code))`
- [x] **[Day 4](https://aharita.github.io/playbook27/day-04.html):** Model Context Protocol (MCP), Indirect Prompt Injection & Least-Privilege Tool Jails — *Coding: LC #128 Longest Consecutive Sequence* `(~50 min (35m read · 15m code))`
- [x] **[Day 5](https://aharita.github.io/playbook27/day-05.html):** Production AI Evals: Error-Analysis-First, Binary Judges & CI Merge Gates — *Coding: LC #3 Longest Substring Without Repeating Characters* `(~50 min (32m read · 18m code))`
- [x] **[Day 6](https://aharita.github.io/playbook27/day-06.html):** AI Unit Economics, Tiered Model Routing & Enterprise Cloud FinOps Audits — *Coding: LC #424 Longest Repeating Character Replacement* `(~50 min (34m read · 16m code))`
- [x] **[Day 7](https://aharita.github.io/playbook27/day-07.html):** Resilient Distributed Clients, Structured Outputs & 3 AM High-Scale SRE — *Coding: LC #567 Permutation in String* `(~50 min (28m read · 22m code))`
- [x] **[Day 8](https://aharita.github.io/playbook27/day-08.html):** Google-Style EM Code Review, Meta 3-Panel AI Coding & Org Review SLAs — *Coding: LC #76 Minimum Window Substring* `(~60 min (39m read · 21m code))`
- [x] **[Day 9](https://aharita.github.io/playbook27/day-09.html):** Red-Teaming AI Systems, Safe Rollout Ladders, PRRs & Blameless Postmortems — *Coding: LC #15 3Sum* `(~50 min (37m read · 14m code))`
- [x] **[Day 10](https://aharita.github.io/playbook27/day-10.html):** Part I Synthesis: Executive RFCs, Amazon 6-Pagers, Legacy Sunsetting & EM Transferability — *Coding: LC #11 Container With Most Water* `(~50 min (41m read · 10m code))`

---

## Part II · Storage Engines, Replication, Sharding & Low-Level Systems (Days 11–20)

- [x] **[Day 11](https://aharita.github.io/playbook27/day-11.html):** Storage Engines (B-Trees vs. LSM-Trees), Disaggregated S3 Storage, Postgres MVCC & Vector ANN — *Coding: LC #42 Trapping Rain Water* `(~55 min (44m read · 10m code))`
- [x] **[Day 12](https://aharita.github.io/playbook27/day-12.html):** Low-Level Systems Fluency: CPU Caches, False Sharing, Memory Layout, Lock-Free Rings & io_uring — *Coding: LC #33 Search in Rotated Sorted Array* `(~50 min (37m read · 13m code))`
- [x] **[Day 13](https://aharita.github.io/playbook27/day-13.html):** Single-Leader Replication, WAL & Logical Streams, Lag Anomalies & Failover Hazards — *Coding: LC #153 Find Minimum in Rotated Sorted Array* `(~55 min (45m read · 12m code))`
- [x] **[Day 14](https://aharita.github.io/playbook27/day-14.html):** Multi-Leader & Offline-First Sync (CRDTs vs. PowerSync/Electric) & Dynamo Quorums (W + R > N) — *Coding: LC #875 Koko Eating Bananas* `(~55 min (41m read · 12m code))`
- [x] **[Day 15](https://aharita.github.io/playbook27/day-15.html):** Elastic Sharding, Consistent Hashing With Bounded Loads, Resharding & Secondary Indexes — *Coding: LC #74 Search a 2D Matrix* `(~50 min (37m read · 15m code))`
- [x] **[Day 16](https://aharita.github.io/playbook27/day-16.html):** Defeating Hot Keys & Cache Stampedes: Write Salting, Singleflight, XFetch & Valkey/Vitess Patterns — *Coding: LC #981 Time Based Key-Value Store* `(~50 min (36m read · 16m code))`
- [x] **[Day 17](https://aharita.github.io/playbook27/day-17.html):** Hybrid Search at Scale: BM25 + Dense Vectors, Reciprocal Rank Fusion (RRF) & Permissioned ACLs — *Coding: LC #4 Median of Two Sorted Arrays* `(~50 min (36m read · 14m code))`
- [x] **[Day 18](https://aharita.github.io/playbook27/day-18.html):** Multi-Region Active-Active Failover, AWS Cell-Based Architecture & Blast-Radius Isolation — *Coding: LC #239 Sliding Window Maximum* `(~50 min (39m read · 11m code))`
- [x] **[Day 19](https://aharita.github.io/playbook27/day-19.html):** Privacy by Design (Apple/EU Bar): GDPR Data Residency, Envelope Encryption & Crypto-Shredding — *Coding: LC #739 Daily Temperatures* `(~50 min (38m read · 12m code))`
- [x] **[Day 20](https://aharita.github.io/playbook27/day-20.html):** Part II Synthesis: Scaling From Single-DB Monolith to a 100K+ QPS Global Data Platform — *Coding: LC #84 Largest Rectangle in Histogram* `(~50 min (37m read · 12m code))`

---

## Part III · Transactions, Consensus, Async Reliability & Stateful Design (Days 21–30)

- [x] **[Day 21](https://aharita.github.io/playbook27/day-21.html):** ACID Isolation Levels Deep Dive: Read Committed, Snapshot Isolation (MVCC), Phantom Reads & Write Skew — *Coding: LC #146 LRU Cache* `(~60 min (33m read · 25m code))`
- [x] **[Day 22](https://aharita.github.io/playbook27/day-22.html):** Concurrency Control: Pessimistic Locks, Optimistic CAS, Materializing Conflicts & Deadlock Prevention — *Coding: LC #460 LFU Cache* `(~68 min (33m read · 35m code))`
- [x] **[Day 23](https://aharita.github.io/playbook27/day-23.html):** Distributed Consensus (Raft & Paxos), Linearizability vs. Serializability, Leader Leases & Fencing Tokens — *Coding: LC #1146 Snapshot Array* `(~60 min (38m read · 21m code))`
- [x] **[Day 24](https://aharita.github.io/playbook27/day-24.html):** Distributed Transactions: Two-Phase Commit (2PC) Failure Modes vs. Saga Orchestration & Temporal — *Coding: LC #208 Implement Trie (Prefix Tree)* `(~65 min (30m read · 36m code))`
- [x] **[Day 25](https://aharita.github.io/playbook27/day-25.html):** Event-Driven Reliability: The Transactional Outbox Pattern, Debezium CDC & Solving Dual-Write Corruption — *Coding: LC #211 Design Add and Search Words Data Structure* `(~55 min (30m read · 27m code))`
- [x] **[Day 26](https://aharita.github.io/playbook27/day-26.html):** Exactly-Once Semantics Myth: Atomic Idempotency Keys, Double-Entry Ledgers & Webhook Deduplication — *Coding: LC #380 Insert Delete GetRandom O(1)* `(~50 min (30m read · 20m code))`
- [x] **[Day 27](https://aharita.github.io/playbook27/day-27.html):** Message Brokers & Stream Processing: Kafka KRaft, KIP-848 Rebalancing, Backpressure & Poison-Pill DLQs — *Coding: LC #355 Design Twitter* `(~50 min (33m read · 17m code))`
- [x] **[Day 28](https://aharita.github.io/playbook27/day-28.html):** Distributed Rate Limiters: Token Bucket, Sliding Window, GCRA & Atomic Redis Lua Scripts — *Coding: LC #362 Design Hit Counter / Rate Limiter* `(~50 min (36m read · 14m code))`
- [x] **[Day 29](https://aharita.github.io/playbook27/day-29.html):** Distributed Unique IDs (Snowflake & UUIDv7), Clock Skew & Tail-Latency Budgets — *Coding: LC #155 Min Stack & LC #622 Design Circular Queue* `(~50 min (35m read · 15m code))`
- [x] **[Day 30](https://aharita.github.io/playbook27/day-30.html):** Part III Synthesis: Consistency & Async Reliability Decision Trees + Stateful Design Capstone — *Coding: LC #295 Find Median from Data Stream* `(~50 min (37m read · 11m code))`

---

## Part IV · Classic Internet-Scale Architectures & Trees/BST Mastery (Days 31–40)

- [x] **[Day 31](https://aharita.github.io/playbook27/day-31.html):** Blueprint #1: High-Contention Flash-Sale & Ticket Booking Engine — *Coding: LC #226 Invert Binary Tree & LC #104 Max Depth* `(~50 min (36m read · 12m code))`
- [x] **[Day 32](https://aharita.github.io/playbook27/day-32.html):** Blueprint #2: Global Social News Feed (Hybrid Fan-Out, Celebrity Pull & Two-Stage Ranking) — *Coding: LC #543 Diameter of Binary Tree & LC #110 Balanced Tree* `(~50 min (35m read · 15m code))`
- [x] **[Day 33](https://aharita.github.io/playbook27/day-33.html):** Blueprint #3: Distributed Job Scheduler & Durable Cron (Delay Queues, Leases & Zombie Reapers) — *Coding: LC #102 Binary Tree Level Order Traversal & LC #199 Right Side View* `(~60 min (33m read · 27m code))`
- [x] **[Day 34](https://aharita.github.io/playbook27/day-34.html):** Blueprint #4: Multi-Region Payment Ledger & Settlement Engine (Double-Entry ACID, Split-Plane Ledgers, Reconciliation & PCI) — *Coding: LC #235 LCA of BST & LC #236 LCA of Binary Tree* `(~50 min (26m read · 25m code))`
- [x] **[Day 35](https://aharita.github.io/playbook27/day-35.html):** Blueprint #5: Real-Time Analytics & Top-K Heavy Hitters (Count-Min Sketch, HyperLogLog, ClickHouse/Pinot & Watermarks) — *Coding: LC #98 Validate Binary Search Tree & LC #230 Kth Smallest in BST* `(~55 min (43m read · 13m code))`
- [x] **[Day 36](https://aharita.github.io/playbook27/day-36.html):** Blueprint #6: Real-Time Collaborative Editing & Presence (WebSockets, Sticky Gateways, CRDT/OT Sync & Heartbeat Storms) — *Coding: LC #105 Construct Binary Tree from Preorder & Inorder* `(~55 min (38m read · 17m code))`
- [x] **[Day 37](https://aharita.github.io/playbook27/day-37.html):** Blueprint #7: Global Notification & Push Fan-Out Platform (Priority Lanes, Provider Rate Limits, Quiet Hours & Deduplication) — *Coding: LC #124 Binary Tree Maximum Path Sum* `(~50 min (36m read · 14m code))`
- [x] **[Day 38](https://aharita.github.io/playbook27/day-38.html):** Blueprint #8: Geospatial Dispatch & Proximity Matching (Uber H3 Hexagons, Geohash, PostGIS & Moving-Object Updates) — *Coding: LC #297 Serialize and Deserialize Binary Tree* `(~50 min (35m read · 16m code))`
- [x] **[Day 39](https://aharita.github.io/playbook27/day-39.html):** Blueprint #9: Global File Sync & Deduplicated Media Pipeline (Content-Addressable Chunks, Presigned S3 URLs, CDN & Delta Sync) — *Coding: LC #212 Word Search II (Trie + Backtracking)* `(~50 min (33m read · 19m code))`
- [x] **[Day 40](https://aharita.github.io/playbook27/day-40.html):** Part IV Synthesis: The 45-Minute Big Tech System Design Pacing Rubric (Meta vs. Google vs. Amazon) & Complete Tree Pattern Map — *Coding: LC #450 Delete Node in a BST* `(~50 min (37m read · 11m code))`

---

## Part V · Modern AI/ML Infrastructure Architectures & Graph Mastery (Days 41–50)

- [x] **[Day 41](https://aharita.github.io/playbook27/day-41.html):** AI Blueprint #1: Enterprise Permissioned Hybrid RAG Platform (Ingestion Chunking, Incremental Indexing, Zanzibar ACL Sync & Citation Grounding) — *Coding: LC #200 Number of Islands & LC #695 Max Area of Island* `(~50 min (33m read · 19m code))`
- [x] **[Day 42](https://aharita.github.io/playbook27/day-42.html):** AI Blueprint #2: Multi-Tenant LLM Gateway & Token Rate Limiter (Streaming SSE, Semantic Caching, Multi-Provider Failover & Chargeback) — *Coding: LC #133 Clone Graph & LC #994 Rotting Oranges* `(~50 min (30m read · 20m code))`
- [x] **[Day 43](https://aharita.github.io/playbook27/day-43.html):** AI Blueprint #3: Durable Multi-Step AI Agent Orchestrator (Temporal State Machines, Firecracker Sandboxes, HITL & Checkpoints) — *Coding: LC #207 Course Schedule & LC #210 Course Schedule II (Kahn's Topo Sort)* `(~50 min (32m read · 16m code))`
- [x] **[Day 44](https://aharita.github.io/playbook27/day-44.html):** AI Blueprint #4: GPU Inference Serving at Scale (vLLM PagedAttention, SGLang RadixAttention, Continuous Batching & P/D Disaggregation) — *Coding: LC #417 Pacific Atlantic Water Flow* `(~50 min (35m read · 13m code))`
- [x] **[Day 45](https://aharita.github.io/playbook27/day-45.html):** AI Blueprint #5: GPU Training Data Ingestion, Distributed Checkpointing & Cluster Reliability (NVIDIA / Frontier Lab Bar) — *Coding: LC #684 Redundant Connection & LC #323 Connected Components (Union-Find)* `(~50 min (34m read · 14m code))`
- [x] **[Day 46](https://aharita.github.io/playbook27/day-46.html):** AI Blueprint #6: Real-Time Personalization, Two-Tower Retrieval & Feature Stores (Online/Offline Parity, Feast/Valkey & Feedback Loops) — *Coding: LC #743 Network Delay Time (Dijkstra)* `(~50 min (38m read · 10m code))`
- [x] **[Day 47](https://aharita.github.io/playbook27/day-47.html):** AI Blueprint #7: Enterprise Guardrails, PII Redaction Proxy & Real-Time Content Safety Pipeline (Shadow Classifiers & Latency Budgets) — *Coding: LC #787 Cheapest Flights Within K Stops (Bellman-Ford / Bounded BFS)* `(~50 min (38m read · 10m code))`
- [x] **[Day 48](https://aharita.github.io/playbook27/day-48.html):** AI Blueprint #8: Multimodal Voice & Video Real-Time AI Streaming (WebRTC, VAD Turn-Taking, Speculative Tool Calls & Sub-500ms E2E) — *Coding: LC #1584 Min Cost to Connect All Points (Prim/Kruskal MST)* `(~50 min (35m read · 16m code))`
- [x] **[Day 49](https://aharita.github.io/playbook27/day-49.html):** AI Blueprint #9: Continuous Model Evaluation, A/B Experimentation, Shadow Traffic & Fine-Tuning/Distillation ROI Pipeline — *Coding: LC #127 Word Ladder & LC #269 Alien Dictionary* `(~50 min (32m read · 18m code))`
- [x] **[Day 50](https://aharita.github.io/playbook27/day-50.html):** Part V Synthesis: AI Infrastructure Unit Economics, Latency Budgets & Complete Graph Algorithm Cheat Sheet — *Coding: LC #778 Swim in Rising Water (Dijkstra / Binary Search)* `(~50 min (38m read · 10m code))`

---

## Part VI · Brownfield Code Reviews, Concurrency & Intervals/Heaps (Days 51–60)

- [x] **[Day 51](https://aharita.github.io/playbook27/day-51.html):** Live Code Review Workshop #1: Auditing a Distributed Cache & Session Invalidation PR (Stale Reads, Races & Memory Leaks) — *Coding: LC #56 Merge Intervals & LC #57 Insert Interval* `(~50 min (35m read · 13m code))`
- [x] **[Day 52](https://aharita.github.io/playbook27/day-52.html):** Live Code Review Workshop #2: Auditing a Payment Webhook, Ledger & Outbox PR (Replay Attacks, Rounding & Non-Atomic Writes) — *Coding: LC #253 Meeting Rooms II & LC #435 Non-Overlapping Intervals* `(~50 min (35m read · 13m code))`
- [x] **[Day 53](https://aharita.github.io/playbook27/day-53.html):** Live Code Review Workshop #3: Auditing an Auth, OAuth/JWT & Multi-Tenant API PR (BOLA, Mass Assignment, SSRF & GraphQL DoS) — *Coding: LC #215 Kth Largest Element in an Array* `(~50 min (33m read · 17m code))`
- [x] **[Day 54](https://aharita.github.io/playbook27/day-54.html):** Concurrency Deep Dive #1: Threads, Async Event Loops (Node/Python 3.14t), Goroutines & Backpressure Worker Pools — *Coding: LC #621 Task Scheduler* `(~50 min (35m read · 14m code))`
- [x] **[Day 55](https://aharita.github.io/playbook27/day-55.html):** Concurrency Deep Dive #2: Deadlocks, Livelocks, Priority Inversion, Reader-Writer Locks & Thread-Safe Rate Limiters — *Coding: LC #23 Merge K Sorted Lists* `(~50 min (36m read · 12m code))`
- [x] **[Day 56](https://aharita.github.io/playbook27/day-56.html):** Stripe-Style Practical Coding #1: Multi-Stage Protocol Parsers, FX Conversion Graphs & Deterministic State Machines — *Coding: LC #973 K Closest Points to Origin* `(~50 min (33m read · 15m code))`
- [x] **[Day 57](https://aharita.github.io/playbook27/day-57.html):** Stripe-Style Practical Coding #2: Bug Squash in an Unfamiliar Multi-File Repo (Reproduce → Bisect → Minimal Fix → Regression Test) — *Coding: LC #767 Reorganize String* `(~50 min (35m read · 13m code))`
- [x] **[Day 58](https://aharita.github.io/playbook27/day-58.html):** Brownfield AI Pair-Programming Mastery: Multi-File Refactoring, Invariant Checking & Prompting Without Losing Architectural Control — *Coding: LC #502 IPO (Two-Heap Greedy)* `(~50 min (37m read · 11m code))`
- [x] **[Day 59](https://aharita.github.io/playbook27/day-59.html):** High-Leverage Refactoring & Strangler Patterns in Code: Feature Flags, Scientist-Style Dual-Run Diffing & Safe Deletion — *Coding: LC #1851 Minimum Interval to Include Each Query* `(~55 min (33m read · 20m code))`
- [x] **[Day 60](https://aharita.github.io/playbook27/day-60.html):** Part VI Synthesis: The Senior EM Code Review Calibration Rubric & Complete Heap / Interval Decision Matrix — *Coding: LC #218 The Skyline Problem* `(~50 min (36m read · 12m code))`

---

## Part VII · Production Debugging, API Craft & Dynamic Programming (Days 61–70)

- [x] **[Day 61](https://aharita.github.io/playbook27/day-61.html):** Production Debugging Playbook #1: Diagnosing CPU Spikes & Tail-Latency p99 Regressions (eBPF Flamegraphs, Lock Contention & GC Pauses) — *Coding: LC #70 Climbing Stairs & LC #198 House Robber* `(~55 min (43m read · 10m code))`
- [x] **[Day 62](https://aharita.github.io/playbook27/day-62.html):** Production Debugging Playbook #2: Hunting Memory Leaks, Heap Bloat & Connection-Pool Starvation (Node / JVM / Postgres / Redis) — *Coding: LC #213 House Robber II & LC #5 Longest Palindromic Substring* `(~55 min (42m read · 15m code))`
- [x] **[Day 63](https://aharita.github.io/playbook27/day-63.html):** Production Debugging Playbook #3: Distributed Tracing Forensics (N+1 Fan-Out, Retry Storms, Kubernetes DNS Stalls & Clock Drift) — *Coding: LC #322 Coin Change & LC #139 Word Break* `(~50 min (39m read · 13m code))`
- [x] **[Day 64](https://aharita.github.io/playbook27/day-64.html):** API Design & Backward Compatibility at Scale: REST vs. gRPC vs. GraphQL, Keyset Cursors, Idempotency & Zero-Breakage Versioning — *Coding: LC #300 Longest Increasing Subsequence* `(~50 min (37m read · 11m code))`
- [x] **[Day 65](https://aharita.github.io/playbook27/day-65.html):** Modern Testing Strategy & Contract Testing: The Testing Trophy, Ephemeral DB Branches, Pact, Property-Based Fuzzing & Hermetic CI — *Coding: LC #416 Partition Equal Subset Sum* `(~50 min (37m read · 13m code))`
- [x] **[Day 66](https://aharita.github.io/playbook27/day-66.html):** Chaos Engineering & Fault Injection Game Days: Brownout Latency, Dependency Blackholes, AZ Evacuations & Automated Verification — *Coding: LC #62 Unique Paths & LC #1143 Longest Common Subsequence* `(~50 min (36m read · 13m code))`
- [x] **[Day 67](https://aharita.github.io/playbook27/day-67.html):** Supply-Chain Security, SBOMs, Zero-Trust CI/CD & SOC 2 / ISO Automation Without Slowing Engineering Velocity — *Coding: LC #72 Edit Distance* `(~50 min (37m read · 12m code))`
- [x] **[Day 68](https://aharita.github.io/playbook27/day-68.html):** High-Performance Frontend & Offline PWA Architecture: Core Web Vitals (INP/LCP), SQLite WASM + OPFS, Optimistic UI & Conflict UX — *Coding: LC #309 Best Time to Buy and Sell Stock With Cooldown* `(~50 min (36m read · 13m code))`
- [x] **[Day 69](https://aharita.github.io/playbook27/day-69.html):** Linked Lists & Pointer Hygiene Sprint: Systems Invariants, Sentinel Nodes, Floyd Cycle Math & Zero-Bug In-Place Rewiring — *Coding: LC #206, #141, #143 Reorder List & #138 Copy Random List* `(~50 min (35m read · 15m code))`
- [x] **[Day 70](https://aharita.github.io/playbook27/day-70.html):** Part VII Synthesis: The 3 AM War-Room Triage Tree & Complete 1D / 2D / Interval Dynamic Programming Cheat Sheet — *Coding: LC #312 Burst Balloons / Interval DP* `(~60 min (46m read · 13m code))`

---

## Part VIII · Flattened Org Leadership, ROI, Talent Density & Staff Alignment (Days 71–80)

- [x] **[Day 71](https://aharita.github.io/playbook27/day-71.html):** Operating Effectively at 12–15+ Direct Reports: Managing Through Tech Leads, Tiered 1:1s, Skip-Level Pulses & Async Cadences — *Coding: LC #46 Permutations & LC #78 Subsets* `(~50 min (37m read · 13m code))`
- [x] **[Day 72](https://aharita.github.io/playbook27/day-72.html):** Measuring Engineering Performance Without "Tokenmaxxing": DX Core 4 × DORA 5 Dashboards & Executive QBRs — *Coding: LC #39 Combination Sum* `(~50 min (36m read · 12m code))`
- [x] **[Day 73](https://aharita.github.io/playbook27/day-73.html):** Business P&L, Headcount ROI & Annual Planning: 60 / 20 / 20 Capacity Allocation, Focus Factors & Securing Engineering Headcount — *Coding: LC #79 Word Search* `(~50 min (34m read · 14m code))`
- [x] **[Day 74](https://aharita.github.io/playbook27/day-74.html):** Eliminating Hero-Engineer Silos & Bus-Factor=1 Risk: Succession Pairing, On-Call Rotation Equity & Architectural Ownership Maps — *Coding: LC #131 Palindrome Partitioning* `(~50 min (35m read · 13m code))`
- [x] **[Day 75](https://aharita.github.io/playbook27/day-75.html):** Skill vs. Will Underperformance, Coaching Turnarounds & The Fair, Evidence-Based 30-Day PIP / Exit Playbook — *Coding: LC #51 N-Queens* `(~50 min (39m read · 13m code))`
- [x] **[Day 76](https://aharita.github.io/playbook27/day-76.html):** Partnering With & Unblocking Staff / Principal Engineers: Breaking Architectural Deadlocks, Escalation Hygiene & Shared Credit — *Coding: LC #53 Maximum Subarray & LC #55 Jump Game* `(~50 min (34m read · 14m code))`
- [x] **[Day 77](https://aharita.github.io/playbook27/day-77.html):** Stakeholder Management & Pushing Back on Executive Scope Creep: Data-Backed Trade-Off Menus Instead of Saying "No" — *Coding: LC #45 Jump Game II & LC #134 Gas Station* `(~50 min (34m read · 14m code))`
- [x] **[Day 78](https://aharita.github.io/playbook27/day-78.html):** Cross-Org Influence Without Authority, Post-Acquisition Integrations & Navigating Reorgs With Psychological Safety — *Coding: LC #846 Hand of Straights* `(~50 min (37m read · 13m code))`
- [x] **[Day 79](https://aharita.github.io/playbook27/day-79.html):** The First 100 Days Playbook: Listening Tour, Quick Operational Win, Strategy Co-Creation & Trust Building — *Coding: LC #136, #191, #338 Bit Manipulation Essentials* `(~50 min (35m read · 13m code))`
- [x] **[Day 80](https://aharita.github.io/playbook27/day-80.html):** Part VIII Synthesis: Executive Leadership Decision Matrices, Task-Relevant Maturity & Avoiding Micromanagement vs. Abdication — *Coding: LC #48 Rotate Image & LC #54 Spiral Matrix* `(~50 min (34m read · 14m code))`

---

## Part IX · Executive Stories, Hiring Loops, Negotiation & Full Mocks (Days 81–90)

- [x] **[Day 81](https://aharita.github.io/playbook27/day-81.html):** Executive Story Bank Part 1: Crafting 4 M1/M2 & L6/L7 S-C-A-R-R Stories (Ambiguity, Deadlines, Sev-1 Incident & 10x Scale) — *Coding: Timed Drill #1 (Arrays + Sliding Window)* `(~55 min (42m read · 14m code))`
- [x] **[Day 82](https://aharita.github.io/playbook27/day-82.html):** Executive Story Bank Part 2: Crafting 4 People & Org S-C-A-R-R Stories (Conflict, Coaching/PIP, Raising the Bar & Org Transformation) — *Coding: Timed Drill #2 (Binary Search + Monotonic Stack)* `(~50 min (38m read · 14m code))`
- [x] **[Day 83](https://aharita.github.io/playbook27/day-83.html):** Executive Story Bank Part 3: Final 4 Differentiator Stories (Real Failure, FinOps ROI, AI Governance & Sunsetting) + Complete 16-LP Matrix — *Coding: Timed Drill #3 (Trees + Graphs)* `(~50 min (38m read · 14m code))`
- [x] **[Day 84](https://aharita.github.io/playbook27/day-84.html):** Designing AI-Era Hiring Loops, Calibration Rubrics, Work-Sample Assessments & Closing Senior / Staff Talent — *Coding: Timed Drill #4 (Heaps + Intervals)* `(~55 min (39m read · 14m code))`
- [x] **[Day 85](https://aharita.github.io/playbook27/day-85.html):** Dual-Track Positioning (M1/M2 EM & L6/L7 Staff IC), Executive Resume Architecture & High-Signal Portfolio Framing — *Coding: Timed Drill #5 (Stateful Design + Concurrency)* `(~58 min (44m read · 14m code))`
- [x] **[Day 86](https://aharita.github.io/playbook27/day-86.html):** Compensation Mechanics & Multi-Offer Negotiation — *Coding: Timed Drill #6 (1D/2D DP)* `(~60 min (41m read · 20m code))`
- [x] **[Day 87](https://aharita.github.io/playbook27/day-87.html):** Full Simulated Calibration Mock #1 — Meta M1/M2 & E6 Loop `(~55 min guide · 3–4h live mock)`
- [x] **[Day 88](https://aharita.github.io/playbook27/day-88.html):** Full Simulated Calibration Mock #2 — Google L6/L7 EM Loop `(~55 min guide · 3–4h live mock)`
- [x] **[Day 89](https://aharita.github.io/playbook27/day-89.html):** Full Simulated Calibration Mock #3 — Amazon SDM / Anthropic / Stripe Loop `(~55 min guide · 3–4h live mock)`
- [x] **[Day 90](https://aharita.github.io/playbook27/day-90.html):** Playbook27 Final Readiness Audit, 7-Day Taper & Post-Offer 90-Day Launch `(~50 min (38m read · 14m code))`

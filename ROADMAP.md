# Playbook27 — Complete 90-Day Curriculum Roadmap

**Live eBook:** https://aharita.github.io/playbook27/  
**Daily Format:** ~1 hour/day (**80% deep reading + 20% inline coding**), ~2,000–2,700 pure prose words, 5 custom inline SVG visuals, 2–3 responsive trade-off tables, syntax-highlighted TypeScript/SQL/C++/Python listings, dry-run traces, 3-minute retention check, zero collapsible panels, zero external CDNs.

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
| **Part IX** | Days 81–90 | Executive Stories, Hiring Loops, Negotiation & Full Mocks | **In Progress** (`8/10`) |

---

## Part I · AI-Native Engineering, Big Tech Ops & Strategy Foundations (Days 1–10)

- [x] **Day 1:** The 2027 Π-Shaped Generalist & 10-Company Big Tech/AI Interview Loop Matrix — *Coding: LC #1 Two Sum & LC #49 Group Anagrams*
- [x] **Day 2:** Specification-Driven Development (SDD), Fitness Functions & DX Core 4 × DORA 5 — *Coding: LC #347 Top K Frequent Elements*
- [x] **Day 3:** Context Engineering, Prompt Caching & GPU KV-Cache Math — *Coding: LC #238 Product of Array Except Self & LC #560 Subarray Sum Equals K*
- [x] **Day 4:** Sandboxed MCP Security, OAuth 2.1 Scopes & MicroVM Isolation — *Coding: LC #128 Longest Consecutive Sequence*
- [x] **Day 5:** Production AI Evals, Error-Analysis Taxonomy, Online Drift & `pass^k` — *Coding: LC #3 Longest Substring Without Repeating Characters*
- [x] **Day 6:** AI Tokenomics, 3-Tier Routing, Enterprise Cloud FinOps Audits & Spend Kill Switches — *Coding: LC #424 Longest Repeating Character Replacement*
- [x] **Day 7:** Resilient Distributed Clients, Circuit Breakers, 3 AM SRE/SLOs, OTel & ICS Command — *Coding: LC #567 Permutation in String*
- [x] **Day 8:** Google-Style EM Code Review, Meta 3-Panel AI Brownfield Coding & Org Review SLAs — *Coding: LC #76 Minimum Window Substring*
- [x] **Day 9:** Red-Teaming AI Systems, Safe Rollout Ladders, Google/Amazon PRRs & Blameless Postmortems — *Coding: LC #15 3Sum*
- [x] **Day 10:** Part I Synthesis: Executive RFCs, Amazon 6-Pagers, Legacy Sunsetting & EM Transferability — *Coding: LC #11 Container With Most Water*

---

## Part II · Storage Engines, Replication, Sharding & Low-Level Systems (Days 11–20)

- [x] **Day 11:** Storage Engines (B-Trees vs. LSM-Trees), Disaggregated S3 Storage, Postgres MVCC & Vector ANN (`pgvector` HNSW vs. `pgvectorscale` DiskANN) — *Coding: LC #42 Trapping Rain Water*
- [x] **Day 12:** Low-Level Systems Fluency (NVIDIA/Apple/Google Bar): CPU Caches, False Sharing, Memory Layout, Lock-Free SPSC Rings & `io_uring` — *Coding: LC #33 Search in Rotated Sorted Array*
- [x] **Day 13:** Single-Leader Replication, WAL vs. Logical CDC Streams, Replication Lag Anomalies & Split-Brain Fencing — *Coding: LC #153 Find Minimum in Rotated Sorted Array*
- [x] **Day 14:** Multi-Leader & Offline-First Sync Engines (CRDTs vs. PowerSync/Electric) & Dynamo Quorums (`W + R > N`) — *Coding: LC #875 Koko Eating Bananas*
- [x] **Day 15:** Elastic Sharding, Consistent Hashing With Bounded Loads, Online Resharding & Local vs. Global Secondary Indexes — *Coding: LC #74 Search a 2D Matrix*
- [x] **Day 16:** Defeating Hot Keys & Cache Stampedes: Singleflight, XFetch, Jittered TTLs, Write Salting & Vitess `hot_row_protection` — *Coding: LC #981 Time Based Key-Value Store*
- [x] **Day 17:** Hybrid Search at Scale: BM25 + Dense Vectors, Reciprocal Rank Fusion (RRF), Cross-Encoder Reranking & Pre-Filtered Tenant ACLs — *Coding: LC #4 Median of Two Sorted Arrays*
- [x] **Day 18:** Multi-Region Active-Active Failover, AWS Cell-Based Architecture, Static Stability (Route 53 ARC) & Shuffle Sharding — *Coding: LC #239 Sliding Window Maximum*
- [x] **Day 19:** Privacy by Design (Apple/EU Bar): GDPR Data Residency Silos, AES-256-GCM Envelope Encryption, Crypto-Shredding & Local Differential Privacy — *Coding: LC #739 Daily Temperatures*
- [x] **Day 20:** Part II Synthesis: 5-Stage Evolution Ladder (1K → 1M+ QPS), 3-Minute Whiteboard Capacity Math & Monolith-to-Hyperscale Bridge — *Coding: LC #84 Largest Rectangle in Histogram*

---

## Part III · Transactions, Consensus, Async Reliability & Stateful Design (Days 21–30)

- [x] **Day 21:** ACID Isolation Levels Deep Dive: Read Committed, Snapshot Isolation (MVCC), Phantom Reads & Write Skew — *Coding: LC #146 LRU Cache*
- [x] **Day 22:** Concurrency Control: Pessimistic Locks (`SELECT FOR UPDATE`), Optimistic Concurrency (CAS/Versions), Serializable SSI & Deadlock Prevention — *Coding: LC #460 LFU Cache*
- [x] **Day 23:** Distributed Consensus (Raft & Paxos), Linearizability vs. Serializability, Leader Leases & Monotonic Fencing Tokens — *Coding: LC #1146 Snapshot Array*
- [x] **Day 24:** Distributed Transactions: Two-Phase Commit (2PC) Coordinator Failures vs. Saga Orchestration & Compensating Actions — *Coding: LC #208 Implement Trie (Prefix Tree)*
- [x] **Day 25:** Event-Driven Reliability: Transactional Outbox Pattern, Debezium CDC & Solving Dual-Write Corruption — *Coding: LC #211 Design Add and Search Words Data Structure*
- [x] **Day 26:** Exactly-Once Semantics Myth: Atomic Idempotency Keys, Double-Entry Ledger Accounting & Webhook Deduplication — *Coding: LC #380 Insert Delete GetRandom O(1)*
- [x] **Day 27:** Message Brokers & Stream Processing: Kafka Partition Ordering, Consumer Group Rebalancing, Backpressure & Poison-Pill DLQs — *Coding: LC #355 Design Twitter*
- [x] **Day 28:** Distributed Rate Limiters: Token Bucket, Leaky Bucket, Sliding Window Log/Counter & Redis Lua Atomic Scripts — *Coding: LC #362 Design Hit Counter / Rate Limiter*
- [x] **Day 29:** Distributed Unique ID Generators (Snowflake, UUIDv7, ULID), Clock Skew (NTP vs. TrueTime) & Latency Tail Budgets — *Coding: LC #155 Min Stack & LC #622 Design Circular Queue*
- [x] **Day 30:** Part III Synthesis: Consistency & Async Reliability Decision Trees + 10 Hardest Consensus/Transaction Probes — *Coding: LC #295 Find Median from Data Stream*

---

## Part IV · Classic Internet-Scale Architectures & Trees/BST Mastery (Days 31–40)

- [x] **Day 31:** Blueprint #1 — High-Contention Flash-Sale & Ticket Booking Engine (Inventory Holds, Waiting Rooms, FinOps & 3 AM Ops) — *Coding: LC #226 Invert Binary Tree & LC #104 Max Depth*
- [x] **Day 32:** Blueprint #2 — Global Social News Feed (Fan-Out-on-Write vs. Fan-Out-on-Read Hybrid for Celebrities + Ranking Cache) — *Coding: LC #543 Diameter of Binary Tree & LC #110 Balanced Tree*
- [x] **Day 33:** Blueprint #3 — Distributed Job Scheduler & Durable Cron (Delay Queues, Lease Heartbeats, Zombie Reaper & Idempotency) — *Coding: LC #102 Binary Tree Level Order Traversal & LC #199 Right Side View*
- [x] **Day 34:** Blueprint #4 — Multi-Region Payment Ledger & Settlement Engine (Double-Entry ACID, Stripe Idempotency, Reconciliation & PCI) — *Coding: LC #235 LCA of BST & LC #236 LCA of Binary Tree*
- [x] **Day 35:** Blueprint #5 — Real-Time Analytics & Top-K Heavy Hitters (Count-Min Sketch, HyperLogLog, ClickHouse/Pinot Streaming) — *Coding: LC #98 Validate Binary Search Tree & LC #230 Kth Smallest in BST*
- [x] **Day 36:** Blueprint #6 — Real-Time Collaborative Editing & Presence (WebSockets, Sticky Gateways, CRDT/OT Sync & Heartbeat Storms) — *Coding: LC #105 Construct Binary Tree from Preorder & Inorder*
- [x] **Day 37:** Blueprint #7 — Global Notification & Push Fan-Out Platform (Priority Queues, Provider Rate Limits, Preference Checks & Deduplication) — *Coding: LC #124 Binary Tree Maximum Path Sum*
- [x] **Day 38:** Blueprint #8 — Geospatial Dispatch & Proximity Matching (Geohash, Uber H3 Hexagons, PostGIS/Quadtrees & Moving-Object Updates) — *Coding: LC #297 Serialize and Deserialize Binary Tree*
- [x] **Day 39:** Blueprint #9 — Global File Sync & Deduplicated Media Pipeline (Content-Addressable Chunks, Presigned S3 URLs, CDN & Delta Sync) — *Coding: LC #212 Word Search II (Trie + Backtracking)*
- [x] **Day 40:** Part IV Synthesis: 45-Minute Big Tech System Design Pacing Rubric (Meta vs. Google vs. Amazon) & Tree Pattern Map — *Coding: LC #450 Delete Node in a BST*

---

## Part V · Modern AI/ML Infrastructure Architectures & Graph Mastery (Days 41–50)

- [x] **Day 41:** AI Blueprint #1 — Enterprise Permissioned Hybrid RAG Platform (Ingestion Chunking, Incremental Indexing, ACL Sync & Citation Grounding) — *Coding: LC #200 Number of Islands & LC #695 Max Area of Island*
- [x] **Day 42:** AI Blueprint #2 — Multi-Tenant LLM Gateway & Token Rate Limiter (Streaming SSE, Semantic Caching, Multi-Provider Failover & Chargeback) — *Coding: LC #133 Clone Graph & LC #994 Rotting Oranges*
- [x] **Day 43:** AI Blueprint #3 — Durable Multi-Step AI Agent Orchestrator (Temporal/Step State Machines, Tool Sandboxes, Human-in-the-Loop & Checkpoints) — *Coding: LC #207 Course Schedule & LC #210 Course Schedule II (Kahn's Topo Sort)*
- [x] **Day 44:** AI Blueprint #4 — GPU Inference Serving at Scale (vLLM PagedAttention, Continuous Batching, Prefix Sharing, Prefill/Decode Disaggregation) — *Coding: LC #417 Pacific Atlantic Water Flow*
- [x] **Day 45:** AI Blueprint #5 — GPU Training Data Ingestion, Distributed Checkpointing & Cluster Reliability (NVIDIA/Frontier Lab Bar) — *Coding: LC #684 Redundant Connection & LC #323 Connected Components (Union-Find)*
- [x] **Day 46:** AI Blueprint #6 — Real-Time Personalization, Two-Tower Retrieval & Feature Stores (Online/Offline Parity, Feast/Redis & Feedback Loops) — *Coding: LC #743 Network Delay Time (Dijkstra)*
- [x] **Day 47:** AI Blueprint #7 — Enterprise Guardrails, PII Redaction Proxy & Real-Time Content Safety Pipeline (Shadow Classifiers, Latency Budgets) — *Coding: LC #787 Cheapest Flights Within K Stops (Bellman-Ford / Bounded BFS)*
- [x] **Day 48:** AI Blueprint #8 — Multimodal Voice & Video Real-Time AI Streaming (WebRTC, VAD Turn-Taking, Speculative Tool Calls & Sub-500ms E2E) — *Coding: LC #1584 Min Cost to Connect All Points (Prim/Kruskal MST)*
- [x] **Day 49:** AI Blueprint #9 — Continuous Model Evaluation, A/B Experimentation, Shadow Traffic & Fine-Tuning/Distillation ROI Pipeline — *Coding: LC #127 Word Ladder & LC #269 Alien Dictionary*
- [x] **Day 50:** Part V Synthesis: AI Infrastructure Unit Economics, Latency Budgets & Complete Graph Algorithm Cheat Sheet — *Coding: LC #778 Swim in Rising Water (Dijkstra / Binary Search)*

---

## Part VI · Brownfield Coding, Deep Code Reviews, Concurrency & Heaps/Intervals (Days 51–60)

- [x] **Day 51:** Live Code Review Workshop #1 — Auditing a Distributed Cache & Session Invalidation PR (Stale Reads, Race Conditions & Memory Leaks) — *Coding: LC #56 Merge Intervals & LC #57 Insert Interval*
- [x] **Day 52:** Live Code Review Workshop #2 — Auditing a Payment Webhook, Ledger & Outbox PR (Replay Attacks, Rounding, Non-Atomic Writes) — *Coding: LC #253 Meeting Rooms II & LC #435 Non-Overlapping Intervals*
- [x] **Day 53:** Live Code Review Workshop #3 — Auditing an Auth, OAuth/JWT & Multi-Tenant GraphQL/REST API PR (BOLA, Mass Assignment, SSRF) — *Coding: LC #215 Kth Largest Element in an Array*
- [x] **Day 54:** Concurrency Deep Dive #1 — Threads, Async Event Loops (Node/Python), Goroutines & Backpressure Worker Pools — *Coding: LC #621 Task Scheduler*
- [x] **Day 55:** Concurrency Deep Dive #2 — Deadlocks, Livelocks, Priority Inversion, Reader-Writer Locks & Thread-Safe Rate Limiters — *Coding: LC #23 Merge K Sorted Lists*
- [x] **Day 56:** Stripe-Style Practical Coding #1 — Multi-Stage Protocol/Header Parser, Currency Conversion & Deterministic State Machines — *Coding: LC #973 K Closest Points to Origin*
- [x] **Day 57:** Stripe-Style Practical Coding #2 — Bug Squash in an Unfamiliar Multi-File Repo (Reproduce → Bisect → Minimal Fix → Regression Test) — *Coding: LC #767 Reorganize String*
- [x] **Day 58:** Brownfield AI Pair-Programming Mastery — Multi-File Refactoring, Invariant Checking & Prompting Without Losing Architectural Control — *Coding: LC #502 IPO (Two-Heap Greedy)*
- [x] **Day 59:** High-Leverage Refactoring & Strangler Patterns in Code — Feature Flags, Scientist-Style Dual-Run Diffing & Safe Deletion — *Coding: LC #1851 Minimum Interval to Include Each Query*
- [x] **Day 60:** Part VI Synthesis: Senior EM Code Review Calibration Rubric & Heap/Interval Decision Matrix — *Coding: LC #218 The Skyline Problem*

---

## Part VII · Production Debugging, API Craft, Testing & Dynamic Programming (Days 61–70)

- [x] **Day 61:** Production Debugging Playbook #1 — Diagnosing CPU Spikes & Tail-Latency p99 Regression (Flamegraphs, Lock Contention & GC Pauses) — *Coding: LC #70 Climbing Stairs & LC #198 House Robber*
- [x] **Day 62:** Production Debugging Playbook #2 — Hunting Memory Leaks, Heap Bloat & Connection-Pool Starvation (Node/JVM/Postgres/Redis) — *Coding: LC #213 House Robber II & LC #5 Longest Palindromic Substring*
- [x] **Day 63:** Production Debugging Playbook #3 — Distributed Tracing Forensics (N+1 Fan-Out, Retry Storms, DNS Failures & Clock Drift) — *Coding: LC #322 Coin Change & LC #139 Word Break*
- [x] **Day 64:** API Design & Backward Compatibility at Scale (REST vs. gRPC vs. GraphQL, Cursor Pagination, Idempotency & Breaking-Change Versioning) — *Coding: LC #300 Longest Increasing Subsequence*
- [x] **Day 65:** Modern Testing Strategy & Contract Testing (Testing Trophy, Ephemeral DB Branches, Property-Based Fuzzing & Hermetic CI) — *Coding: LC #416 Partition Equal Subset Sum*
- [x] **Day 66:** Chaos Engineering & Fault Injection Game Days (Latency Injection, Dependency Blackholes, AZ Evacuations & Automated Verification) — *Coding: LC #62 Unique Paths & LC #1143 Longest Common Subsequence*
- [x] **Day 67:** Supply-Chain Security, SBOMs, Zero-Trust CI/CD & SOC 2/ISO Automation Without Slowing Velocity — *Coding: LC #72 Edit Distance*
- [x] **Day 68:** High-Performance Frontend & Offline PWA Architecture (Core Web Vitals, IndexedDB/SQLite WASM, Optimistic UI & Conflict Indicators) — *Coding: LC #309 Best Time to Buy and Sell Stock With Cooldown*
- [x] **Day 69:** Linked Lists & Pointer Hygiene Sprint (In-Place Reversal, Fast/Slow Cycle Detection & Deep Copy Random Pointers) — *Coding: LC #206, #141, #143 Reorder List & #138 Copy Random List*
- [x] **Day 70:** Part VII Synthesis: The 3 AM War-Room Triage Tree & 1D/2D Dynamic Programming State-Transition Cheat Sheet — *Coding: LC #312 Burst Balloons / Interval DP*

---

## Part VIII · Flattened Org Leadership, Business ROI, Talent Density & Staff Alignment (Days 71–80)

- [x] **Day 71:** Operating Effectively at 12–15+ Direct Reports (Managing Through Tech Leads, Skip-Level Pulses & Async Cadences) — *Coding: LC #46 Permutations & LC #78 Subsets*
- [x] **Day 72:** Measuring Engineering Performance Without "Tokenmaxxing" (DX Core 4 × DORA 5 Dashboards & Executive Quarterly Business Reviews) — *Coding: LC #39 Combination Sum*
- [x] **Day 73:** Business P&L, Headcount ROI & Annual Planning (Capacity Allocation: 60% Product / 20% Platform / 20% KTLO & Securing Eng Headcount) — *Coding: LC #79 Word Search*
- [x] **Day 74:** Eliminating Hero-Engineer Silos & Bus-Factor=1 Risk (Succession Pairing, On-Call Rotation Equity & Architectural Ownership Maps) — *Coding: LC #131 Palindrome Partitioning*
- [x] **Day 75:** Skill vs. Will Underperformance, Coaching Turnarounds & The Fair, Evidence-Based 30-Day PIP / Exit Playbook — *Coding: LC #51 N-Queens*
- [x] **Day 76:** Partnering With & Unblocking Staff/Principal Engineers (Breaking Architectural Deadlocks, Escalation Hygiene & Shared Credit) — *Coding: LC #53 Maximum Subarray & LC #55 Jump Game*
- [x] **Day 77:** Stakeholder Management & Pushing Back on Executive Scope Creep (Data-Backed Trade-Off Menus Instead of Saying "No") — *Coding: LC #45 Jump Game II & LC #134 Gas Station*
- [x] **Day 78:** Cross-Org Influence Without Authority, Post-Acquisition Integrations & Navigating Reorgs With Psychological Safety — *Coding: LC #846 Hand of Straights*
- [x] **Day 79:** The First 100 Days Playbook (Microsoft/Big Tech Favorite: Listening Tour, Quick Operational Win, Strategy Co-Creation & Trust Building) — *Coding: LC #136, #191, #338 Bit Manipulation Essentials*
- [x] **Day 80:** Part VIII Synthesis: Leadership Decision Matrices & Executive Anti-Patterns (Micromanagement vs. Abdication) — *Coding: LC #48 Rotate Image & LC #54 Spiral Matrix*

---

## Part IX · Executive Stories, Hiring Loops, Negotiation & Full Calibration Mocks (Days 81–90)

- [x] **Day 81:** Story Bank Part 1 — 4 S-C-A-R-R Stories (Ambiguity & Architecture, Delivering Under Tight Deadlines, High-Severity Incident & Scale) — *Coding: Timed Drill #1 (Arrays + Sliding Window)*
- [x] **Day 82:** Story Bank Part 2 — 4 S-C-A-R-R Stories (Conflict & Pushback, Coaching/PIP Turnaround, Hiring/Raising the Bar & Org Transformation) — *Coding: Timed Drill #2 (Binary Search + Monotonic Stack)*
- [x] **Day 83:** Story Bank Part 3 — 4 S-C-A-R-R Stories (Failure & Ownership, FinOps/ROI Win, AI Adoption Governance & Legacy Sunsetting) Mapped to Amazon 16 LPs / Google / Meta — *Coding: Timed Drill #3 (Trees + Graphs)*
- [x] **Day 84:** Designing AI-Era Hiring Loops, Calibration Rubrics, Work-Sample Assessments & Closing Senior/Staff Talent — *Coding: Timed Drill #4 (Heaps + Intervals)*
- [x] **Day 85:** Dual-Track Positioning (Keeping M1/M2 EM & L6/L7 Staff IC Doors Open), Executive Resume Architecture & Portfolio Framing — *Coding: Timed Drill #5 (Stateful Design + Concurrency)*
- [x] **Day 86:** Compensation Mechanics & Multi-Offer Negotiation (Base, RSU Refreshers, Sign-On Bridges, Down-Leveling Defense & Leveling Signals) — *Coding: Timed Drill #6 (1D/2D DP)*
- [x] **Day 87:** Full Simulated Calibration Mock #1 — **Meta M1/M2 & E6 Loop** (Split Coding + 3-Panel Brownfield + Product Architecture + Project Retro + People)
- [x] **Day 88:** Full Simulated Calibration Mock #2 — **Google L6/L7 EM Loop** (Live EM PR Code Review + 90-Min Distributed/AI System Design + Cross-Org Strategy + G&L)
- [ ] **Day 89:** Full Simulated Calibration Mock #3 — **Amazon SDM / Anthropic / Stripe Loop** (Written 6-Pager + Cost/3 AM Ops Design + Practical Multi-File Bug Squash + Bar Raiser LPs)
- [ ] **Day 90:** Playbook27 Final Readiness Audit, 7-Day Pre-Onsite Taper Protocol & Post-Offer 90-Day Launch Checklist

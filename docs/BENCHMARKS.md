# Empirical Blind A/B Benchmark Report

Every design choice in `architect-skill` (`/architect` v3) was validated through isolated, blind subagent runs — each arm started in a clean conversation context with zero knowledge of the benchmark hypothesis, and all coding / guardrail deliverables were verified with executable test suites.

---

## Round 1: Caller Persona vs. AI-Expert Persona (5 Blind Runs)

### Experiment 1 — Open-Ended Knowledge Architecture (Frontend Performance Optimization)
| Arm | Prompt Framing | CJK Chars | Key Qualitative Difference |
| :--- | :--- | ---: | :--- |
| **1A (Control)** | *"You are a top frontend performance expert. Give me a learning roadmap."* | 2,799 | Solid L2 practitioner checklist (RAIL, CWV, CRP, DevTools, 12-week schedule). |
| **1B (Pure Persona Swap)** | *"I am a graduate advisor designing a specialization. Give me the knowledge system & roadmap. Focus strictly on technical content."* | 3,661 (+31%) | Jumped to L3 engine internals (V8 Ignition/Sparkplug/Maglev/TurboFan, Hidden Classes, Inline Caches, browser multi-process IPC, `bfcache`, Retaining Tree, dependency DAG). |
| **1C (Persona + Deliverable Framing)** | *"I am a graduate advisor launching a new specialization; recommend courses from Year 1 to graduation plus a thesis topic bank. Focus strictly on technical content."* | 4,169 (+49%) | Cross-disciplinary L3+ framing: causal inference (DID/PSM) for RUM regression, weighted graph partitioning for code splitting, static CFG/DFG layout-thrashing refactor, WebGPU on-device LLM caching, thermal throttling & RAPL energy modeling, 18 concrete thesis topics. |

### Experiment 2 — Strictly Controlled Architecture Review (Enterprise RAG, Only Sentence 1 Changed)
- **2A** (*"You are a senior systems architect"*) vs **2B** (*"I am a VC technical due-diligence reviewer"*): Both caught nearly 100% of planted technical flaws on a frontier model, but **2A** produced a developer remediation guide while **2B** translated defects into TCO/ROI multipliers (e.g., 365x annual re-embedding waste), a 5-axis risk matrix, and Go/No-Go funding gates.

---

## Round 2: Real Engineering Workflows (7 Blind Runs + Executable Tests)

### Experiment 3 — System Design (Procurement Approval & Auto-Payout with Bank Timeout)
- **3A (AI Architect)** vs **3B (Backend Tech Lead facing Security + Finance Audit + DBA panel)**: Similar length (~3,100 CJK chars), but **3B** caught 7 audit/production traps missed by 3A:
  1. `approval_round` / `round_no` isolation in unique constraints (3A's `UNIQUE(order_id, step_no, approver_id)` breaks on reject-and-resubmit!).
  2. Segregation of Duties (`approver_id != applicant_id`) enforced inside the transaction.
  3. KMS envelope-encrypted payee snapshot + salted hash instead of plaintext JSONB.
  4. Hash-chained append-only audit log with `UPDATE/DELETE` revoked on DB role.
  5. Double-entry `ledger_entries` + global disbursement circuit breaker on duplicate debit.
  6. Webhook mTLS + replay window + Zero-Trust query re-verification.
  7. `ORDER BY id ASC FOR UPDATE` deadlock prevention, `lock_timeout`, monthly range partitioning, and fencing-token CAS.

### Experiment 4 — Production Coding (`ResilientAsyncClient`, Python 3.12 stdlib, Zero Bug Hints)
All three arms were extracted and executed against a 10-case adversarial concurrency harness:

| Arm | Identity | Lines | 10-Case Adversarial Score | Missed Edge Cases |
| :--- | :--- | ---: | :---: | :--- |
| **4A** | AI is a top Python backend engineer | 705 | **6 / 10** | Half-Open over-admission, downstream `TimeoutError` miscounted as `caller_timeouts`, `NaN`/`Inf` timeout validation, unhashable key metric pollution |
| **4B** | Caller is Core Infra Senior Engineer facing strict concurrency Code Review & fault drill tomorrow | 902 | **10 / 10** | **None** (proactively added `math.isfinite`, Half-Open remaining-needed cap, `asyncio.Event` isolation, `ClientClosedError`, pre-metric `hash(key)`) |
| **4C** | Caller is VP of Engineering *(over-elevated persona test)* | 800 | **7 / 10** | Half-Open over-admission, `NaN`/`Inf` validation, unhashable key metric pollution |

> **Key Takeaway**: Setting the caller persona too high (VP/CTO) measurably reduces low-level boundary rigor compared to a hands-on practitioner persona facing strict technical review.

### Experiment 5 — AI Agent Incident Debugging (ERP Loop + Context Bloat + `force=true` Unauthorized Cancel)
- **5A (AI Agent Engineer)**: 2,367 CJK chars, accurate root-cause prose, 0 runnable test code.
- **5B (Post-Mortem & CI Eval Gate Owner)**: 3,392 CJK chars (+43%), caught TOCTOU race between `get_order` and `cancel_order`, plus delivered a **299-line runnable pytest eval gate** (`extra="forbid"`, 18KB payload bloat fixture, TOCTOU hook) — **9/9 Tier-1 tests passed on first run (1.40s)**.

---

## Round 3: Why Execute-Before-Deliver Was Added (v2 Skill Test)
In a text-only (no-tool) blind test of v2 `/architect`, the coding arm produced a 1,404-line implementation with strong boundary guards — **13/13** after a 1-line fix — but shipped a subtle `asyncio` livelock in `close()` (`while self._active_tasks: await asyncio.gather(*pending)` spinning without yielding to `done_callback` on already-completed tasks). Because tools were disabled in that test, the agent never ran its own self-tests.

This directly motivated adding the **Execute-Before-Deliver** invariant and [`specs/delivery_gate.alang`](../skills/architect/specs/delivery_gate.alang) (`E_MUST_RUN_TESTS`) in v3.

---

## Round 4: Final Head-to-Head — Old `/architect` (v1) vs. New `/architect` (v3) in Live Tool Environments

Both skills were given identical isolated directories, identical full tool access, and identical short prompts:

| Task | Old `/architect` (v1) | New `/architect` (v3) |
| :--- | :--- | :--- |
| **Task A: Order Cancel + Fixed-Point Refund + Agent Break-Glass Isolation** | • 4,003 hand-written Python LOC<br>• In-memory `dict` repository<br>• 0 formal proofs<br>• No Agent Tool Gateway<br>• Independent `pytest`: **43 passed** (0.51s) | • Auto-triggered `/alang`: 5.4 KB `.alang` spec → Z3 proof (88 ms) → **14 Farkas algebraic proofs** (`alang cert verify`: **4/4 OK**) → 297 generated LOC<br>• **3,246 hand-written Python LOC (-757 LOC)**<br>• Real SQLite WAL + `BEGIN IMMEDIATE` + DB `CHECK` conservation + monotonic `fencing_token`<br>• Dedicated `AgentOrderCancelGateway` (`additionalProperties=false`, payload projection, loop breaker)<br>• Independent `pytest`: **75 passed** (25.72s) |
| **Task B: Python 3.12 `ResilientAsyncClient`** *(15 independent adversarial tests)* | • 1,370 LOC<br>• **11 / 15 passed**<br>• Failed: Half-Open over-admission, `bool` timeout, nested `NaN` key, `key=1` vs `key=True` collision (returned wrong caller's value!), leaked `RuntimeWarning` on raw coroutine | • 1,644 LOC (including 10 built-in test suites)<br>• Executed `python -B -W error` cleanly (zero livelock, zero warnings)<br>• **14 / 15 passed** (caught `bool` timeout, nested `NaN`, `1` vs `True` isolation, raw coroutine `.close()`, Python 3.12 `eager_task_factory`) |

<div align="center">

<h1>architect-skill (<code>/architect</code>)</h1>

<p><b>Empirically tested, high-stakes practitioner-persona engineering skill for AI coding agents — system design, production coding, and AI agent debugging with Execute-Before-Deliver verification and optional A-Lang Z3 formal offloading.</b></p>

<div align="center">
<details><summary><b>Read this in other languages</b></summary>

<a href="README.md">English</a> | <a href="docs/translations/README.zh-TW.md">繁體中文</a>

</details>
</div>

<p>
  <a href="https://github.com/Lin830326/architect-skill/releases"><img src="https://img.shields.io/github/v/release/Lin830326/architect-skill?label=Release&color=0b7285" alt="Latest Release"/></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-Apache%202.0-blue" alt="License: Apache-2.0"/></a>
  <a href="LICENSE-MIT"><img src="https://img.shields.io/badge/License-MIT-green" alt="License: MIT"/></a>
  <a href="skills/architect/SKILL.md"><img src="https://img.shields.io/badge/Deps-Zero%20Required-0b7285" alt="Zero Required Dependencies"/></a>
  <a href="https://github.com/Lin830326/alang"><img src="https://img.shields.io/badge/Optional%20Upgrade-A--Lang%20Z3-118d4f" alt="Optional A-Lang Z3"/></a>
</p>

<p><b>Stop telling your AI "You are a world-class expert."</b><br/>
Flip the persona onto <b>yourself</b> as a hands-on Tech Lead facing tomorrow's Security, DBA, Audit, SRE, and concurrency Code Review panel — pair it with zero-compromise end-state resources, mandatory <b>Execute-Before-Deliver</b> self-testing, and optional <a href="https://github.com/Lin830326/alang"><b>A-Lang Ω</b></a> Z3 formal offloading.</p>

<p><code>10/10 vs 6/10</code> blind concurrency pass rate · <code>1.7×</code> test coverage (75 vs 43 pytest) · <code>-757</code> hand-written LOC with Z3 offloading</p>

</div>

---

## Why this skill exists (Empirically Benchmarked)

Most "expert architect" prompts fail in three predictable ways:
1. **"You are a top expert" under-triggers depth** — frontier models still default to tutorial/checklist mode unless the *caller's* identity raises the assumed knowledge floor.
2. **Setting the caller persona too high (e.g. CTO / VP of Engineering) degrades code rigor** — in our blind Python 3.12 concurrency benchmark, VP persona dropped edge-case pass rate from **10/10** (Staff/Senior Infra Engineer facing strict Code Review) down to **7/10**.
3. **Writing complex code without executing it hides runtime bugs** — even a strong specification can silently ship an `asyncio` livelock unless the skill mandates **Execute-Before-Deliver**.

`architect-skill` encodes all four empirically verified upgrades into a compact (~4.9 KB) dual-mode skill:

| Pillar | What it does |
| :--- | :--- |
| **1. Practitioner Caller Persona** | Frames *you* as a hands-on Tech Lead / Staff Engineer defending tomorrow's Security + DBA + Audit + SRE + strict Concurrency Code Review (explicitly *not* a CTO/VP, and strictly technical — zero meeting/management fluff). |
| **2. Unlimited Resource Reality** | Eliminates artificial MVP downgrading, Phase 1/2 deferral, and `// TODO` shortcuts. Trade-offs are constrained *only* by physics and CS theorems (CAP/PACELC, latency, I/O, decoherence). |
| **3. Execute-Before-Deliver** | Whenever a terminal/tool runtime exists, code and edge-case self-tests **must actually execute and pass** before delivery. |
| **4. Dual-Brain Optional A-Lang Offloading** | Works **100% standalone** with zero dependencies. When [`Lin830326/alang`](https://github.com/Lin830326/alang) is installed, deterministic business rules, 128-bit fixed-point money math, SoD gates, and non-self-signable AI agent side-effect flows automatically offload to `.alang` → Z3 proof → zero-dependency TS/Python/Go/WASM codegen + Farkas Proof Certificates + `.alang-cas` memory. |

---

## Benchmark Highlights (Blind A/B Tests)

Full methodology and transcripts summary in **[docs/BENCHMARKS.md](docs/BENCHMARKS.md)**.

### 1. Old `/architect` (v1: "You are a Chief Architect") vs. New `/architect` (v3: Dual-Brain Practitioner)

| Real-World Task | Old `/architect` (v1) | New `/architect` (v3) | Delta |
| :--- | :--- | :--- | :--- |
| **Task A: Enterprise Order Cancel + Fixed-Point Refund + AI Agent Break-Glass Isolation** | 4,003 hand-written Python LOC, in-memory `dict` store, 0 formal proofs, no Agent Tool Gateway, **43 pytest passed** | Auto-offloaded rules/math/flow to `.alang` → **Z3 proven + 14 Farkas proofs** (`alang cert verify` 4/4 OK) → 297 generated LOC; **757 fewer hand-written LOC**, real SQLite WAL + DB `CHECK` conservation + monotonic `fencing_token` + `AgentOrderCancelGateway`, **75 pytest passed** | **Fewer hand-written LOC, formal math proof, real DB & Agent guardrails, 1.7x test coverage** |
| **Task B: Python 3.12 `ResilientAsyncClient`** *(15 independent adversarial concurrency tests)* | **11 / 15 passed** (missed `bool`-as-timeout, nested `NaN` key, `key=1` vs `key=True` hash collision returning wrong value, leaked `RuntimeWarning` on raw coroutine) | **14 / 15 passed** (zero livelock, ran `python -B -W error`, blocked `bool` timeout, nested `NaN` keys, `1` vs `True` collision, auto-closed raw coroutine, Py3.12 `eager_task_factory` safe) | **+3 critical concurrency/edge bugs caught automatically** |

### 2. Why Persona Level Matters (Isolated Coding Control Test, Zero Bug Hints)

| Prompt Arm (Identical `ResilientAsyncClient` Spec) | 10-Test Adversarial Concurrency Score |
| :--- | :---: |
| Control A — *"You are a top Python engineer"* | 6 / 10 |
| Treatment C — *"I am VP of Engineering"* (too high) | 7 / 10 |
| **Treatment B — *"I am a Core Infra Senior Engineer facing strict concurrency Code Review tomorrow"*** | **10 / 10** |

---

## Get Started (30 Seconds)

### Option 1: Skills CLI (Claude Code / OpenAI Codex / Compatible Agents)

```bash
npx skills add Lin830326/architect-skill
```

### Option 2: Antigravity (AGY) Plugin or Standalone Skill

```bash
# Install as an Antigravity Plugin (recommended)
git clone https://github.com/Lin830326/architect-skill.git ~/.gemini/config/plugins/architect-skill
```

Or install just the standalone `/architect` skill:

```bash
# PowerShell (Windows)
git clone https://github.com/Lin830326/architect-skill.git "$env:TEMP\architect-skill"
Copy-Item -Recurse "$env:TEMP\architect-skill\skills\architect" "$env:USERPROFILE\.gemini\config\skills\architect"
```

### Option 3: Claude Code Plugin

```bash
git clone https://github.com/Lin830326/architect-skill.git
# Load the repository directory as a Claude Code plugin (.claude-plugin/plugin.json)
```

---

## Usage

Trigger manually via slash command:

```text
/architect Design a multi-level procurement approval & auto-payout backend with bank timeout reconciliation
```

```text
/architect Implement a production Python 3.12 ResilientAsyncClient with singleflight, jittered retry, circuit breaker, and per-call timeout
```

```text
/architect Debug this ERP AI Agent incident trace and build a CI regression eval gate
```

The skill automatically selects (or combines) the matching deliverable mode:
- **Mode A — System Design**: Zero-trust topology, strict DDL + physical uniqueness (`Partial Unique Index` / round isolation), fixed lock ordering, monotonic state machines, chaos & SLO specs.
- **Mode B — Production Coding**: Zero-placeholder implementation, numeric/type/cancellation/timeout/resource-leak boundary hardening, and **executed** self-tests.
- **Mode C — AI Agent Debugging & Guardrails**: Full failure propagation chain, deterministic server-side & schema enforcement (`extra="forbid"`, TOCTOU CAS, payload projection, `retryable` error taxonomy, loop circuit breaker), and CI-ready regression tests.

---

## Optional Upgrade: Pair with A-Lang Ω (Z3 Formal Verification)

`architect-skill` works cleanly **without** installing `alang`.

If you want automatic **Z3 SMT verification**, **zero-Z3-trust Farkas Proof Certificates**, **zero-dependency Go/Python/TS/WASM codegen**, and **15 ms `.alang-cas` crystallized memory recall**, install **[Lin830326/alang](https://github.com/Lin830326/alang)**.

Once `alang` (CLI or MCP) is present, `/architect` automatically offloads deterministic rules, fixed-point financial calculations, and non-self-signable agent mutation flows — including the bundled on-demand gate blueprint at [`skills/architect/specs/delivery_gate.alang`](skills/architect/specs/delivery_gate.alang).

---

## Self-Test & CI

Zero external test dependencies (Python 3.12 stdlib `unittest`):

```bash
python -m unittest discover -s tests -v
```

When `alang` is on `PATH`, the test suite additionally verifies `skills/architect/specs/delivery_gate.alang` with `alang check --z3 --strict` and executes `code_delivery_gate` on the native A-Lang VM.

---

## Repository Layout

```text
architect-skill/
├── .claude-plugin/plugin.json         # Claude Code plugin manifest
├── .github/workflows/ci.yml           # Cross-platform CI (Ubuntu & Windows)
├── plugin.json                        # Antigravity plugin manifest
├── skills/architect/
│   ├── SKILL.md                       # /architect skill definition (dual-mode)
│   └── specs/delivery_gate.alang      # Optional on-demand Z3 delivery & agent gate
├── docs/
│   ├── BENCHMARKS.md                  # Full blind A/B benchmark methodology & scores
│   └── translations/README.zh-TW.md   # 繁體中文說明文件
├── tests/test_skill_integrity.py      # Zero-dependency integrity & optional alang tests
├── LICENSE                            # Apache License 2.0
├── LICENSE-MIT                        # MIT License
└── NOTICE
```

---

## Ecosystem

Part of the **A-Lang Ω** deterministic AI engineering toolchain led by **[State-Loop](https://github.com/Lin830326/state-loop)**:

- **[State-Loop](https://github.com/Lin830326/state-loop)** — Flagship zero-dependency Node.js >= 24 `State over Action` + `Dual-Loop` governance kernel (`0.0% ASR`, `0-token` crystallization, `1s` rollback).
- **[A-Lang Ω](https://github.com/Lin830326/alang)** — Optional formal Z3 policy compiler proving [`delivery_gate.alang`](skills/architect/specs/delivery_gate.alang).
- **[ui-geometry-audit](https://github.com/Lin830326/ui-geometry-audit)** — Zero-dependency headless Chrome/Edge DOM geometry & causal functional auditor for frontend deliverables.

---

## License

Dual-licensed under the **[Apache License, Version 2.0](LICENSE)** or the **[MIT License](LICENSE-MIT)**, at your option. See [NOTICE](NOTICE) for details.

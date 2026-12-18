<div align="center">

<h1>architect-skill (<code>/architect</code>)</h1>

<p><b>經過多輪盲測與自動化壓測驗證的 AI 工程開發技能：以實戰高壓驗收身分驅動系統設計、生產級寫碼與 AI Agent 除錯，強制「實作必驗證」，並可選配 A-Lang Ω Z3 形式化雙腦卸載。</b></p>

<p><a href="../../README.md">English</a> | <b>繁體中文</b></p>

<p><code>10/10 vs 6/10</code> 盲測高併發通過率 · <code>1.7×</code> 測試覆蓋率（75 vs 43 pytest） · 可選 A-Lang Z3 卸載減少 <code>757</code> 行手寫碼</p>

</div>

---

## 為什麼需要這個 Skill？

傳統「你是一位頂級首席架構師」的 Prompt 在現代前沿模型上有三個常見盲點：
1. **讓 AI 假裝專家，往往仍停在通用教學清單層級**；反過來**幫「自己」設一個有真實驗收壓力的實戰身分**，能直接抬升模型假定的知識起點與嚴謹度。
2. **身分別設太高（例如 CTO / VP）反而讓細節變鬆散**：實測顯示，在無任何 Bug 暗示的 Python 3.12 高併發寫碼盲測中，「核心基建資深工程師（明天要過嚴格併發 Code Review）」拿下 **10/10 滿分**，而「VP of Engineering」退回 **7/10**（接近傳統 AI 專家組的 **6/10**）。
3. **複雜程式碼只寫不跑會藏住 Runtime 致命缺陷**：我們曾在盲測中實跑抓出未執行自測留下的 `asyncio` `close()` 100% CPU 活鎖；加上 **Execute-Before-Deliver（實作必驗證）** 後徹底根除。

---

## 四大核心設計支柱

1. **使用者實戰高壓身分（Caller Persona）**：把「我」定位為親自寫系統、寫核心碼與除錯 AI Agent 的實戰 Tech Lead／核心資深工程師，直面資安、DBA、財務內控、SRE 與嚴苛併發 Code Review 聯審；只聚焦純技術與可驗證防線，禁絕管理／開會／究責廢話。
2. **無限資源現實（不是假設）**：明確宣告擁有無限資金與資源、無上限頂尖人才、頂尖 AI Agent 軍團、無限 Token 與量子電腦級算力；Trade-off 僅受物理定律與 CS 定理約束，杜絕自動降級成 MVP 或分期妥協。
3. **實作必驗證（Execute-Before-Deliver）**：有終端／工具執行環境時，產出程式碼與邊界自測**必須實際跑通**才算交付。
4. **雙腦分工與 `/alang` 優雅降級**：
   - **未安裝 `alang`**：完全零依賴獨立運作，改以嚴格型別、整數定點運算、DB 物理約束與自動化測試落實同等防線。
   - **已安裝 [`Lin830326/alang`](https://github.com/Lin830326/alang)**：自動把業務規則、128-bit 定點計價、權限 SoD 與不可自簽 AI Agent 副作用狀態機卸載至 `.alang` → Z3 證明 → 零依賴 Go/Python/TS/WASM 編譯與 Farkas 證明憑證，並透過 `.alang-cas/` 壓縮跨對話 Context。

---

## 盲測實戰基準摘要

完整實驗設計與多輪盲測數據詳見 **[docs/BENCHMARKS.md](../BENCHMARKS.md)**。

| 實戰任務 | 舊版 `/architect`（v1：AI 當首席架構師） | 新版 `/architect`（v3：雙腦實戰驗收） |
| :--- | :--- | :--- |
| **任務 A：企業訂單取消＋定點計價＋AI Agent 破窗隔離** | 全手寫 4,003 行 Python、記憶體 `dict` 儲存、0 形式化證明、無 Agent Tool Gateway、43 passed | 自動卸載至 `.alang` → **Z3 通過＋14 條 Farkas 代數證明**（`alang cert verify` 4/4 OK）→ 編譯 297 行核心；**手寫碼少 757 行**，落地真實 SQLite WAL + DB `CHECK` 守恆 + `fencing_token` + `AgentOrderCancelGateway`，**75 passed** |
| **任務 B：Python 3.12 `ResilientAsyncClient`**（15 項惡意併發壓測） | **11 / 15 通過**（漏 `bool` 超時、巢狀 `NaN` 鍵、`key=1` vs `key=True` 碰撞回錯值、裸 coroutine 噴 `RuntimeWarning`） | **14 / 15 通過**（自跑 `python -B -W error` 零活鎖零警告，封堵 `bool`、巢狀 `NaN`、`1` vs `True` 隔離、裸 coroutine 自動關閉與 Py3.12 `eager_task_factory`） |

---

## 30 秒快速安裝

```bash
# Claude Code / OpenAI Codex（透過 Skills CLI）
npx skills add Lin830326/architect-skill
```

- **Antigravity (AGY) Plugin**：
  ```bash
  git clone https://github.com/Lin830326/architect-skill.git ~/.gemini/config/plugins/architect-skill
  ```
- **僅安裝單一 Skill（Windows PowerShell）**：
  ```powershell
  git clone https://github.com/Lin830326/architect-skill.git "$env:TEMP\architect-skill"
  Copy-Item -Recurse "$env:TEMP\architect-skill\skills\architect" "$env:USERPROFILE\.gemini\config\skills\architect"
  ```

---

## 自動化自我檢查

```bash
python -m unittest discover -s tests -v
```

若本機 `PATH` 已有 `alang`，測試會一併執行 `alang check --z3 --strict` 與原生 VM 驗證 [`skills/architect/specs/delivery_gate.alang`](../../skills/architect/specs/delivery_gate.alang)。

---

## 授權條款

採 **[Apache License, Version 2.0](../../LICENSE)** 或 **[MIT License](../../LICENSE-MIT)** 雙授權（任選其一），詳見 [NOTICE](../../NOTICE)。

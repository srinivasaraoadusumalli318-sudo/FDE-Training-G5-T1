# 03 · Options

> **SYNTHETIC DATA.** Built from the fictional discovery in
> [`../01-discovery`](../01-discovery/README.md) and the value work in [`../02-value`](../02-value/README.md).

Contents so far:
- **§1:** the six break types placed on the solution spectrum (Day 4, Try it 1), which feeds the Day 5 options matrix (1.8).
- *To come:* `cost-model.md`, the token and cost model with two options costed (1.7, Day 4 Try it 2 and 3), and the options trade-off matrix (1.8, Day 5).

---

## 1. Place the six break types (Day 4, Try it 1)

**Rule:** choose the **lowest rung that could work**. Move right only when the rung on the left
cannot meet the success criteria.

| Rung | 1 · SaaS copilot | 2 · Managed AWS | 3 · Workflow | 4 · Agent framework | 5 · Custom build |
|---|---|---|---|---|---|
| | Bought, configured | Knowledge Bases, Agents | Step Functions, Flows | On AgentCore | Your code, your design |

### 1.1 Placement

| Break type | Share | Input (step 02) | Path (step 03) | **Lowest rung** (step 04) | Reason, one line (step 05) | Team's first thought |
|---|---|---|---|---|---|---|
| **SSI mismatch** | 28% | Structured SSI fields, **plus free text** when the new SSI comes in a forwarded email (~1 in 5, S) | **Fixed:** look up, compare, draft, approve | **3 · Workflow** (rule compare + model step to extract from the email and draft) | The steps are known in advance. The model is only needed to read the email and write the draft, and four-eyes approval sits naturally in a fixed path | 4 · Agent ⬇ **placed lower** |
| **Missing or wrong allocation** | 20% | Structured: block size, sub-account splits, client allocation instruction | **Fixed:** recompute the split and compare | **3 · Workflow, rule step only (no model)**, with a templated message for analyst approval | Allocation logic is deterministic arithmetic. A model adds cost and risk and no accuracy | 4 · Agent ⬇ **placed lower** |
| **Price or quantity mismatch** | 17% | Structured: booked vs confirmed price and quantity | **Fixed:** compare with tolerance | **3 · Workflow** (rule compare + small-model explanation for the analyst) | The comparison is a rule. A short plain-language explanation helps the analyst decide faster | 3 · Workflow |
| **Unmatched confirmation** | 15% | Structured status (affirmed or not, how late) | **Fixed:** timed chase schedule | **1 · SaaS**, if the confirmation platform has a built-in auto-chase **(UNKNOWN)**. Otherwise **3 · Workflow** with templated chasers | Repetitive follow-up with no judgement. Use what the platform already does before building anything | 3 · Workflow ⬇ **placed lower** |
| **Corporate-action impact** | 9% | **Free text:** event notices, terms, entitlement rules | **A search:** read notices, work out the entitlement, decide | **2 · Managed AWS** (knowledge base answers with citations; the analyst decides). Move to 4 only if answer-only misses the criteria | Needs careful reading, not actions. Start assistive and prove it on the golden set before giving it tools | 4 · Agent ⬇ **placed lower** |
| **Insufficient securities** | 11% | Structured: positions, expected receipts, settlement date | **Fixed** detection, then a **human** funding or borrow decision | **3 · Workflow, alert only (no model)** | Detection is a rule. The decision involves funding and borrow cost and stays human **(scope out, A1)** | 3 · Workflow |

**Done-when check:**
- ✔ Every break type has a rung and a one-line reason.
- ✔ **Four** types were placed lower than the team first thought: SSI, allocation, unmatched confirmation and corporate action.
- ✔ **No break type needs rung 4 for the pilot.**

### 1.2 What this means for the options (input to Day 5)

| Option | Rung | Fit with the placement above |
|---|---|---|
| A. Knowledge-base copilot | 2 | Covers corporate action and SOP questions. Does **not** draft or gather, so it barely moves O3 for SSI and allocation |
| B. Deterministic workflow | 3 | Covers **5 of 6 types**, including both pilot types (SSI + allocation). Matches the to-be map in [`../02-value`](../02-value/README.md) Part C2 |
| C. Agent with approval gate | 4 | Not needed for any type yet. Kept as the fallback if messy SSI emails defeat a fixed path |

Sprint 2 still builds the LangGraph prototype the programme requires (increment 2.6). Its graph in
`backend/src/sdc/agent/graph.py` is a **fixed path with an approval interrupt**, so it behaves like
rung 3, and the model chooses no tools on its own. That matches this placement.

### 1.3 The placement we are least sure of (step 06)

**SSI mismatch.** Most SSI breaks follow the fixed path. But about **1 in 5 counterparty emails
carry forwarded text (S)**, and some SSI changes arrive in messy, multi-party threads.

- If extraction from those emails fails often, a fixed workflow will escalate too many of them and miss O4 (escalations ≤ 25%).
- That is the one place where a bounded agent search (rung 4) might earn its extra cost and its security burden. Forwarded text is also the injection risk compliance raised (H3).

**How we will decide:** run the 6 edge and 6 adversarial golden cases through the rung 3 version
in Sprint 2 and look at the escalation rate on the email-driven SSI cases before moving right.

*Runner-up for least sure:* **unmatched confirmation** depends on whether the confirmation
platform's own chase feature exists. Ask its owner.

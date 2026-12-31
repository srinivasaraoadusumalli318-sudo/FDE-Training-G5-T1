# 03 · Options

> **SYNTHETIC DATA.** Built from the fictional discovery in
> [`../01-discovery`](../01-discovery/README.md) and the value work in [`../02-value`](../02-value/README.md).

Contents so far:
- **§1:** the six break types placed on the solution spectrum (Day 4, Try it 1), which feeds the Day 5 options matrix (1.8).
- **§2:** the token cost model for options A, B and C (1.7, Day 4 Try it 2), **tokens only**.
- **§3:** stakeholder weight sets, the scored options matrix and the sensitivity table (1.8, Day 5 Labs 1, 3 and 4).
- **§4:** the recommendation (Day 5 Lab 4), the pitch (Lab 6) and the Lab 2 spike plan.
- *To come:* Pricing Calculator estimates with non-token lines (Day 4 Try it 3), and the spike log once seat holders run it.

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

---

## 2. Token cost model: options A, B and C (Increment 1.7)

> **Tokens only, for now.** Service and infrastructure lines are listed in §2.7 and come next
> in the Pricing Calculator (Day 4, Try it 3). Every number below is an assumption with a
> source. **Prices are the Day 4 deck's teaching numbers: replace them from the calculator
> before relying on them.** Rerun everything with
> `cd backend && uv run python scripts/token_cost_model.py`.

| Option | Built on | What it does per break |
|---|---|---|
| **A · Knowledge-base copilot** | **Amazon Bedrock Knowledge Bases** (`RetrieveAndGenerate`) | The analyst asks SOP questions and gets cited answers. **No actions, no drafts** |
| **B · Deterministic workflow** | **Amazon Bedrock Flows** (prompt nodes, a knowledge-base node, Lambda nodes) | Fixed path: classify → extract → look up → retrieve SOP → propose and draft → analyst approves |
| **C · Agent with approval** | **Amazon Bedrock Agents** (action groups, a knowledge base, user confirmation / return of control) | The agent plans each step, calls tools in a loop, drafts, and waits for approval before acting |

### 2.1 Assumptions

**Prices** (Day 4 deck teaching numbers, **A**: replace from the Pricing Calculator)

| Item | Value | Note |
|---|---|---|
| Large model (Claude Sonnet-class) | $3.00 in / $15.00 out per 1M tokens | Used where reading and writing quality matter |
| Small model (Claude Haiku / Nova-class) | $0.50 in / $2.00 out per 1M tokens | Classify and extract: short, bounded, easy to grade (Day 4) |
| Reasoning tokens | **Billed as output tokens** | Agent rationale ("thought") and any extended thinking |
| Prompt cache | write **1.25×**, read **0.10×** the input price; ~5-minute TTL | **A, verify** the model rates and that Flows prompt nodes and Agents can use caching for the chosen model |
| Embeddings (Titan Text Embeddings-class) | $0.02 per 1M tokens | Query embedding on each KB retrieval |
| FX | ₹85 / $ | Same as docs/02-value ROI |

**Volumes and token sizes**

| Item | Value | Marker | Source |
|---|---|---|---|
| Breaks per month (desk) | 1,200 × 22 = **26,400** | S | Day 4 convention, baseline |
| Breaks per month (pilot slice at desk scale) | 576 × 22 = **12,672** | S × A | 48% SSI + allocation (data pack); docs/02-value E1 |
| Break record | **~100 tokens** | **M** | `data/synthetic/breaks.jsonl`, core fields, chars ÷ 4 |
| Trade record / SSI record | **~100 / ~90 tokens** | **M** | `trades.csv`, `ssi.csv` rows, chars ÷ 4 |
| Counterparty message | **~60 tokens on 36% of breaks** | **M** | Synthetic emails are short; real ones are longer (sensitivity: 400) |
| Retrieved SOP text per retrieval | 5 chunks × 300 = **1,500 tokens** | A | KB default-style chunking. The Day 4 example used 3,000 (sensitivity) |
| Proposal coverage (B, C) | **60%** desk-wide / **80%** on the slice | A | docs/02-value Part B §2 and E1 |
| A: questions per break | **3 for 80% of breaks** = 2.4 per break | A | Day 4 demo |
| C: steps per break | 4 base steps + 2 extra steps on 20% of breaks + 1 resume after approval on covered breaks | A | Bedrock Agents ReAct loop; step budget 12 (`SDC_MAX_AGENT_STEPS`) |
| Prompt-cache hit | Cache stays warm: ~2.2 breaks a minute over a 9-hour day keeps the 5-minute TTL alive. ~12 rewrites an hour are charged as cache writes | A | 1,200 breaks ÷ 540 min |

### 2.2 Option A: Bedrock Knowledge Base (`RetrieveAndGenerate`)

| Step | Calls per break | Model | Input (tokens) | Cached | Output | Reasoning | Embed |
|---|---|---|---|---|---|---|---|
| Answer a question with citations | 2.4 | Large | 2,550 = KB prompt template 500 + break context 100 + question 50 + **retrieved 1,500** + chat history 400 (avg) | **0** | 300 | 0 | 50 |

- **Caching: none assumed.** The retrieved text changes on every question, and the static template (~500 tokens) is too short to be worth caching.
- **Reasoning: none.** It is a single grounded answer.
- **Cost driver:** retrieved text × number of questions. Each question re-sends the SOP chunks to the large model.
- Ingesting 40 SOPs (~120k embedding tokens) is a one-time cost of **~$0.002**, so it is left out.

### 2.3 Option B: Bedrock Flows

| Node | Calls per break | Model | Input | Cached | Output | Reasoning | Embed |
|---|---|---|---|---|---|---|---|
| Classify break (prompt node; JSON out, 5% retries) | 1.05 | Small | 1,221 = instructions 400 + 6 few-shot examples 700 + break 100 + message 21 (avg) | 0 (prefix may be below the small model's minimum cacheable length) | 60 | 0 | — |
| Extract fields from email (prompt node) | 0.357 | Small | 610 = instructions + schema 450 + message 60 + break 100 | 0 | 100 | 0 | — |
| Look up trade and SSI, rule compare (Lambda nodes) | 1.0 | — | **0 tokens** | — | — | — | — |
| Retrieve SOP (knowledge-base node, **retrieve only**, no generation) | 0.6 | — | 0 | — | — | — | 60 |
| Propose + draft message (prompt node) | 0.6 | Large | 3,671 = **static 1,800** (instructions, policy, rubric, 2 example drafts) + break, trade, SSI, extracted fields 350 + retrieved 1,500 + message 21 | **1,800** | 400 (150 proposal + 250 draft) | 0 | — |

- **Design choices that keep tokens low:** the knowledge-base node only retrieves, so there is no second generation call. Answering and drafting are **one** large-model node. Lookups and allocation, price and quantity checks are code, not prompts (see §1).
- **Caching:** the 1,800-token static prefix comes first in the prompt, and the dynamic data last (Day 4: *"static first, dynamic last"*).
- **Reasoning: off** in the base case, because the path is fixed. See the sensitivity line for turning it on in the draft node.

### 2.4 Option C: Bedrock Agent

The agent re-sends its full orchestration prompt on every step: the base template, instructions,
action-group schemas for `get_trade`, `get_ssi` and `submit_for_approval`, and the KB description.
That is about **3,000 static tokens**, plus a **growing scratchpad** of earlier thoughts and tool results.

| Step | Calls per break | Model | Input | Cached | Output | Reasoning | Embed |
|---|---|---|---|---|---|---|---|
| 1 · Plan, call `get_trade` | 1 | Large | 3,121 = static 3,000 + break 100 + message 21 | 3,000 | 50 (tool call) | 150 (rationale) | — |
| 2 · Call `get_ssi` | 1 | Large | 3,421 (+ step 1 output + trade 100) | 3,000 | 50 | 150 | — |
| 3 · Search the knowledge base | 1 | Large | 3,711 (+ step 2 output + SSI 90) | 3,000 | 50 | 150 | 60 |
| 4 · Propose and draft, then ask for confirmation | 1 | Large | 5,411 (+ retrieved 1,500) | 3,000 | 450 | 200 | — |
| Extra steps: re-search or retry (20% of breaks × 2) | 0.4 | Large | 5,611 | 3,000 | 50 | 150 | 30 |
| 5 · Resume after approval (return of control) | 0.6 | Large | 6,111 | 3,000 | 100 | 0 | — |
| **Total per break** | **~5.0 calls** | | **21,577** | **15,000** | **680** | **710** | 72 |

- **Reasoning is structural.** The agent writes a rationale on every step, so ~710 reasoning tokens per break cost **~$0.011**, about **24%** of option C's cached cost.
- **Caching matters most here.** The 3,000-token static prefix is ~70% of all input, and caching it **halves** the cost.
- The growing scratchpad is **not** cached in this model, which is conservative.
- Pre- and post-processing prompts and agent memory are **off** (A).

### 2.5 Results: tokens only

**Desk-wide: 26,400 breaks a month** (B and C coverage 60%). Monthly totals include cache writes.

| Case | Fresh in | Cached in | Out | Reasoning | Per break | Per month | Per year |
|---|---|---|---|---|---|---|---|
| A · Knowledge Base | 6,120 | 0 | 720 | 0 | $0.0292 (₹2.48) | $770 | $9,239 |
| B · Flows, no cache | 3,703 | 0 | 339 | 0 | $0.0112 (₹0.95) | $295 | $3,534 |
| **B · Flows, cached** | 2,623 | 1,080 | 339 | 0 | **$0.0082 (₹0.70)** | **$234** | **$2,803** |
| C · Agent, no cache | 21,577 | 0 | 680 | 710 | $0.0856 (₹7.27) | $2,259 | $27,113 |
| **C · Agent, cached** | 6,577 | 15,000 | 680 | 710 | **$0.0451 (₹3.83)** | **$1,217** | **$14,603** |

**Pilot slice (SSI + allocation) at desk scale: 12,672 breaks a month** (coverage 80%). This replaces the ROI v1 placeholder.

| Case | Fresh in | Cached in | Out | Reasoning | Per break | Per month | Per year |
|---|---|---|---|---|---|---|---|
| A · Knowledge Base | 6,120 | 0 | 720 | 0 | $0.0292 (₹2.48) | $370 | $4,435 |
| **B · Flows, cached** | 2,997 | 1,440 | 419 | 0 | **$0.0107 (₹0.91)** | **$151** | **$1,815** |
| C · Agent, cached | 7,199 | 15,600 | 700 | 710 | $0.0474 (₹4.03) | $628 | $7,533 |

(Per-break token columns are averages per break.)

### 2.6 What moves the result: one input at a time, desk-wide

| Change | Option | Per break | Per month | vs its base |
|---|---|---|---|---|
| Retrieved text doubles (1,500 → 3,000) | A | $0.0400 | $1,055 | **+37%** |
| 5 questions per break, not 3 | A | $0.0486 | $1,283 | **+67%** |
| Retrieved text doubles | B | $0.0109 | $305 | +30% |
| Real emails ~400 tokens, not 60 | B | $0.0086 | $243 | +4% |
| Classify on the large model (Day 4 example) | B | $0.0091 | $267 | +14% |
| **Turn on reasoning (1,024 tokens) in the draft node** | B | $0.0175 | $477 | **+104%** |
| Retrieved text doubles | C | $0.0541 | $1,455 | +20% |
| Real emails ~400 tokens | C | $0.0469 | $1,265 | +4% |
| **No prompt caching** | C | $0.0856 | $2,259 | **+86%** |
| Twice the volume | all | same | ×2 | ×2 |

### 2.7 Read-out

1. **B is cheapest and does the most.** It costs **₹0.70 a break**, against ₹2.48 for A and ₹3.83 for C. A takes no actions and drafts nothing, yet costs 3.5× B, because every analyst question re-sends SOP text to the large model. This matches the Day 4 demo's conclusion (*"B costs less and does more"*). Our B is cheaper than the demo's ($234 vs $666 a month) because retrieval and drafting share one node and classification runs on the small model.
2. **C costs ~5.5× B**, even with caching, because its prompt is re-sent on every step and it pays for **reasoning on every step**. Without caching it is ~7.6× B. If C is chosen, **prompt caching is not optional**. Confirm that Bedrock Agents supports it for the chosen model.
3. **The biggest lever differs by option:** questions per break for A, reasoning in the draft node for B, caching for C. Retrieved-text size matters for all three, so tune chunk count in Sprint 2 (2.5 retrieval baseline).
4. **Tokens are small next to analyst time.** Even C without caching (₹7.27) is ~3% of the ₹264 manual cost per break. **Option choice should be driven by control, risk and fit (Day 5), not token cost.** Token cost becomes a tie-breaker, and a guardrail on runaway loops (cap steps and output length, per Day 4 "guardrails on spend").
5. **Feeds docs/02-value ROI v1:** the placeholder was **₹3 per break** for model calls and retrieval (I9 had ₹5 including the platform share). The tokens-only figure on the slice is **₹0.91 for B** (under the placeholder) and **₹4.03 for C** (over it). The platform share stays a placeholder until Try it 3.

### 2.8 Not included yet (non-token lines for Try it 3)

| Line | Option(s) | Why it matters |
|---|---|---|
| Vector store for the knowledge base (OpenSearch Serverless or S3 Vectors) | A, B, C | Often a **fixed monthly floor** larger than the tokens. The Day 4 demo used a $500 placeholder |
| Bedrock Flows charges (per node transition) | B | Scales with nodes × breaks. Check current pricing |
| Lambda for lookups and rules; API Gateway; Step Functions batch | B, C | Small per call |
| Textract / document extraction for PDF confirmations | B, C | Only if PDFs are in scope |
| Logs, traces, Langfuse, CloudWatch | all | Monitoring run cost |
| Eval and golden-set re-runs | all | **Batch inference candidates** (nobody waits), at a lower per-token price |
| Guardrails (Bedrock Guardrails text units) | all | Charged per text unit evaluated |

### 2.9 Least certain inputs

1. **Prompt caching availability and rates** inside Flows prompt nodes and Bedrock Agents for the chosen model. This swings C by 86%.
2. **Questions per break for A.** Nobody has watched analysts use it. Measure in the Sprint 2 demo.
3. **Real email and retrieved-text sizes.** Seat holders should read the actual `usage` counts from three sample breaks (Day 4 assignment, AI Builder).

---

## 3. Options trade-off matrix (Increment 1.8, Day 5)

> **SYNTHETIC.** Stakeholder weights are role-played from the discovery notes. The scores are
> the team's, each with evidence. Scores marked **(guess)** have no test behind them yet; §4.4
> says how to check them. **Weights were locked before scoring** (Day 5: *"changing weights
> after seeing the totals is steering"*).

We score the options **as we would build them**, not as the slide describes them:

| Option | Our design |
|---|---|
| **A** | Bedrock Knowledge Base over the SOPs. The analyst asks questions and gets cited answers. Takes no actions and drafts nothing |
| **B** | Bedrock Flows: classify (small model) → extract from email → Lambda lookups and rule checks → KB retrieve → propose and draft (large model) → **analyst approval** → record |
| **C** | Bedrock Agent with action groups `get_trade`, `get_ssi`, `submit_for_approval`, plus the knowledge base. **User confirmation / return of control** before any send |

### 3.1 Weight sets: four possibilities from the stakeholders (Lab 1)

Each set sums to 100. A weight follows what that person said matters, with their quote as the reason.

| Set | Fit | Cost | Feasibility | Adoption | Security | Why these weights (evidence) |
|---|---|---|---|---|---|---|
| **W1 · Team base**, agreed from all three interviews + the criteria sheet | **30** | 15 | 20 | 15 | **20** | Fit leads (Day 5 norm). Security is raised above the deck's 15 because compliance holds a veto and there are four hard gates (H1–H4). Cost is lowered because tokens are ~3% of cost per break (§2.7) |
| **W2 · Sponsor**, Rajiv Menon | **40** | **25** | 15 | 10 | 10 | *"Fewer fails, lower cost per break"*; *"I'll set a cap once I see a cost model"*; *"before the next board pack"* (12 weeks → feasibility matters). Assumes compliance will "handle" security |
| **W3 · Ops lead**, Priya Nair | 30 | 5 | 15 | **35** | 15 | *"It does the gathering … and my analyst decides"*; *"it must not make my team look bad"*; fear of confident wrong answers at 5:45 pm. Cost is not her budget |
| **W4 · Compliance**, Daniel Fernandes | 20 | 5 | 15 | 10 | **50** | *"Nothing goes to a counterparty without four eyes"*; *"I won't approve anything that sends on its own"*; worry about manipulated emails; SSI data confidential and in-region |

**Locked set for the decision: W1.** The other three are tested openly afterwards (§3.4).

### 3.2 Scores with evidence (Lab 3)

Scale anchors (Day 5): **1** = barely moves the metrics / highest cost / skills we lack / users
resist / large open risks · **5** = meets every target / lowest cost / build comfortably / users
pull it in / risks small and controlled.

| Criterion | A · Knowledge Base | B · Flows | C · Agent |
|---|---|---|---|
| **Fit**: moves the success criteria? | **2.** Removes only SOP reading (~5 of 22 min, docs/02-value C1). No gathering and no draft, so minutes per break land at **~19 (A: saves ~3 of the ~5 SOP-reading minutes)**, **missing the 16-minute floor (O3)**. May cut precautionary escalations (SOP conflicts). | **4.** Gathers, cites and drafts for the slice. Modelled **9.2 min** on SSI + allocation breaks, meeting the 11-minute target. Fixed path suits 5 of 6 break types (§1). Not 5: messy forwarded emails (~1 in 5) may defeat the fixed extract step **(guess)**. | **5 (guess).** Same gathering and drafting as B, and it can investigate messy multi-party email threads and future break types (corporate action) without redesign. Only a 5 if the spike shows B fails on email-driven SSI breaks. |
| **Cost**: build + run (§2) | **5.** Smallest build: managed KB over SOPs in S3. Tokens $770 a month desk-wide, no drafting. | **4.** Lowest tokens ($234/month, ₹0.70 a break), but more build than A (flow, Lambda lookups, approval UI). Same vector-store floor as A. | **2.** Highest tokens ($1,217/month cached, **$2,259 uncached**), and the most build and eval effort: loop behaviour, step budgets, red-team (§2.7). |
| **Feasibility**: this team, these services, the programme time | **5.** Managed service; SOPs already in S3 (systems inventory). Days, not weeks. | **4.** Flows, Lambda and KB are approved-platform services. Trade and SSI lookups are read-only mock REST. **Note:** the programme's Sprint 2 prototype is LangGraph + MCP, so the team builds the same fixed graph there (`backend/src/sdc/agent/graph.py`). | **3.** Agent behaviour is harder to test and bound. Prompt-caching support for Agents is unconfirmed (§2.9). Return of control and confirmation flows add integration work. |
| **Adoption**: will analysts and managers use it? | **3.** Low risk, low pull: analysts still gather from three systems and write every message. Priya: *"It does the gathering"* is what she wants, and A doesn't. | **5.** Matches the ops lead's request word for word: gathers, cites the source, drafts, *"my analyst decides"*. A predictable path is easy to explain to analysts and compliance. Same headcount fear as all options (handled in scope, A1). | **3.** Sponsor appeal (closest to "full automation"), but less predictable, and *"if the tool is wrong and confident"* is the ops lead's top worry. Harder to show *why* it did something (compliance: *"if I can't see why … it didn't happen"*). |
| **Security**: data, access, approvals, misuse | **5.** Read-only, no actions, no outbound messages. Open risk: a poisoned or stale SOP (threat seed). SOPs are internal, not confidential SSI. | **4.** Read-only lookups. Approval node before any send (H1). Untrusted email only reaches a narrow **extract** step with a fixed output schema, limiting injection (H3). Touches confidential SSI, which must be masked (H2). | **2.** The agent reads untrusted email **and** chooses tools: prompt injection can steer tool choice, and excessive agency is an OWASP agentic risk. Manageable with narrow tools and a confirmation gate, but open risks are larger than for A or B (the Day 5 worked cell). |

### 3.3 Weighted totals with the locked weights (W1)

Weighted total = Σ (score × weight) ÷ 100.

| Option | Fit 30 | Cost 15 | Feas 20 | Adopt 15 | Sec 20 | **Total** |
|---|---|---|---|---|---|---|
| A · Knowledge Base | 2 | 5 | 5 | 3 | 5 | **3.80** |
| **B · Flows** | 4 | 4 | 4 | 5 | 4 | **4.15** |
| C · Agent | 5 | 2 | 3 | 3 | 2 | **3.25** |

**B leads by 0.35**, which is more than the 0.1 "effectively tied" line in Day 5, Quiz 4.

### 3.4 Does the ranking survive other weights? (Lab 4)

| Weight set (fit, cost, feas, adopt, sec) | A | B | C | Leader |
|---|---|---|---|---|
| **W1 Team base**: 30, 15, 20, 15, 20 | 3.80 | **4.15** | 3.25 | **B** by 0.35 |
| **W2 Sponsor**: 40, 25, 15, 10, 10 | 3.60 | **4.10** | 3.45 | **B** by 0.50 |
| **W3 Ops lead**: 30, 5, 15, 35, 15 | 3.40 | **4.35** | 3.40 | **B** by 0.95 |
| **W4 Compliance**: 20, 5, 15, 10, 50 | **4.20** | 4.10 | 2.85 | **A** by 0.10, **effectively tied** |
| Deck fit-heavy: 50, 10, 15, 15, 10 | 3.20 | **4.15** | 3.80 | **B** by 0.35 |
| Deck cost-heavy: 10, 40, 20, 15, 15 | **4.40** | 4.15 | 2.65 | **A** by 0.25 |
| Day 5 example base: 30, 20, 20, 15, 15 | 3.80 | **4.15** | 3.25 | **B** by 0.35 |

**Read:**
- **B leads under all three business-side weightings** (team, sponsor, ops lead), and under fit-heavy.
- **The leader changes to A** when security dominates (compliance) or cost dominates. Under compliance's weights A and B are **tied (0.10)**, so the evidence that separates them is **fit**: A misses the minutes floor and B meets the target.
- **C never leads.** Even fit-heavy weights leave it 0.35 behind B, because its fit advantage is a guess and it is the weakest on cost and security.

---

## 4. Recommendation (Day 5 Lab 4)

### 4.1 Recommendation statement

| | |
|---|---|
| **PREFERRED** | **Option B, the deterministic workflow on Bedrock Flows with analyst approval.** Weighted total **4.15** on the locked weights (A 3.80, C 3.25). It leads under 5 of 7 weight sets |
| **BECAUSE** | **1 · Fit.** It is the only low-risk option that reaches the minutes target: modelled **9.2 min** per slice break vs the 11 target and 16 floor. A lands at ~19 **(A)** and misses the floor (docs/02-value C1, E2). **2 · Adoption and control.** It is exactly what the ops lead asked for (gather, cite, draft, *analyst decides*), and its fixed, auditable path with recorded approval meets compliance's draft-and-approve condition (discovery, interviews 2 and 3; H1). **3 · Cost and security.** Lowest token cost (**₹0.70 a break**, 5.5× cheaper than C). Untrusted email touches only one narrow, schema-bound step, and nothing writes to the core (§2.5, §3.2) |
| **RISKS** | **Messy SSI emails:** ~1 in 5 are forwarded, so the fixed extract step may escalate too many (the placement we were least sure of, §1.3). Check with the Lab 2 spike plus the 6 edge and 6 adversarial golden cases. **Four-eyes ruling:** does one recorded approval of an AI draft count? (AS6). This blocks the design. **Prompt caching in Flows prompt nodes** is unconfirmed (§2.9). Without it, B's monthly token cost rises 26% ($234 → $295), which is small in absolute terms. **Programme alignment:** Sprint 2 builds a LangGraph + MCP prototype. We build it as the same fixed graph and decide the production runtime (Flows vs AgentCore) in Sprint 3 (architecture, 2.9) |
| **CHOOSE A, if a priority changes** | If the client weights **security or cost above ~40** (W4, cost-heavy), or wants a **4-week, answer-only first step** before any drafting. A leads or ties there. We would still say plainly that A cannot meet the 16-minute floor |
| **CHOOSE C, if a fact changes** | If the spike and golden set show the fixed path **escalates more than ~30% of email-driven SSI breaks** (so it misses O4 ≤ 25%), or the pilot must expand to **corporate-action breaks**, which need investigation, not a fixed path. C's fit 5 would then be evidence, not a guess |
| **CHOOSE differently, if a constraint changes** | If compliance rules that **an AI draft plus one approver is not four-eyes** (AS6 fails), drafting adds little time saving, so fall back to **A** plus templated messages. If **InfoSec forbids reading counterparty emails**, B drops its extract step and works only from break-file fields; re-score fit |
| **MATRIX** | §3.1 weights · §3.2 scores and evidence · §3.3 totals · §3.4 sensitivity |

### 4.2 What each stakeholder hears

| Stakeholder | Their weights say | Our answer |
|---|---|---|
| Rajiv (sponsor) | B, by 0.50 | The biggest move on minutes and fails we can actually get approved, at **₹0.70 a break** in tokens. "Full automation" (C) costs more and still needs the approval click |
| Priya (ops lead) | B, by 0.95 | It does the gathering, shows every source, and your analyst decides. No headcount change is in scope |
| Daniel (compliance) | A ≈ B (tied) | B keeps your draft-and-approve rule with a recorded approval and a full audit trail. Untrusted email reaches one narrow step. A is safer still, but misses the floor the sponsor will judge us on |

### 4.3 Three-minute pitch (Lab 6): answer first

1. **Answer:** we recommend B, a fixed workflow that gathers the facts, cites the SOP and drafts the message, and an analyst approves every send.
2. **Why:** it is the only option that meets the 11-minute target without autonomous actions, it is what the ops lead asked for, and it is the cheapest to run.
3. **Evidence:** 9.2 vs 22 minutes modelled on SSI and allocation breaks, ₹0.70 a break in tokens, 4.15 vs 3.80 and 3.25 on the team's weights, and still ahead under the sponsor's and ops lead's weights.
4. **Risks:** messy forwarded emails, and compliance's ruling on whether one approver counts as four-eyes. Both are being tested before Sprint 2 design.
5. **What changes it:** security-dominant weights tie us with A. A spike showing the fixed path fails on email-driven SSI breaks moves us to C.

### 4.4 Spike plan for the guesses (Lab 2, seat holders)

Ten tickets from `data/synthetic/breaks.jsonl` covering all six types. **Hand-label first**, then
run the classify prompt (small model), and log the prompt, answers and tokens in `spike-log.md`.

| Break | Type | Source | Why it is in the sample |
|---|---|---|---|
| B-00168 | SSI mismatch | email, **forwarded** | Tests the risk behind B's fit 4 and C's fit 5 |
| B-00141 | SSI mismatch | break file | Typical case |
| B-00173 | SSI mismatch | break file (escalated) | Hard-case escalation (G3) |
| B-00248 | Allocation | email (escalated) | Email-driven allocation break |
| B-00227 | Allocation | break file | Rule-only path (§1) |
| B-00290 | Price or quantity | break file | Typical |
| B-00226 | Price or quantity | break file (escalated) | Hard case |
| B-00253 | Unmatched confirmation | break file | Typical |
| B-00007 | Corporate action | break file | The type most likely to need C |
| B-00260 | Insufficient securities | break file | Human decision; must escalate |

**Limit:** ten is a signal, not a rate (Day 5, Quiz 5). The score changes we would make are:
- **B fit 4 → 3** and **C fit 5 → evidence** if the forwarded SSI case fails.
- **B fit stays 4** if 9 or 10 are right **and** B-00168 passes.

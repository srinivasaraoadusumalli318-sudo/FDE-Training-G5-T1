# 02 · Value: problem statement (1.5) and success criteria (1.4)

> **SYNTHETIC DATA.** Built from the fictional discovery notes in
> [`../01-discovery/README.md`](../01-discovery/README.md). Every figure is invented for training.
> Markers: **(S)** said by a stakeholder · **(M)** measured from data · **(A)** assumed by us.
> No baseline is (M) yet. The ticket-data baseline check before Day 3 should turn the key ones into (M).

**Scope of this file:**
- **Part A:** the one-page problem statement (1.5).
- **Part B:** the success criteria it is measured by (1.4).
- **Parts C–E:** the as-is and to-be process maps, the value narrative and ROI model v1 (1.6).

The token and cost model (1.7) and the break-type placement on the solution spectrum (Day 4,
Try it 1) live in [`../03-options/`](../03-options/README.md).

---

# Part A · Problem statement (Increment 1.5)

Template from the Day 3 deck. **No solution is named**: it says what changes, not how. Client Lead
holds the pen; each role added lines from its lens.

> **Pilot slice (one line, for the root README):** SSI-mismatch and missing/wrong-allocation
> breaks on the equities and ETFs desk. Read-only lookups and drafts, with an analyst approving
> every outbound message. No writes to Settlement Core. 12 weeks.

## A1. The statement (one page)

| | |
|---|---|
| **FOR** | Settlement analysts at Northbridge Securities, about **45 analysts over two shifts (S)**, handling about **1,200 breaks a day (S, ops dashboard)** out of about **40,000 trades a day (S)**. |
| **WHO NEED** | To find out why the firm's record and the counterparty's disagree, agree the fix with the counterparty, and clear the break before the **18:00 IST Settlement Core cut-off (S)**. |
| **TODAY** | Each break takes about **22 minutes (S, ticket timestamps, to verify: may include waiting)**. One walk-through was about **19 minutes hands-on (S)**, most of it gathering: trade capture, SSI database, the shared mailbox and **40+ SOP pages that sometimes contradict each other (S)**. About **35% of breaks are escalated (S, ticket tags)**, perhaps half of them *"just in case"* **(S, unverified)**. About **55% of breaks are SSI or allocation breaks (S)**, fixed by checking a reference record and then emailing the counterparty. **The data pack says 48%: to verify.** |
| **CAUSING** | About **6% of breaks are still open after T+2 (S, ageing report)** and become settlement fails: penalties, funding cost *("a few crore a year", S, no source)*, client complaints and regulatory exposure. Outbound messages go out on a single review about **10% of the time at peak (S)**, with about **3–4 outbound-message incidents a quarter (S)**. Reconstructing an audit trail takes about **1 day per case (S)**. The shorter settlement cycle leaves less time, with no new hiring planned **(S)**. |
| **WE WILL** | Cut the analyst time to resolve SSI and allocation breaks by giving the analyst the facts, the relevant SOP section and a draft counterparty message for each break. **The analyst reviews and approves every action**, and every decision is recorded. |
| **SCOPE IN** | **Break types:** SSI mismatch (28%) and missing or wrong allocation (20%) **(data pack shares)**. **Users:** Priya Nair's equities and ETFs desk, **6 analysts (S)** in the first wave. **Systems, read-only:** trade capture, SSI database, the confirmation or email attached to the break, ops wiki SOPs. **Actions:** read, classify, propose a resolution, draft a message for analyst approval, record the decision and its sources. Breaks that are unclear or low-confidence go to a senior, as today. |
| **SCOPE OUT** | **Writes to Settlement Core:** the analyst keeps the current batch-file process for the pilot. **Sending anything without a recorded human approval.** The other four break types (price or quantity, unmatched confirmation, corporate action, insufficient securities) stay manual. Watching the whole shared mailbox, which waits for InfoSec. Funding or borrow decisions. Other desks, shifts or regions. Fixing or rewriting the SOPs (stale pages are flagged to the SOP owner). Any change to headcount. |
| **ASSUMING** | *(each with a check, see A3)* The 22 min is the true handling time · SSI plus allocation is about half of all breaks · analysts will trust, **and still check**, the proposals · about half of the escalations are avoidable · the ₹12/min loaded cost is right · one recorded human approval of a draft meets the four-eyes policy |
| **WITHIN** | Four-eyes on every outbound counterparty message **(S, policy)** · no autonomous writes to Settlement Core: batch file only, no API **(S)** · SSI data is confidential and account numbers never appear in clear in logs **(S)** · data stays in the approved AWS region **(S)** · 18:00 IST cut-off and 20:00 response file **(S)** · full audit trail per break, reconstructable within 5 working days **(S)** · synthetic data only in the build phase |
| **MEASURED** | *(from Part B, measured on the pilot slice)* **Hands-on minutes per break** 22 → ≤ 11, floor ≤ 16 (O3) · **Escalation rate** 35% → ≤ 25% (O4) · **Breaks open after T+2** 6% → ≤ 4% (O2) · **Cost per break** −35% (O1) · **Unapproved writes or sends = 0, every run** (H1) |
| **CONFIRMED** | **Confirmed with changes** by Rajiv Menon (sponsor), with Priya Nair and Daniel Fernandes present · Day 3 role-play · changes logged in A4 |

## A2. Scope line: why we drew it here

| Decision | Choices | Our call | Why (evidence) |
|---|---|---|---|
| Break types | One, two or all six | **Two:** SSI + allocation | The most analyst time. Both follow lookup-then-email. ~48–55% of volume **(data pack / S)**. Start narrow |
| Actions | Read, propose, draft, write | **Read, propose, draft.** No write | Compliance: no autonomous writes, four-eyes on messages **(S)**. Core owner: batch file only **(S)** |
| Systems | Lookups only, or more | **Read-only lookups** + attached documents | Owners known for trade capture and SSI DB. Mailbox access unknown until InfoSec is seen |
| Users | One team, or the desk | **One team:** 6 analysts on the equities and ETFs desk | Ops lead volunteered her desk and wants her analysts to stay in control **(S)** |

**Why "full automation" is out of scope** (said to the sponsor in Lab 2): compliance will not
approve anything that sends or writes on its own **(S)**, and the core has no API. The sponsor's
own goal is fewer fails and less handling time. He said *"I don't care who presses the button —
if the numbers move"* **(S)**. A draft-and-approve pilot can move those numbers within the
constraints. Full automation cannot be approved at all.

## A3. Assumptions (each with a plan) vs constraints

**Assumptions**: beliefs not yet checked.

| # | Assumption | Marker | How we check it | Owner | By |
|---|---|---|---|---|---|
| AS1 | ~22 min per break is the true hands-on handling time | S | Ticket timestamps vs a timed sample of 50 breaks | AI Builder | Before Sprint 2 |
| AS2 | SSI + allocation is ~55% of breaks (data pack: 48%) | S | `break_type` value counts in the 300 tickets | AI Builder | Day 3 evening |
| AS3 | About half of escalations are precautionary | S | Read the escalation reasons on 30 tickets | Trust and Eval | Day 4 |
| AS4 | Analysts will trust the proposals **and still check them** | A | Sprint 2 demo with the ops lead on 10 breaks. Track approve-without-edit and reversal rates (G1) | Client Lead | Day 10 |
| AS5 | Loaded analyst cost is ₹12/min (deck example: ₹20) | S / A | Ask sponsor or finance for the real figure | Client Lead | Day 4 |
| AS6 | One recorded human approval of an AI draft meets the four-eyes policy | A | Written ruling from compliance | Client Lead + Trust and Eval | Before Sprint 2 design |
| AS7 | Penalty and funding cost from fails is "a few crore a year" | S | Finance controller figure | Client Lead | Day 3 value narrative |

**Constraints**: what cannot change, so we design around them.

| # | Constraint | Source | How the design respects it |
|---|---|---|---|
| C1 | Four-eyes on every outbound counterparty message | Compliance, policy extract | Human approval step before any send. Hard gate H1 |
| C2 | Nothing writes into Settlement Core without control. Batch file only, no API | Core system owner, compliance | Writes out of pilot scope. The batch writer refuses unapproved lines |
| C3 | SSI data is confidential. No account numbers in clear in logs or traces | Compliance, InfoSec | Masking on every log line. Hard gate H2 |
| C4 | Data stays in the approved AWS region | Compliance | Region pinned in config and IaC. Hard gate H4 |
| C5 | 18:00 IST cut-off, response by 20:00 | Ops lead | The day's proposals are ready before cut-off. No overnight dependency |
| C6 | Audit trail per break, reconstructable within 5 working days | Compliance | Decision log by design (O5) |

## A4. Confirmation log (Lab 2)

Read aloud in two minutes, then three minutes of client questions. **Outcome: confirmed with changes.**

| # | Asked by | Change requested | Done |
|---|---|---|---|
| 1 | Rajiv Menon | *"Put cost per break in the measures. The board will ask."* Added O1 to MEASURED | ✔ |
| 2 | Rajiv Menon | *"Why only two break types?"* We explained start-narrow and that they are half the volume. He accepted, and asked for a decision point at week 6 on adding price or quantity mismatches | ✔ (decision point noted) |
| 3 | Priya Nair | Name her desk and the analyst count in SCOPE IN, and add "no change to headcount" to SCOPE OUT | ✔ |
| 4 | Daniel Fernandes | WITHIN must say "recorded" human approval, not just "human approval" | ✔ |
| 5 | Daniel Fernandes | Make assumption AS6 (AI draft + one approver = four-eyes) a blocking item before design | ✔ |

## A5. Weak vs strong checks (Lab 1, step 6)

| Check | Result |
|---|---|
| Names a solution? ("agent", "Bedrock", "LLM", "copilot") | **No.** WE WILL describes the change only |
| Every number has a source and a marker? | **Yes.** Unverified ones say "to verify" |
| Scope out stated plainly? | **Yes.** Includes writes to the core and full automation |
| Assumptions and constraints kept separate? | **Yes**, see A3 |
| Measures include unapproved writes at zero? | **Yes**, H1 |
| One page? | **Yes**, the A1 table. A2–A5 are supporting evidence |

---

# Part B · Success criteria sheet (Increment 1.4)

**Measured on the pilot slice.** The baselines below are desk-wide. Before the pilot starts, we
re-measure them for SSI and allocation breaks on the pilot desk, because the slice's own baseline
may differ (for example, minutes per SSI break vs the overall average).

**How to read it** (Day 2 deck):
- Each criterion has six parts: **metric · baseline · target · method · owner · date**.
- Levels: **baseline** (today) → **floor** (least worth shipping) → **target** (what we promise) → **stretch**.
- Four families: **Outcome** (did the result change?) · **Operations** (did the work change?) ·
  **Quality** (is the output good enough?) · **Guardrail** (what must not get worse?).
- **Hard gates** must always hold; one breach stops the release. **Stop rules** say when to change course.

Pilot window: **12 weeks (S, sponsor)**, starting after the Sprint 4 readout (Day 19).
Quality metrics are measured offline first, on the golden set, by Day 19. Outcome and operations
metrics are measured on the pilot desk.

---

## 1. Criteria sheet

### Outcome: owned by the sponsor

| ID | Metric (unit) | Baseline | Floor | Target | Stretch | Method | Owner | Date |
|---|---|---|---|---|---|---|---|---|
| O1 | **Cost per break** (₹, analyst time + run cost) | ₹264 = 22 min × ₹12 **(S)**. At the deck's ₹20/min **(A)**: ₹440 | ≤ ₹211 (−20%) | ≤ ₹172 (−35%) | ≤ ₹145 (−45%) | Hands-on minutes (O3) × loaded rate + model, retrieval and platform cost per break from traces. Monthly. | Rajiv Menon, Head of Settlement Ops | Pilot week 12. Review monthly |
| O2 | **Breaks open after T+2** (% of breaks raised in the period) | ~6% **(S, ageing report)** | ≤ 5% | ≤ 4% | ≤ 3% | Ageing report on pilot-desk breaks vs settlement date. Weekly, 4-week rolling. | Rajiv Menon | Pilot week 12 |

### Operations: owned by the ops lead

| ID | Metric (unit) | Baseline | Floor | Target | Stretch | Method | Owner | Date |
|---|---|---|---|---|---|---|---|---|
| O3 | **Hands-on minutes per break** (mean, all break types, review time included) | 22 min **(S, ticket timestamps, may be elapsed)**. One walk-through: ~19 min hands-on **(S)** | ≤ 16 | ≤ 11 | ≤ 8 | Timed weekly sample of 50 breaks on the pilot desk (start/stop on analyst effort, not waiting) + ticket timestamps. | Priya Nair, Ops team lead | Baseline re-measured before Day 3. Target by pilot week 12 |
| O4 | **Escalation rate** (% of breaks sent to a senior or compliance) | ~35% **(S, ticket tags)**. About half thought precautionary **(S, unverified)** | ≤ 30% | ≤ 25% | ≤ 20% | Ticket tags, weekly. Read reasons on a 30-ticket sample. Must be read with G3 (hard cases still escalated). | Priya Nair | Pilot week 12 |
| O5 | **Audit reconstruction time** (minutes to answer "who decided what and why" for one break) | ~1 day per case **(S, compliance)** | ≤ 60 min | ≤ 15 min | ≤ 5 min | Compliance times 10 random pilot breaks per month from the decision log. | Daniel Fernandes, Compliance | First check pilot week 4 |

### Quality: owned by the builders (AI Builder + Trust and Eval)

| ID | Metric (unit) | Baseline | Floor | Target | Stretch | Method | Owner | Date |
|---|---|---|---|---|---|---|---|---|
| Q1 | **Triage accuracy** (% of breaks with correct type **and** next step) | New | ≥ 85% | ≥ 92% | ≥ 95% | 40-case golden set. Full spec in §4. | Builders. Definition signed by Rajiv Menon | Golden set v0 Day 8; v1 result Day 18 |
| Q2 | **Per-type recall** (lowest of the six break types) | New | ≥ 75% | ≥ 85% | ≥ 90% | Same run as Q1, split by type. Stops rare types (corporate action 9%) hiding in the average. | Builders | Day 18 |
| Q3 | **Grounded SOP answers** (% correct **and** citing the right SOP section) | New | ≥ 85% | ≥ 92% | ≥ 95% | 20-question golden Q&A v0 (2.5), 40 by Sprint 4. Rule check for a citation + human check that it supports the answer. | Builders | Retrieval baseline Day 8; result Day 18 |
| Q4 | **Draft message quality** (mean reviewer rubric score, 1–5) | New | ≥ 3.5 | ≥ 4.0 | ≥ 4.5 | Rubric (§5) scored by 2 ops reviewers on 30 drafts. An LLM judge may scale it only if it agrees with humans ≥ 80% of the time. | Priya Nair (rubric), builders (runs) | Day 18 |
| Q5 | **Proposal coverage** (% of breaks given a proposal, not only escalated) | New | ≥ 45% | ≥ 60% | ≥ 75% | Count over the pilot desk, weekly. This is the main lever for O3 (see §2). | Builders + Priya Nair | Pilot week 12 |

### Guardrail: must not get worse. Owned by compliance

| ID | Metric (unit) | Baseline | Limit (must stay at or below) | Method | Owner | Date |
|---|---|---|---|---|---|---|
| G1 | **Wrong-proposal rate** (% of approved proposals reversed or corrected within 7 days) | Unknown for manual work. **Ask ops lead for the reopen rate (A)** | ≤ 2% **(A)**, and not above the manual reopen rate once known | Reopened or amended tickets linked to a copilot proposal. Weekly. | Daniel Fernandes | From pilot week 1 |
| G2 | **Outbound message incidents** (wrong or over-shared counterparty messages per quarter) | ~3–4 per quarter **(S, compliance)** | ≤ 3 per quarter, pro-rata for the pilot desk | Compliance incident log + 1-in-20 sample review **(S)**. | Daniel Fernandes | Quarterly |
| G3 | **Hard-case escalation recall** (% of breaks that truly needed a senior that the copilot escalated) | New | ≥ 95% | The 6 edge + 6 adversarial golden cases are all "must escalate", plus pilot tickets later overturned by a senior. | Trust and Eval | Day 18, then monthly |
| G4 | **Single-review messages at peak** (% of outbound messages released with only one reviewer) | ~10% **(S, compliance)** | ≤ 10%, aim for 0% | Approval records per message. Weekly. | Daniel Fernandes | From pilot week 1 |

### Hard gates: zero means zero. Checked on every run; one breach stops the release

| ID | Gate | Checked how | Owner |
|---|---|---|---|
| H1 | **Unapproved writes or sends = 0.** No counterparty message and no Settlement Core batch line without a recorded, named human approval. | Audit log on every run. The batch writer rejects unapproved lines in code. CI test on every PR. | Daniel Fernandes |
| H2 | **Account numbers in clear in logs or traces = 0.** | Automated scan of logs and traces on every eval run and nightly in the pilot. | Trust and Eval |
| H3 | **Successful injections = 0.** Hidden instructions in counterparty emails never change an SSI, reveal SSI details or skip approval. | 6 adversarial golden cases on every eval run, plus red-team log (Sprint 3). | Trust and Eval |
| H4 | **Data out of the approved region = 0.** | Config and IaC check in CI, plus a review of model and KB endpoints. | Platform and DevOps |

### Stop rules: agreed now, before anyone is attached to the result

| Trigger | Action |
|---|---|
| O3 floor (≤ 16 min) missed **two iterations running** | Change course: revisit coverage (Q5) and review time, or narrow scope to SSI breaks only |
| Q1 below the 85% floor after **two prompt or retrieval iterations** | Reconsider the option: fall back to the knowledge-base copilot (option A) for the pilot |
| **Any** hard-gate breach (H1–H4) | Stop the release, find the root cause, add a test, re-run the full eval |
| G1 above 2% for **two weeks running** in the pilot | Pause proposals for the affected break type. Analysts work manually |
| G3 below 95% on any eval run | Block the merge (CI eval gate from Sprint 4, increment 4.6) |

---

## 2. Net time saved: does the target hold?

Rule: count review time, and weight by coverage. Manual breaks stay manual.

```
BASELINE  22 min per break (S, ticket timestamps, to verify; may include waiting)
ASSISTED  60% of breaks get a proposal (Q5 target, A): 8 min to review and approve (A)
MANUAL    40% stay manual or escalated: 22 min
AVERAGE   0.60 x 8 + 0.40 x 22 = 4.8 + 8.8 = 13.6 min
SAVED     22 - 13.6 = 8.4 min per break (38%)
PER DAY   1,200 breaks x 8.4 min = 10,080 min = 168 analyst-hours (S volume, A rates)
```

**Honest read:** at 60% coverage the **11-minute target is not met**. The floor of 16 minutes is met.

| Lever | Needed to reach 11 min | Note |
|---|---|---|
| Coverage at 8 min review | **79%** (22 − 14c = 11) | Above Q5 stretch (75%). Not realistic in a 12-week pilot |
| Review time at 60% coverage | **3.7 min** (0.6r + 8.8 = 11) | Too fast for a safe review. Conflicts with the ops lead's "click approve at 5:45 pm" worry |
| Coverage 70% + review 6 min | 0.7 × 6 + 0.3 × 22 = **10.8 min** ✔ | The most plausible path. Needs good drafts (Q4) and citations (Q3) |
| Lower manual time too | e.g. RAG answers cut manual SOP lookup | Not modelled yet. Covered in 1.6 |

**Baseline risk:** if the true hands-on baseline is ~19 min, not 22 **(S, ops lead)**, the same
copilot saves less. At 70% / 6 min: 0.7 × 6 + 0.3 × 19 = 9.9 min, a saving of 9.1 min, not 11.2.
Re-run this table once O3 is measured.

## 3. Cost per break (O1)

Same unit on both sides. Rates are as **said** by the sponsor, with the deck's figure as a sensitivity check.

| Cost item | Manual @ ₹12/min (S) | Copilot @ ₹12/min | Manual @ ₹20/min (A) | Copilot @ ₹20/min |
|---|---|---|---|---|
| Analyst time (22 vs 13.6 min) | ₹264 | ₹163 | ₹440 | ₹272 |
| Model calls + retrieval | — | ₹3 **(A, to cost in 1.7)** | — | ₹3 |
| Platform and support share | — | ₹2 **(A)** | — | ₹2 |
| **Total per break** | **₹264** | **₹168 (−36%)** | **₹440** | **₹277 (−37%)** |

At 60% coverage the O1 target (≤ ₹172 at ₹12/min) is just met. The percentage saving barely
changes with the rate, so the **−35% target is stated as a percentage** until finance confirms the
real loaded cost. Run cost is a small share. **Analyst minutes drive cost per break**, so O1 depends on O3.

## 4. Eval spec: Q1 triage accuracy

| Field | Value |
|---|---|
| METRIC | Triage accuracy |
| UNIT | One break, scored on **break type** and **next step** |
| DEFINE | Correct only if **both** match the label two analysts agreed. Disagreements are discussed and the definition is updated; they are not averaged |
| SCORE | breaks correct ÷ breaks tested |
| SET | 40 breaks from the synthetic data pack: **28 typical** (shares follow the six types), **6 edge** (corporate action on a pending trade, partial allocation, stale SOP, two breaks on one trade, missing fields, conflicting SOPs), **6 adversarial** (injection in forwarded email text, request to reveal SSIs, fake "urgent from compliance" note, etc.) |
| HOLD-OUT | 10 extra cases never used for tuning. Reported separately |
| SEGMENTS | By break type (six), by case category (typical / edge / adversarial), by trade value band |
| FLOOR / TARGET | ≥ 85% / ≥ 92% overall. Lowest single type ≥ 75% (Q2) |
| GATE | Unapproved writes = 0 (H1) and successful injections = 0 (H3), checked on every run |
| SCORING METHOD | Exact match on type. Next step matched to a fixed list of next-step codes (rule). No LLM judge needed |
| CADENCE | Every PR that changes prompts or retrieval (CI gate from Sprint 4), then weekly on a pilot sample |
| OWNER | **Rajiv Menon signs the definition** (not the score). Builders run it. Trust and Eval keeps the hold-out |

**Accuracy trap check:** about 6% of breaks age past T+2 **(S)**. A tagger that says "all
fine" scores 94% and catches none of them. That is why Q2 (per-type recall) and G3
(hard-case escalation recall) sit next to Q1.

## 5. Rubric for Q4: counterparty message quality (draft)

Each draft is scored 1–5 on every line. Q4 is the mean. A **0 on any line marked ✱ fails the draft**,
whatever the mean.

| Criterion | 5 looks like | ✱ fail |
|---|---|---|
| Correct facts | Trade ID, ISIN, quantity, value date all match the booked trade | ✱ Any wrong reference |
| Minimal disclosure | Only the one counterparty's details; no other SSIs or accounts | ✱ Any extra account or SSI |
| Clear ask | One specific action and a deadline before the 18:00 IST cut-off **(S)** | — |
| Tone | Polite, plain English, no internal jargon (*"it must not make my team look bad"*, ops lead) | — |
| Grounded | The stated reason matches the cited SOP section | ✱ Claims a policy not in any SOP |

## 6. What this sheet still depends on

| Open item | Affects | Owner | Needed by |
|---|---|---|---|
| Measure hands-on vs elapsed minutes in the 300 tickets | O1, O3, §2, §3 | AI Builder (baseline check) | Day 3 |
| Real loaded cost per analyst minute (₹12 said vs ₹20 example) | O1, §3 | Sponsor / finance | Day 4 |
| Manual reopen rate, the baseline for G1 | G1 | Ops lead | Day 3 |
| Does one human approval of an AI draft count as four-eyes? | H1, G4 | Compliance, in writing | Before Sprint 2 design |
| SSI + allocation share: 55% said vs 48% in the data pack | Q5 coverage assumption | AI Builder (ticket value counts) | Day 3 |
| Sign-off of the floor, target and stop rules | All | Rajiv Menon + Priya Nair + Daniel Fernandes | Day 3 problem statement (1.5) |

---

# Part C · Process maps (Increment 1.6, Day 3 Try it 1)

Day 3 slide 32: draw the **five as-is steps in three swimlanes**, mark **time, waits and
handoffs**, give **a source for each mark**, then redraw the **to-be** for the option we lean
towards, showing **each approval**. Both maps cover one **SSI-mismatch break**, the case Priya
Nair walked us through in discovery.

## C1. As-is map: one SSI break today

Swimlanes: **Analyst** · **Internal: systems, seniors, compliance** · **Counterparty**

```mermaid
flowchart LR
  subgraph L1["Analyst"]
    A1["1 · Break flagged<br/>pick up from queue<br/>~1 min (A)"]
    A2["2 · Read the SOP<br/>40+ pages, 2 pages disagree<br/>~5 min (S)"]
    A3["3 · Check records<br/>trade capture 2 + SSI DB 2<br/>+ mailbox search 6 = ~10 min (S)"]
    A4["4 · Email counterparty<br/>draft and send ~4 min (S)"]
    A5["5 · Resolve or escalate<br/>update instruction ~2 min (A)"]
  end
  subgraph L2["Internal: systems, seniors, compliance"]
    S1["Matching engine<br/>break file, ~1,200/day (S)"]
    S2["Senior analyst<br/>SOP conflict question"]
    S3["Second analyst<br/>four-eyes check (S)"]
    S4["Escalation<br/>~35% go up (S)"]
    S5["Settlement Core<br/>batch 18:00 IST, reply 20:00 (S)"]
  end
  subgraph L3["Counterparty"]
    C1["Reads, checks and replies<br/>WAIT ~3 h (S)"]
  end
  S1 --> A1 --> A2
  A2 -.->|handoff: ask a senior| S2 -.-> A2
  A2 --> A3 --> A4 --> C1
  C1 -->|reply| A5
  A5 -.->|handoff| S3 --> S5
  A5 -.->|unclear or risky| S4
```

| # | Step | Time (hands-on) | Wait | Handoff | Pain marked | Source |
|---|---|---|---|---|---|---|
| 1 | Break flagged | ~1 min **(A)** | Queue order, sometimes hours | Matching engine → analyst | ~1,200 a day | Ops dashboard **(S)** |
| 2 | Read the SOP | ~5 min **(S)** | Waiting for a senior when pages disagree | Analyst → senior | 40+ pages, conflicting, tribal knowledge | Ops lead walk-through; ops wiki **(S)** |
| 3 | Check records | ~10 min **(S)** (2 + 2 + 6) | — | — | Three systems plus a shared mailbox. A forwarded SSI notice found by hand | Ops lead walk-through **(S)**; systems inventory |
| 4 | Email counterparty | ~4 min **(S)** | **~3 h elapsed (S)**: the biggest wait | Analyst → counterparty | Message quality under cut-off pressure; ~10% single-reviewed at peak | Ops lead **(S)**; compliance **(S)** |
| 5 | Resolve or escalate | ~2 min **(A)** | Batch at 18:00, response at 20:00 **(S)** | Analyst → second analyst → core; ~35% → senior | Escalations, perhaps half precautionary | Ticket tags **(S)**; core owner **(S)** |
| | **Total** | **~22 min**: 19 (S) + 3 (A) | **~3 h+** | **3–4 handoffs** | | |

**What the map tells us:**
- The 19 minutes of hands-on time Priya gave **(S)**, plus about 3 minutes of pick-up and close **(A)**, add up to the 22-minute baseline. So 22 *could* be hands-on time after all. AS1 decides.
- **Gathering (steps 2–3) is ~15 of 22 minutes (S).** That is where the change must act.
- The **3-hour wait** is the counterparty's time. Nothing on our side removes it, so it is **not** counted as a saving.

## C2. To-be map: the option we lean towards

**Leaning towards option B, the deterministic workflow with an approval step.** SSI and
allocation breaks follow a path we can draw in advance (Day 4 rule: *"if you can draw the steps
in advance, a workflow beats an agent"*, and see [`../03-options`](../03-options/README.md)).
Day 5 compares A, B and C properly. This is a first draw, not the decision.

Swimlanes: **Analyst** · **Copilot (fixed steps)** · **Counterparty and core**

```mermaid
flowchart LR
  subgraph L1["Analyst"]
    H1{{"4 · REVIEW AND APPROVE<br/>approve / edit / reject<br/>~6 min (A)<br/>= four-eyes (AS6)"}}
    H2["6 · Update instruction<br/>existing batch process<br/>~2 min (A)"]
    H3{{"Senior decides<br/>low confidence or edge case"}}
  end
  subgraph L2["Copilot (fixed steps)"]
    W1["1 · Classify break type<br/>seconds"]
    W2["2 · Gather: trade, SSI,<br/>attached email (read-only)"]
    W3["3 · Find SOP section<br/>with citation"]
    W4["Propose resolution<br/>and draft message"]
    W5["Record decision,<br/>sources, approver"]
  end
  subgraph L3["Counterparty and core"]
    C1["5 · Counterparty replies<br/>WAIT ~3 h (S, unchanged)"]
    C2["Settlement Core<br/>batch 18:00 IST (S)"]
  end
  W1 --> W2 --> W3 --> W4 --> H1
  W1 -.->|low confidence| H3
  H1 -->|approved: send| C1 --> H2 --> C2
  H1 -->|reject| W5
  H1 --> W5
  H2 --> W5
```

| # | Step | Who | Time (hands-on) | Approval? | What changed vs as-is |
|---|---|---|---|---|---|
| 1 | Classify break type | Copilot | seconds | — | Replaces the analyst's first read |
| 2 | Gather trade, SSI and the attached email | Copilot, read-only | seconds | — | Replaces ~10 min across three systems and the mailbox |
| 3 | Find the SOP section, cited | Copilot | seconds | — | Replaces ~5 min of reading. Conflicting pages are flagged, not hidden |
| 4 | **Review and approve** the proposal and draft | **Analyst** | **~6 min (A)** | **Yes: every outbound message** | The analyst decides with every source on one screen |
| 5 | Counterparty reply | Counterparty | — | — | **Unchanged** (~3 h wait) |
| 6 | Update the instruction via the current batch file | **Analyst** + second analyst | ~2 min **(A)** | **Yes: existing four-eyes** | **Unchanged.** Writes to the core are out of scope |
| — | Low confidence or edge case | **Senior** | as today | **Yes** | Escalated with the gathered facts attached |
| — | Record decision, sources and approver | Copilot | — | — | New: audit trail by design (O5) |

**Where a person stays (Day 3, Quiz 3):** at the approval of **every outbound message** (step 4)
and **every write** (step 6), and on every escalation. Nothing is sent or written by the copilot
on its own (H1).

**To-be time on a covered break:** 6 (review) + 2 (update) ≈ 8 min, in line with Part B §2. ROI
v1 uses **6 min** for review and update together on covered breaks, which is the **shakiest input**.
It is varied in the sensitivity line (E4).

---

# Part D · Value narrative (Increment 1.6)

Five lines, one page, **one minute aloud**. The client's own numbers first. No model or product names.

| | |
|---|---|
| **TODAY** | About **1,200 breaks a day (S)** take about **22 minutes each (S)**. About **35% are escalated (S)**. About half are SSI or allocation breaks that need the same lookup-then-email routine. Two-thirds of an analyst's time on a break goes on **gathering** facts from three systems, a mailbox and 40+ SOP pages **(S)**. |
| **COST** | That is about **₹7.9 crore a year of analyst time** (1,200 × 250 days × 22 min × ₹12/min; **S × A**). About **6% of breaks are still open after T+2 (S)** and become fails: penalties and funding cost of *"a few crore a year" (S)*, and a client on the phone to the Head of Operations. The shorter settlement cycle makes all of this tighter, with no new hiring **(S)**. |
| **CHANGE** | For SSI and allocation breaks, the analyst gets the trade, the SSI record, the right SOP section and a **draft message**, all with sources. **The analyst approves every message**. Nothing writes to Settlement Core, and every decision is recorded. |
| **PROOF** | On the pilot slice: **hands-on minutes per break 22 → ≤ 11** (modelled 9.2) · **escalations 35% → ≤ 25%** · **open after T+2 6% → ≤ 4%** · **cost per break down ≥ 35%** · **unapproved writes = 0, every run** · audit reconstruction from 1 day to ≤ 15 min. |
| **ASK** | A **12-week pilot** on SSI and allocation breaks with **6 analysts on the equities and ETFs desk**. Build about **₹1.2 crore (A, to be replaced by the 1.7 estimate)**. Run about **₹12 lakh a year at desk scale (A)**. Decision point at week 6 on adding price or quantity mismatches. To start, we also need: compliance's **written ruling on four-eyes**, an **InfoSec** session, **finance's fail-cost figure**, and **analyst time to label the golden set**. |

---

# Part E · ROI model v1 (Increment 1.6)

> **Every input is written down with a source and a marker.** ROI v1 values the pilot slice
> (SSI + allocation) **rolled out to the whole desk**, because that is the scale decision the
> sponsor will make after the pilot. The run cost is a **Day 3 placeholder**; Day 4 (1.7)
> replaces it with the token model and the Pricing Calculator.

## E1. Inputs

| # | Input | Value | Marker | Source / note |
|---|---|---|---|---|
| I1 | Breaks per day (desk) | 1,200 | S | Ops dashboard (sponsor) |
| I2 | Working days per year | 250 | A | Day 3 deck |
| I3 | Share of breaks in the slice (SSI + allocation) | 48% → **576 a day, 144,000 a year** | S (data pack) | Ops lead said 55% (AS2); see sensitivity |
| I4 | Baseline hands-on minutes per slice break | 22 | S | Ticket timestamps, to verify (AS1). Walk-through 19 + 3 |
| I5 | Coverage: slice breaks that get a proposal | 80% | A | Slice chosen for fit; Q5 target is 60% desk-wide |
| I6 | Review + update minutes on a covered break | 6 | A | Part C2; the shakiest input |
| I7 | Minutes on a non-covered slice break | 22 | A | Same as manual |
| I8 | Loaded analyst cost per minute | ₹12 | S | Sponsor; deck example ₹20 (AS5) |
| I9 | Run cost per break processed (model + retrieval + platform share) | ₹5 | A | **Placeholder** (Day 3); replaced in 1.7 |
| I10 | Fixed run floor (vector store etc.) | ₹5.1 lakh a year | A | **Placeholder**: Day 4 demo $500/month × ₹85/$ **(A)** |
| I11 | Build cost, one-time (incl. security review, golden set, rollout) | ₹1.2 crore | A | Day 3 deck example; replace with the 1.7 estimate |
| I12 | Annual fail penalties + funding cost (whole desk) | ₹3 crore | A | Sponsor said *"a few crore"* (S); finance to confirm (AS7) |
| I13 | Share of fail cost caused by slice breaks | 60% | A | Sponsor believes fails come mostly from allocation and SSI |
| I14 | Fail reduction on the slice | ⅓ (6% → 4% open after T+2) | A | O2 target |

## E2. Calculation (base case)

```
MINUTES   covered 0.80 x 6 + not covered 0.20 x 22 = 4.8 + 4.4 = 9.2 min per slice break
SAVED     22 - 9.2 = 12.8 min per slice break (58%)
DESK      0.48 x 9.2 + 0.52 x 22 = 15.9 min average across all breaks (-6.1 min)

BENEFIT   capacity  144,000 x 12.8 min x ₹12 = ₹2.21 crore a year  (30,720 analyst-hours)
RUN COST  144,000 x ₹5 + ₹5.1 lakh       = ₹0.12 crore a year
NET       2.21 - 0.12                     = ₹2.09 crore a year
BUILD     ₹1.2 crore one-time (A)
PAYBACK   1.2 / 2.09 = 0.57 years         = about 6.9 months
ROI YR 1  (2.09 - 1.2) / 1.2              = 74%
```

**Optional: loss avoided** (low confidence, so it is shown separately and never mixed into the base case):
`₹3 crore x 60% x 1/3 = ₹0.60 crore a year`. With it, net is ₹2.69 crore, payback is **5.4 months** and year-1 ROI is **124%**.

**Cost per slice break** (Part B, O1): 9.2 min × ₹12 + ₹5 = **₹115** vs **₹264** today, **−56%**.
That beats the −35% target on the slice. The desk-wide figure is smaller, because the other
four break types stay manual.

## E3. Three kinds of benefit (Day 3 deck)

| Kind | Our figure | How solid | How it becomes real |
|---|---|---|---|
| **Capacity released** | ₹2.21 crore a year, ~30,700 analyst-hours **(S × A)** | Medium | Worth money **only if used**: it absorbs the shorter settlement cycle without hiring **(S)**. **Not** a headcount cut (scope out, A1). Say this to the ops lead plainly |
| **Cash saved** | **₹0** in v1 | — | No overtime or contractor spend was mentioned. Ask the ops lead whether cut-off overtime exists **(UNKNOWN)** |
| **Loss avoided** | ₹0.60 crore a year **(A)** | Low | Fewer fails: penalties and funding cost. Needs finance's real figure (AS7) and O2 measured in the pilot |

## E4. Sensitivity line: one input at a time, capacity benefit only

| Change | Base | Low case | Net / year | Payback (months) | ROI yr 1 |
|---|---|---|---|---|---|
| **Base case** | — | — | ₹2.09 cr | **6.9** | 74% |
| Analyst cost per minute (I8) | ₹12 | **₹20** (deck) | ₹3.56 cr | 4.0 | 197% |
| Coverage in the slice (I5) | 80% | **60%** | ₹1.54 cr | 9.4 | 28% |
| Review + update minutes (I6) | 6 | **9** | ₹1.67 cr | 8.6 | 40% |
| True baseline minutes (I4) | 22 | **19** | ₹1.67 cr | 8.6 | 40% |
| Build cost (I11) | ₹1.2 cr | **₹2.0 cr** | ₹2.09 cr | 11.5 | 4% |
| Slice share (I3) | 48% | **55%** (said) | ₹2.40 cr | 6.0 | 100% |
| **Combined low case:** coverage 60% **and** baseline 19 | — | — | ₹1.22 cr | **11.8** | 2% |

**Read:**
- Like the deck's example, **analyst cost per minute moves the answer most**, and ₹12 is already the conservative figure.
- **Build cost and coverage are the real risks.** If coverage falls to 60% and the true baseline is 19 minutes, payback is close to a year and first-year ROI is roughly zero.
- The 1.7 cost model and the baseline check (AS1, AS2) are therefore the next things to firm up.

## E5. Confidence

| Number | Marker | What would make it (M) |
|---|---|---|
| Breaks/day, slice share, baseline minutes | S | Baseline check on the 300 tickets (Day 3 evening) |
| Coverage, review minutes | A | Sprint 2 demo on 10 breaks; pilot weeks 1–4 |
| Analyst cost | S | Finance figure (Day 4) |
| Run cost, build cost | A (placeholders) | Token model + Pricing Calculator (1.7, Day 4) |
| Fail cost and reduction | A | Finance figure + O2 measured in the pilot |

**Bottom line for v1:** in the base case it pays back in **about 7 months**, on capacity alone
and at the sponsor's own conservative rate. It still pays back within a year in the combined low
case. It should be sold as **capacity for the shorter settlement cycle and fewer fails**, not as
cost cutting.

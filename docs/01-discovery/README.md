# 01 · Discovery: interview notes (Increment 1.3)

> **SYNTHETIC DATA.** These notes are invented for the FDE training exercise. Northbridge
> Securities, every person, every quote and every number below is fictional. No real client
> data is used anywhere in this repo.

This folder holds the evidence for increments **1.1–1.4** (stakeholder map, pain-point log,
interviews and system inventory, success criteria). This file covers the three Day 2
role-played interviews, in the format from the Day 2 deck:

- **Interview arc:** Open → Walk the case → Quantify → Constraints → Success and close.
- **Live-notes buckets:** FACTS · ASSUMED · UNKNOWN · QUOTES · PEOPLE.
- **Every number is marked:** **(S)** said by the stakeholder · **(M)** measured from data
  · **(A)** assumed by us. On Day 2 nothing is measured yet, so most numbers are (S) or (A).
  The baseline check on the ticket data before Day 3 turns some (S) into (M).

| # | Stakeholder (fictional) | Role | Stance going in | Led by | Note-taker | Time |
|---|---|---|---|---|---|---|
| 1 | **Rajiv Menon** | Head of Settlement Operations (sponsor) | Champion; wants "full automation" | Client Lead | Trust and Eval | 15 min |
| 2 | **Priya Nair** | Ops team lead (equities and ETFs desk) | Cautious about adoption | Client Lead + AI Builder | Solution Architect | 15 min |
| 3 | **Daniel Fernandes** | Compliance officer (operations compliance) | Gatekeeper | Client Lead + Trust and Eval | Platform and DevOps | 15 min |

---

## Interview 1 · Head of Settlement Operations (sponsor)

**Rajiv Menon** · 15 min · in person · notes reviewed with the team straight after the interview.

### Open
- Purpose given: understand how breaks are handled today and what success would look like
  for a pilot. Asked about the work, not a solution. Permission to take notes: yes.
- He opened with his position before any question: *"I want this fully automated by next quarter."*

### Walk the case
- We asked: *"What happened with the last break that hurt you?"*
- Two days ago a block trade for a pension-fund client was split wrongly across sub-accounts.
  The counterparty affirmed against the wrong allocation. It was found at T+1 afternoon and
  missed settlement. He heard about it from the client's COO, not from his own desk.
- What hurt was the **client call and the penalty**, not the analyst's time.

### Quantify
- Desk volume: about **40,000 trades a day (S)**, about **1,200 breaks a day (S, ops dashboard)**.
- He believes about **35% of breaks get escalated (S, ticket tags)**. He thinks that is "far too high".
- Breaks open after T+2: about **6% (S, ageing report)**. *"That's the number the board sees."*
- Settlement-fail penalties and funding cost: *"a few crore a year"* **(S, no source; asked for the finance figure)**.
- Cost per break: he does not know. He suggested the loaded analyst cost is *"about 12 rupees a minute"*
  **(S)**. Note: the Day 2 deck worked example uses ₹20/min **(A)**. Reconcile before the ROI model (1.6).
- Headcount: about **45 analysts (S)** across two shifts. No hiring planned for the shorter settlement cycle.

### Constraints
- Budget: *"I'll set a cap once I see a cost model."* No figure given **(UNKNOWN)**.
- Timeline: wants a pilot result *"before the next board pack"*, about **12 weeks (S)**.
- He accepted that compliance owns the rules on outbound messages. He was not sure what those rules are.

### Success and close
- Unpacking "full automation" (deck method):
  - FDE: *"What would full automation look like on a normal Tuesday?"*
    Rajiv: *"Analysts wouldn't touch routine breaks."*
  - FDE: *"Which breaks do you count as routine?"* Rajiv: *"The ones that follow the SOP, I think."*
  - FDE: *"About how many is that?"* Rajiv: *"I'd have to check. Ask Priya."* → **UNKNOWN**
  - FDE: *"What's the worst that happens if one is handled wrongly?"*
    Rajiv: *"A fail. Penalties, and a client on the phone to me."*
- We asked: *"If analysts still clicked approve, but each break took half the time and fails dropped, would that count?"*
  He paused, then said *"…if the numbers move, yes. I don't care who presses the button."*
  → The real goal is **fewer fails and less handling time**, not zero human touch.
- **Playback (3 sentences):** You want fewer settlement fails and lower cost per break before
  the shorter settlement cycle arrives, without adding risk. "Full automation" really means
  analysts stop spending time on routine, SOP-driven breaks. You would accept a human
  approval step if it clearly cuts handling time and fails. *Confirmed: "That's fair."*

### Live notes

| Bucket | Notes |
|---|---|
| **FACTS** | ~40,000 trades/day (S) · ~1,200 breaks/day (S, ops dashboard) · ~35% escalated (S, ticket tags) · ~6% open after T+2 (S, ageing report) · ~45 analysts, two shifts (S) · pilot horizon ~12 weeks (S) |
| **ASSUMED** | "Routine" = follows an SOP end to end (A, check tickets) · fails are driven mostly by allocation and SSI errors (A) · ₹20/min deck figure vs ₹12/min said (A, reconcile) |
| **UNKNOWN** | Share of breaks that are "routine" → **ops lead** · Annual penalty and funding cost → **finance** · Pilot budget cap → **sponsor, after cost model** · Who signs off the go-live → **sponsor + compliance?** |
| **QUOTES** | *"I want this fully automated by next quarter."* · *"That's the number the board sees."* · *"I don't care who presses the button — if the numbers move."* · *"A fail. Penalties, and a client on the phone to me."* |
| **PEOPLE** | Rajiv Menon (sponsor) · Priya Nair (ops lead, "ask Priya") · Finance controller (penalty data, *new*) · Board / COO (audience for the readout) |

**Success words heard:** *fewer fails*, *cheaper per break*, *faster*, *no new risk*, *routine breaks handled*, *before the shorter cycle*.

---

## Interview 2 · Ops team lead

**Priya Nair** · 15 min · at her desk. She shared her screen to show a ticket. All values shown were synthetic.

### Open
- Purpose given. She asked straight away: *"Is this about cutting my team?"* We said the goal
  is handling time and fails, and that headcount is not part of our brief. She relaxed a little.
- Opening line: *"My analysts know what they're doing."*

### Walk the case
- We asked: *"Walk me through the last break you chased, step by step."*
- An **SSI mismatch** on a USD equity trade with a broker counterparty:
  1. The break appears in the morning exception queue (break file from the matching engine).
  2. The analyst opens trade capture to check the booked trade. *~2 min* **(S)**
  3. She opens the SSI database for the counterparty record. *~2 min* **(S)**
  4. She searches the shared mailbox for recent emails from that counterparty. Found an
     SSI-change notice, forwarded twice, with the new custodian details pasted inline. *~6 min* **(S)**
  5. She checks the ops wiki SOP for SSI changes. Two pages disagree on whether a phone
     call-back is required. Asked a senior. *~5 min* **(S)**
  6. She drafts an email to the counterparty asking them to confirm, sends it, and waits.
     *~4 min to write* **(S)**, then **3 hours** of elapsed waiting **(S)**.
  7. On reply, she updates the instruction. A second analyst checks it before release.
- Hands-on effort is about **19 min (S)**. Elapsed time is half a day, mostly waiting.
  Ticket timestamps measure elapsed time, so the 22-minute baseline **may mix effort and waiting (A)**.

### Quantify
- *"Most of the day is chasing."* About **55% of breaks are SSI mismatches or missing allocations (S)**.
  Both are fixed by checking a reference record and then emailing the counterparty.
- She thinks **about half** of the escalations are *"just-in-case"*: juniors escalate because
  the SOP is unclear, not because the break is hard **(S, no data; check ticket tags)**.
- New joiners take about **3 months (S)** to work on their own, mostly learning which SOP
  pages are out of date.
- Counterparty emails: about **1 in 5 (S)** contain forwarded text from a third party
  (custodian, client or another broker).

### Constraints
- Analysts must stay in control of anything that goes to a counterparty. *"If it sends rubbish
  with our name on it, I'm the one apologising."*
- Message quality matters: tone, correct references (trade ID, ISIN, value date), no internal jargon.
- Cut-off pressure: everything for the day must be ready before the Settlement Core batch at
  **18:00 IST (S)**. Responses come back by **20:00 (S)**, after the day shift has left.
- She raised a gatekeeper: *"Information security will never agree to you reading our mailbox."*
  We asked who in security, what they would need to see, and whether she could introduce us.
  → Name: **Arjun Rao, InfoSec** (*new stakeholder*).

### Success and close
- We asked: *"What worries you most?"* *"That they stop thinking. If the tool is wrong and
  confident, a tired analyst at 5:45 pm will click approve."*
- What would good look like: *"It does the gathering — trade, SSI, the right SOP section,
  a draft — and my analyst decides."* She wants to see the source for every suggestion.
- **Playback (3 sentences):** Your analysts spend most of their effort gathering data and
  chasing, not deciding, especially on SSI and allocation breaks. You would welcome a tool that
  gathers the facts, cites the right SOP and drafts the message, as long as the analyst stays
  the decision-maker. Your biggest worry is analysts trusting a confident wrong answer under
  cut-off pressure. *Confirmed, with an addition: "and it must not make my team look bad."*

### Live notes

| Bucket | Notes |
|---|---|
| **FACTS** | SSI walk-through ≈ 19 min hands-on (S) + ~3 h waiting (S) · ~55% of breaks are SSI or allocation (S) · ~1 in 5 counterparty emails include forwarded text (S) · Settlement Core batch at 18:00 IST, response by 20:00 (S) · New joiners ~3 months to work alone (S) · second-analyst check before release (S) |
| **ASSUMED** | The 22-min baseline is elapsed time, not effort (A, check timestamps vs effort) · about half of escalations are precautionary (A, check ticket tags) · SOP conflicts drive escalations (A) |
| **UNKNOWN** | Effort vs elapsed split in tickets → **baseline check on ticket data** · Which SOP pages are stale, and who owns them → **ops wiki owner (?)** · Mailbox access rules → **InfoSec (Arjun Rao)** · Share of "routine" breaks (from interview 1) → partly answered: ~55% follow a lookup-then-email pattern (S) |
| **QUOTES** | *"My analysts know what they're doing."* · *"Is this about cutting my team?"* · *"Most of the day is chasing."* · *"It does the gathering … and my analyst decides."* · *"If the tool is wrong and confident, a tired analyst at 5:45 pm will click approve."* |
| **PEOPLE** | Priya Nair (ops lead) · Senior analysts (the people escalations go to) · **Arjun Rao, InfoSec** (*new*) · Ops wiki / SOP owner (*unknown*) · Matching-engine team (break file source, *new*) |

**Success words heard:** *does the gathering*, *analyst decides*, *shows the source*, *good messages*, *ready before cut-off*, *fewer just-in-case escalations*.

---

## Interview 3 · Compliance officer

**Daniel Fernandes** · 15 min · video call. He asked for a copy of the notes afterwards (sent).

### Open
- Purpose given. Opening line: *"Nothing goes to a counterparty without four eyes."*
- He asked where the data goes before we asked anything. We noted it and said we would come
  back to it under constraints.

### Walk the case
- We asked: *"Tell me about the last outbound message that caused a compliance issue."*
- An analyst sent a counterparty a full list of SSIs (account numbers included) for several funds
  instead of only the one in question. It was caught a day later. An internal incident was
  raised, but no regulatory report was needed. *"The fix was trivial; the exposure wasn't."*
- He reviews about **1 in 20 (S)** outbound messages after the fact as a sample check. He wants
  that control to stay or get better.

### Quantify
- Policy: **every outbound counterparty message needs a second person (S, four-eyes policy extract)**.
  In practice, he estimates about **10% (S)** of messages go out on a single review during peak.
- Audit evidence: he must reconstruct *who decided what and why* within **5 working days (S)**
  of an audit request. Today that takes about **1 day per case (S)** of searching emails and tickets.
- Incidents from wrong or over-shared outbound messages: about **3–4 a quarter (S)**. None reportable this year.
- Data rules: **SSI data is classified confidential (S)**. **Data must stay in the approved AWS
  region (S)**. No counterparty data in a public model or tool.

### Constraints
- **No autonomous writes** into Settlement Core. The batch file may only contain instructions
  that a named human approved **(S)**.
- An AI may **draft**. A human must **approve, and the approval must be recorded** together with
  the draft, the edits and the sources used.
- Explainability: *"If I can't see why it proposed something, it didn't happen."*
- He is worried about instructions hidden in counterparty emails (forwarded text telling the
  tool to change an SSI). Ops lead's 1-in-5 forwarded-email figure is relevant here.
- He mentioned the shorter settlement cycle and the EU AI Act / DPDP points as things the
  governance panel will ask about later (Sprint 3). Not a blocker today.

### Success and close
- We asked: *"What would you need to see to sign off a pilot?"*
  1. A draft-and-approve flow: no message or write without a recorded human approval.
  2. A full audit trail per break: input, sources, draft, edits, approver, timestamp.
  3. Account numbers masked in logs and anything outside the core systems.
  4. Evidence it was tested against bad inputs, including manipulated emails.
- Hidden stance confirmed: *"I'll approve a draft-and-approve flow with a full audit trail.
  I won't approve anything that sends on its own."*
- **Playback (3 sentences):** Your hard line is that nothing reaches a counterparty or the
  settlement core without a recorded human approval. You would support a pilot where the tool
  drafts and a human approves, if every decision is auditable and SSI data stays protected and
  in-region. You also want evidence it resists manipulated emails before it goes near live
  traffic. *Confirmed: "Yes — and I want to see the audit trail working, not a slide about it."*

### Live notes

| Bucket | Notes |
|---|---|
| **FACTS** | Four-eyes on all outbound counterparty messages (S, policy) · ~10% of messages single-reviewed at peak (S) · sample review ~1 in 20 messages (S) · audit reconstruction within 5 working days (S), ~1 day per case today (S) · ~3–4 outbound incidents/quarter (S) · SSI = confidential (S) · data must stay in the approved AWS region (S) · no autonomous writes to Settlement Core (S) |
| **ASSUMED** | An approval recorded by the copilot can count as the second pair of eyes (A, **must confirm**) · masking account numbers in logs is enough for traces (A, check with InfoSec) |
| **UNKNOWN** | Does an AI draft + one human approval satisfy four-eyes, or are two humans still needed? → **compliance, in writing** · Retention period for audit records → **compliance / records team** · Which AWS region is approved → **enterprise architect** · Regulatory reporting threshold for outbound incidents → **compliance** |
| **QUOTES** | *"Nothing goes to a counterparty without four eyes."* · *"The fix was trivial; the exposure wasn't."* · *"If I can't see why it proposed something, it didn't happen."* · *"I won't approve anything that sends on its own."* · *"I want to see the audit trail working, not a slide about it."* |
| **PEOPLE** | Daniel Fernandes (compliance) · Records / retention team (*new*) · Enterprise architect (approved region, *already on map*) · InfoSec (Arjun Rao, also named by ops lead) · AI governance panel (Sprint 3) |

**Success words heard:** *four eyes*, *full audit trail*, *explainable*, *draft and approve*, *nothing sends on its own*, *masked*, *in-region*, *tested against bad emails*.

---

## Synthesis across the three interviews (Lab 4 input)

### Where they agree and where they pull apart

| Theme | Head of Ops | Ops lead | Compliance | Implication |
|---|---|---|---|---|
| Human in the loop | "Don't care who presses the button" if numbers move | Analyst must decide | Recorded human approval, always | **Draft-and-approve** satisfies all three. Not "full automation". |
| What success is | Fewer fails, lower cost per break | Less gathering and chasing, good messages | No unapproved sends, full audit | Outcome, operations and guardrail metrics are all needed (deck's four families) |
| Biggest risk | Fails and client calls | Confident wrong answers at cut-off | Data exposure, manipulated emails | Guardrail: wrong-proposal rate; gate: unapproved writes = 0 |
| Data and access | Not raised | Mailbox access worry | Confidential SSI, in-region | InfoSec interview needed before Sprint 2 |

### Numbers to verify (baseline check before Day 3)

| Number | Value | Marker | How we will check |
|---|---|---|---|
| Breaks per day | ~1,200 | S | Count in the 300 historical tickets, scaled; ops dashboard export |
| Mean handling time | 22 min (elapsed?) vs ~19 min hands-on | S | Ticket `opened_at`/`closed_at`; compare with any effort field |
| Escalation rate | ~35%, maybe half precautionary | S | Ticket tags; read the escalation reasons |
| Open after T+2 | ~6% | S | Ageing report / ticket close dates vs settlement date |
| SSI + allocation share | ~55% (data pack says 28% + 20% = 48%) | S | Ticket `break_type` value counts. **Gap to explain** |
| Loaded analyst cost | ₹12/min (said) vs ₹20/min (deck example) | S / A | Ask sponsor or finance for the real figure |
| Single-reviewed messages at peak | ~10% | S | Sample of outbound emails vs approval records |

### Draft pain-point candidates (feed into increment 1.2)

1. **Gathering facts across 3–4 systems** for every break (trade capture, SSI DB, mailbox, wiki). *Candidate: workflow + tools.*
2. **Conflicting or stale SOPs** cause precautionary escalations. *Candidate: RAG with citations, plus an SOP clean-up owner. Not just AI.*
3. **Drafting counterparty messages** under cut-off pressure. *Candidate: LLM drafting with human approval.*
4. **Waiting on counterparty replies** (elapsed time). *Not an agent problem: a workflow or RPA chase.*
5. **Allocation logic errors** on block trades. *Rule, deterministic. Rejected as an agent candidate.*
6. **Audit reconstruction takes ~1 day per case.** *Candidate: structured decision log by design.*
7. **Insufficient-securities funding decisions.** *Human decision with a deterministic alert. Rejected as an agent candidate.*

### Open unknowns and owners

| Unknown | Owner | Needed by |
|---|---|---|
| Real loaded cost per analyst minute | Sponsor / finance | Day 4 (cost model) |
| Annual penalty and funding cost from fails | Finance controller (*new*) | Day 3 (value narrative) |
| Does AI draft + one human approval meet four-eyes? | Compliance (in writing) | Before Sprint 2 design |
| Mailbox and SSI access rules | InfoSec, Arjun Rao (*new*) | Before Sprint 2 |
| Approved AWS region | Enterprise architect | Day 3 |
| SOP owner, and which pages are stale | Ops lead to nominate | Sprint 2 (KB build) |
| Audit record retention period | Compliance / records | Sprint 3 |

### New stakeholders to add to the map (increment 1.1)

- **Arjun Rao, Information Security:** named by both the ops lead and compliance. Sceptic. Gatekeeper for data access.
- **Finance controller:** owns penalty and funding-cost data for the value case.
- **Matching-engine team:** source of the daily break file.
- **Records / retention team:** audit-trail retention.
- **SOP / ops wiki owner:** not yet identified.

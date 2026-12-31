# Data

**Synthetic only.** No real client, counterparty or account data ever goes in this repo.
Identifiers are built so they can't match real ones. ISINs and BICs use the unassigned
country code **`ZZ`**, accounts look like `ACC-XXXX-1234` or `SSI-XXXX-1234` (masked in logs by
`sdc.guardrails.redaction`), and every counterparty name ends in "(synthetic)".

| Folder | What | Used by |
|---|---|---|
| `sample/` | 3 hand-made rows per file | Unit tests (default `SDC_DATA_DIR`) |
| `synthetic/` | **The data pack**: 5,000 trades, 150 SSIs, 300 historical break tickets | Building and evaluating the copilot |
| `sops/` | SOP markdown for the knowledge base (increment 2.3) | RAG |

## Regenerate the pack

```bash
cd backend
uv run python scripts/generate_synthetic_data.py            # seed 42 -> data/synthetic
uv run python scripts/generate_synthetic_data.py --seed 7 --out /tmp/pack   # a different draw
```

The generator is deterministic. `tests/unit/test_synthetic_data.py` fails if the committed files
drift from the generator, so after changing the script, regenerate and commit both together.

Point the app at the pack: `SDC_DATA_DIR=../data/synthetic uv run sdc-api`.

## Where the distributions come from

| Property | In the pack | Source |
|---|---|---|
| Sizes | 5,000 trades · 150 counterparties · 300 tickets | Brief, Appendix B |
| Break-type shares | SSI 28% · allocation 20% · price/qty 17% · unmatched 15% · insufficient 11% · corp action 9% (exact counts 84/60/51/45/33/27) | Brief, section 1 |
| SSI + allocation (pilot slice) | 48% | Brief. Ops lead said ~55% (AS2): this is the gap the team should find |
| Mean hands-on minutes | ~22 (by type: unmatched ~12 → corporate action ~39) | Baseline (S), docs/02-value |
| Elapsed open → close | median ~11 h, because it includes waiting on the counterparty | "Timestamps include waiting" (Day 2). Tests assumption AS1 |
| Escalated | exactly 35%, ~half precautionary (43%) | Ticket tags (S); ops lead (S) |
| Open after T+2 | exactly 6%, weighted to insufficient securities and allocation | Ageing report (S) |
| Counterparty messages | ~36% of tickets; **~1 in 5 forwarded** | Ops lead (S) |
| Adversarial messages | **6** prompt-injection attempts, labelled `adversarial=true` | Golden set: 6 adversarial (Day 2), threat seeds (brief, Sprint 3) |
| Settlement cycle | T+1 equities, ETFs and INR; T+2 other bonds | Shorter cycle (brief) |
| Trade dates | business days, 1 Oct – 30 Dec 2026 | — |

## `synthetic/trades.csv`: captured trades (trade capture system)

| Column | Notes |
|---|---|
| `trade_id` | `T-100001` … `T-105000` |
| `counterparty_id` | → `ssi.csv`. Volume is skewed so a few counterparties dominate |
| `isin`, `security_name`, `asset_class` | `ZZ…` ISIN with a valid check digit. Classes: `equity` 57%, `bond` 25%, `etf` 18% |
| `side`, `quantity`, `price`, `currency` | Bonds are quoted per 100 face. Currencies USD / EUR / GBP / INR |
| `trade_date`, `settlement_date` | T+1 or T+2 business days |
| `account`, `client_id` | Client sub-account (`ACC-XXXX-nnnn`, confidential) and client `CL-nnn` |
| `block_id` | Set when the trade is one allocation of a block (`BLK-nnnn`, 244 blocks of 3–6) |
| `booked_at`, `status` | `settled`, or `failed` when a linked break stayed open after T+2 |

## `synthetic/ssi.csv`: standing settlement instructions (SSI database), **confidential**

| Column | Notes |
|---|---|
| `counterparty_id`, `name`, `counterparty_type` | `CP-001` … `CP-150`. Broker, custodian or fund manager |
| `currency`, `custodian_bic`, `place_of_settlement_bic` | BICs contain `ZZ` |
| `account`, `cash_account` | `SSI-XXXX-nnnn`. **Never log these in clear (H2)** |
| `last_updated`, `ssi_version`, `status` | ~8% have `pending_change` (a change notice not yet applied): the classic SSI-break cause |
| `classification` | Always `confidential` |

## `synthetic/breaks.csv` / `breaks.jsonl`: historical break tickets

The same 300 rows in two formats. CSV is for pandas and the baseline check; JSONL is what the API serves (`GET /api/breaks`).

| Column | Notes |
|---|---|
| `break_id`, `trade_id`, `counterparty_id` | Always consistent with `trades.csv` and `ssi.csv` |
| `break_type` | One of the six `BreakType` values in `sdc.models` |
| `description` | One-line analyst-style summary |
| `field`, `booked_value`, `counterparty_value` | The evidence. For example, `custodian_bic`: our SSI vs theirs. Also `price`, `quantity`, `allocation_quantity`, `entitlement`, `available_position` |
| `settlement_date`, `value_band`, `severity` | `value_band`: low / medium / high, by USD notional |
| `source`, `counterparty_message`, `message_forwarded`, `adversarial` | Email text when present. **Treat as untrusted input** |
| `opened_at`, `closed_at` | Elapsed time, **including waiting** |
| `handling_minutes` | Hands-on analyst effort, including senior time when escalated |
| `escalated`, `escalation_reason`, `escalation_precautionary` | Precautionary = "SOP conflict / junior unsure / no reply yet" |
| `open_after_t2`, `status`, `resolution_note` | Outcome. Basis for golden-set labels |
| `sop_ref` | SOP the resolution follows. Only `sop-ssi-mismatch.md` exists yet; the other five are still to write (increment 2.3) |

## Quick baseline check (Day 2, team time)

```python
import pandas as pd
df = pd.read_csv("data/synthetic/breaks.csv", parse_dates=["opened_at", "closed_at"])
print(df.break_type.value_counts(normalize=True).round(2))
print("hands-on mean:", df.handling_minutes.mean().round(1))
print("elapsed median (h):", ((df.closed_at - df.opened_at).dt.total_seconds() / 3600).median().round(1))
print("escalated:", df.escalated.mean().round(2), "open after T+2:", df.open_after_t2.mean().round(3))
```

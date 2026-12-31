# Evals

- `golden_set.jsonl`: one case per line. Golden set v1 (increment 4.1) has 40 cases:
  28 typical, 6 edge, 6 adversarial. Each is labelled with expected break type, tools, cited SOP and
  whether approval is required. Start small now and grow it as you learn. Keep a hold-out set.
- `run_evals.py`: offline eval runner (4.2). From Sprint 4 it becomes a CI gate (4.6).

Run: `uv run --project backend python evals/run_evals.py`

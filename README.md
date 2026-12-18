# Security Alert Triage Assistant

COSC 490 bootcamp project. A local-first assistant that helps an analyst triage security alerts, built up week by week.

## Quick start

Run these from the project folder:

```bash
uv sync
uv run pytest
uv run scripts/hello_ollama.py
uv run scripts/tool_check.py --trials 3
```

`uv sync` creates `.venv` and installs dependencies; `uv run pytest` runs the tests. The two scripts need Ollama running with `qwen3:4b-instruct` pulled.

## Layout

- `src/triage_assistant/`: application code
- `tests/`: pytest tests
- `scripts/`: Week 0 environment checks
- `data/`: synthetic sample data (no real alerts)
- `docs/week1/`: Week 1 inputs: analyst brief, spec template, flawed-spec warm-up, Python on-ramp, review exercise

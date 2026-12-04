# Security Alert Triage Assistant

COSC 490 bootcamp project. A local-first assistant that helps an analyst triage security alerts, built up week by week.

## Quick start

```bash
uv sync                              # create .venv and install dependencies
uv run pytest                        # run the tests
uv run scripts/hello_ollama.py       # first call to the local model (Ollama must be running)
uv run scripts/tool_check.py --model qwen3:4b   # measure tool-calling reliability
```

## Layout

- `src/triage_assistant/`: application code
- `tests/`: pytest tests
- `scripts/`: Week 0 environment checks

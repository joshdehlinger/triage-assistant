# Week 0 Setup Notes

## Machines
| Machine | Chip | RAM | macOS |
|---|---|---|---|
| Office iMac | Apple M1 | ? | ? |
| MacBook Pro 13" (2020) | Apple M1 | 16 GB | Golden Gate 27.2.1 |

## Models (laptop, `tool_check.py --trials 3`)
| Model | Ollama ID | Size | Load + first reply | Case medians | Required pass |
|---|---|---|---|---|---|
| `qwen3:4b-instruct` (chosen) | `0edcdef34593` | 2.5 GB | 0.6 s | 1.2–4.1 s | 100% |
| `qwen3:8b` (`--no-think`) | `500a1f067a9f` | 5.2 GB | 1.2 s | 2.1–7.3 s | 100% |

Both passed every case 3/3, including the optional two-tools case. 8b is about 2x slower.
iMac results: see pilot log.

## Problems hit
- zsh breaks on inline `# comments` in pasted commands. Keep comments out of commands.
- Zip downloads and Finder copying drop dot files. Clone with Git instead.
- Pasting a command block before Ollama was installed made every line fail. Install, check `ollama --version`, then run the rest.
- Plain `python3` on the laptop is Homebrew 3.9. Use `uv run` and the `.venv` interpreter.

## Week 1
This took me about 30 mins to skim through. I liked to latter 2 papers as they were more about how SE now fits in the new AI landscape and what impacts future careers might have. The 2 VS Code links were good but felt more like resources than readings. 
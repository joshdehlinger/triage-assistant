# Week 0 Setup Notes

## Machines
| Machine | Chip | RAM | macOS |
|---|---|---|---|
| Office iMac | Apple M1 | ? | ? |
| MacBook Pro 13" (2020) | Apple M1 | 16 GB | Golden Gate 27.2.1 |

## Model
- `qwen3:4b-instruct`, Ollama ID `0edcdef34593` (2.5 GB)
- Laptop `tool_check.py --trials 3`: all cases 3/3, required pass rate 100%, load + first reply 0.6 s, case medians 1.2–4.1 s
- iMac results: see pilot log

## Problems hit
- zsh breaks on inline `# comments` in pasted commands. Keep comments out of commands.
- Zip downloads and Finder copying drop dot files. Clone with Git instead.
- Pasting a command block before Ollama was installed made every line fail. Install, check `ollama --version`, then run the rest.
- Plain `python3` on the laptop is Homebrew 3.9. Use `uv run` and the `.venv` interpreter.
"""Week 0: first call to a model through the OpenAI-compatible API.

Defaults to the local Ollama server. Run from the project root:
    uv run scripts/hello_ollama.py
    uv run scripts/hello_ollama.py --model qwen3:8b
    uv run --env-file .env.nrp scripts/hello_ollama.py     # a remote service
"""

import argparse
import re
import time

from triage_assistant.llm import load_config, make_client


def strip_thinking(text: str) -> str:
    """Remove <think>...</think> blocks that some reasoning models include."""
    return re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL).strip()


def main() -> None:
    config = load_config()
    parser = argparse.ArgumentParser(description="Say hello to a model.")
    parser.add_argument("--model", default=config.model, help="model name (default: LLM_MODEL or qwen3:4b)")
    args = parser.parse_args()
    client = make_client(config)

    where = "local" if config.is_local else config.base_url
    start = time.perf_counter()
    response = client.chat.completions.create(
        model=args.model,
        messages=[
            {"role": "system", "content": "You are a concise security analyst."},
            {"role": "user", "content": "In one sentence, what is a CVSS score?"},
        ],
    )
    elapsed = time.perf_counter() - start

    answer = strip_thinking(response.choices[0].message.content or "")
    print(answer)
    usage = response.usage
    tokens = f"{usage.prompt_tokens} in / {usage.completion_tokens} out" if usage else "n/a"
    print(f"\n[{args.model} @ {where}] {elapsed:.1f} s, tokens: {tokens}")


if __name__ == "__main__":
    main()

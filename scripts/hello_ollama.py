"""Week 0: first call to a model through the OpenAI-compatible API.

Defaults to the local Ollama server. Run from the project root:
    uv run scripts/hello_ollama.py
    uv run scripts/hello_ollama.py --model qwen3:8b
    uv run scripts/hello_ollama.py --no-think            # skip the model's thinking
    uv run --env-file .env.nrp scripts/hello_ollama.py     # a remote service
"""

import argparse
import re
import time

from openai import APIError, omit

from triage_assistant.llm import explain_api_error, load_config, make_client


def strip_thinking(text: str) -> str:
    """Remove reasoning text that some models leak into the answer.

    Handles full <think>...</think> blocks and the case where only the closing
    </think> tag appears (thinking-only models such as qwen3:4b-thinking-2507).
    """
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL)
    if "</think>" in text:
        text = text.rsplit("</think>", 1)[1]
    return text.strip()


def main() -> None:
    config = load_config()
    parser = argparse.ArgumentParser(description="Say hello to a model.")
    parser.add_argument("--model", default=config.model, help="model name (default: LLM_MODEL or qwen3:4b)")
    parser.add_argument("--no-think", action="store_true", help="ask the model to skip thinking (reasoning_effort=none); thinking-only models ignore this")
    args = parser.parse_args()
    client = make_client(config)

    where = "local" if config.is_local else config.base_url
    start = time.perf_counter()
    try:
        response = client.chat.completions.create(
            model=args.model,
            messages=[
                {"role": "system", "content": "You are a concise security analyst."},
                {"role": "user", "content": "In one sentence, what is a CVSS score?"},
            ],
            reasoning_effort="none" if args.no_think else omit,
        )
    except APIError as err:
        raise SystemExit(explain_api_error(err, args.model, config.base_url)) from None
    elapsed = time.perf_counter() - start

    answer = strip_thinking(response.choices[0].message.content or "")
    print(answer)
    usage = response.usage
    tokens = f"{usage.prompt_tokens} in / {usage.completion_tokens} out" if usage else "n/a"
    mode = ", no-think" if args.no_think else ""
    print(f"\n[{args.model} @ {where}{mode}] {elapsed:.1f} s, tokens: {tokens}")


if __name__ == "__main__":
    main()

"""Week 0: check how reliably a model calls tools on *your* machine or service.

Sends a few triage-style prompts to a model served by Ollama, several times
each, and reports how often the model picked the right tool with the right
arguments, plus typical latency. Use it to choose between candidate models.

Run from the project root (make sure the model is pulled first):
    uv run scripts/tool_check.py --model qwen3:4b
    uv run scripts/tool_check.py --model qwen3.5:9b --trials 5
    uv run scripts/tool_check.py --model qwen3:4b --no-think   # skip thinking
    uv run --env-file .env.nrp scripts/tool_check.py    # a remote service
"""

import argparse
import json
import re
import statistics
import time
from collections.abc import Callable
from dataclasses import dataclass, field

from openai import APIError, OpenAI, omit
from openai.types.chat import (
    ChatCompletionMessage,
    ChatCompletionMessageFunctionToolCall,
    ChatCompletionMessageParam,
    ChatCompletionToolParam,
)

from triage_assistant.llm import explain_api_error, load_config, make_client

SYSTEM_PROMPT = (
    "You are a security alert triage assistant. Use the provided tools when "
    "they help answer the request. Do not call tools you do not need."
)

TOOLS: list[ChatCompletionToolParam] = [
    {
        "type": "function",
        "function": {
            "name": "lookup_cwe",
            "description": "Look up a CWE weakness entry by its ID, e.g. CWE-79.",
            "parameters": {
                "type": "object",
                "properties": {
                    "cwe_id": {"type": "string", "description": "CWE ID such as CWE-79"}
                },
                "required": ["cwe_id"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_alert",
            "description": "Fetch a security alert record by its alert ID, e.g. ALR-1042.",
            "parameters": {
                "type": "object",
                "properties": {
                    "alert_id": {"type": "string", "description": "Alert ID such as ALR-1042"}
                },
                "required": ["alert_id"],
            },
        },
    },
]

# A fake alert record returned to the model in the round-trip case.
FAKE_ALERT = {
    "id": "ALR-1042",
    "title": "Multiple failed SSH logins",
    "source_ip": "203.0.113.7",
    "failed_attempts": 57,
    "window_minutes": 5,
}

Call = tuple[str, dict[str, str]]  # (tool name, arguments)


def function_calls(message: ChatCompletionMessage) -> list[Call]:
    """Extract (name, args) pairs from a response, tolerating bad JSON."""
    calls: list[Call] = []
    for tool_call in message.tool_calls or []:
        if not isinstance(tool_call, ChatCompletionMessageFunctionToolCall):
            continue
        try:
            args = json.loads(tool_call.function.arguments or "{}")
        except json.JSONDecodeError:
            args = {"_invalid_json": tool_call.function.arguments}
        calls.append((tool_call.function.name, args))
    return calls


def strip_thinking(text: str) -> str:
    """Drop leaked reasoning so checks only see the final answer."""
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL)
    if "</think>" in text:
        text = text.rsplit("</think>", 1)[1]
    return text.strip()


def norm_cwe(value: str) -> str:
    value = value.strip().upper()
    return value if value.startswith("CWE-") else f"CWE-{value}"


def called(calls: list[Call], name: str, key: str, expected: str) -> bool:
    for call_name, args in calls:
        if call_name != name:
            continue
        got = str(args.get(key, ""))
        if key == "cwe_id":
            got, expected = norm_cwe(got), norm_cwe(expected)
        if got.strip().upper() == expected.upper():
            return True
    return False


@dataclass
class Case:
    name: str
    prompt: str
    check: Callable[[list[Call]], bool]
    required: bool = True  # optional cases are reported but not in the pass score
    passes: int = 0
    latencies: list[float] = field(default_factory=list[float])


CASES = [
    Case("single tool: CWE", "Look up CWE-79.",
         lambda c: len(c) == 1 and called(c, "lookup_cwe", "cwe_id", "CWE-79")),
    Case("single tool: alert", "Pull up the details for alert ALR-1042.",
         lambda c: len(c) == 1 and called(c, "get_alert", "alert_id", "ALR-1042")),
    Case("no tool needed", "Write a one-line welcome message for a new SOC analyst.",
         lambda c: len(c) == 0),
    Case("two tools in one turn",
         "Alert ALR-2001 mentions CWE-89. Fetch the alert and look up that weakness.",
         lambda c: called(c, "get_alert", "alert_id", "ALR-2001")
         and called(c, "lookup_cwe", "cwe_id", "CWE-89"),
         required=False),
]


_no_think = False  # set from --no-think in main()


def ask(client: OpenAI, model: str, messages: list[ChatCompletionMessageParam]) -> tuple[ChatCompletionMessage, float]:
    start = time.perf_counter()
    response = client.chat.completions.create(
        model=model, messages=messages, tools=TOOLS,
        reasoning_effort="none" if _no_think else omit,
    )
    return response.choices[0].message, time.perf_counter() - start


def round_trip(client: OpenAI, model: str) -> tuple[bool, float]:
    """Call a tool, return its result to the model, and check the final answer uses it."""
    messages: list[ChatCompletionMessageParam] = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": "Summarize alert ALR-1042 in one sentence."},
    ]
    first, t1 = ask(client, model, messages)
    tool_calls = [tc for tc in first.tool_calls or []
                  if isinstance(tc, ChatCompletionMessageFunctionToolCall)]
    if not tool_calls:
        return False, t1
    messages.append({
        "role": "assistant",
        "content": first.content or "",
        "tool_calls": [{"id": tc.id, "type": "function",
                        "function": {"name": tc.function.name, "arguments": tc.function.arguments}}
                       for tc in tool_calls],
    })
    for tc in tool_calls:
        messages.append({"role": "tool", "tool_call_id": tc.id, "content": json.dumps(FAKE_ALERT)})
    final, t2 = ask(client, model, messages)
    text = strip_thinking(final.content or "").lower()
    return ("ssh" in text or "203.0.113.7" in text), t1 + t2


def main() -> None:
    config = load_config()
    parser = argparse.ArgumentParser(description="Measure tool-calling reliability.")
    parser.add_argument("--model", default=config.model, help="model name (default: LLM_MODEL or qwen3:4b)")
    parser.add_argument("--trials", type=int, default=5, help="repetitions per case")
    parser.add_argument("--no-think", action="store_true", help="ask the model to skip thinking (reasoning_effort=none); thinking-only models ignore this")
    args = parser.parse_args()
    global _no_think
    _no_think = args.no_think
    client = make_client(config)

    where = "local Ollama" if config.is_local else config.base_url
    mode = "   thinking: off" if args.no_think else "   thinking: model default"
    print(f"Model: {args.model} @ {where}   trials per case: {args.trials}{mode}")
    print("Warming up (first call loads the model into memory)...")
    try:
        _, warmup = ask(client, args.model, [{"role": "user", "content": "Hi"}])
    except APIError as err:
        raise SystemExit(explain_api_error(err, args.model, config.base_url)) from None
    print(f"  load + first reply: {warmup:.1f} s\n")

    rt_passes = 0
    rt_latencies: list[float] = []
    for _ in range(args.trials):
        for case in CASES:
            msg, latency = ask(client, args.model, [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": case.prompt},
            ])
            case.latencies.append(latency)
            case.passes += case.check(function_calls(msg))
        ok, latency = round_trip(client, args.model)
        rt_passes += ok
        rt_latencies.append(latency)

    print(f"{'case':<26}{'pass':>8}{'median s':>10}")
    for case in CASES:
        tag = "" if case.required else "  (optional)"
        print(f"{case.name:<26}{case.passes:>4}/{args.trials:<3}"
              f"{statistics.median(case.latencies):>10.1f}{tag}")
    print(f"{'round trip (2 calls)':<26}{rt_passes:>4}/{args.trials:<3}"
          f"{statistics.median(rt_latencies):>10.1f}")

    required = [c for c in CASES if c.required]
    score = (sum(c.passes for c in required) + rt_passes) / ((len(required) + 1) * args.trials)
    print(f"\nRequired-case pass rate: {score:.0%}")


if __name__ == "__main__":
    main()

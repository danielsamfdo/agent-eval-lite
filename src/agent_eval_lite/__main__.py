"""Demo entry point: run the built-in eval with a naive mock agent.

The mock agent is deliberately naive — it grabs the first two numbers
in the prompt and applies the operation its keywords suggest. It aces
the clean suite and stumbles on the messy one, which is exactly the
point: same tasks, same answers, different score.

Bring your own agent: pass any `agent_fn(task) -> AgentResult` to
`run_eval`. See examples/quickstart.py.
"""

from __future__ import annotations

import argparse
import re

from .evals.math_tasks import CLEAN_TASKS, MESSY_TASKS
from .report import render_comparison
from .runner import run_eval
from .types import AgentResult, Task


def mock_agent(task: Task) -> AgentResult:
    """Naive demo agent: first two numbers + keyword-guessed operation."""
    numbers = [int(n) for n in re.findall(r"\d+", task.prompt)]
    prompt = task.prompt.lower()
    if len(numbers) < 2:
        return AgentResult(answer="?", steps=1,
                           input_tokens=len(task.prompt) // 4, output_tokens=4)
    a, b = numbers[0], numbers[1]
    # Deliberately naive keyword rules — the kind of shortcut a real
    # agent takes. "total" reads as "add", which is right on clean
    # prompts and wrong on messy ones with distractor numbers.
    if "left" in prompt or "gave" in prompt or "remaining" in prompt:
        answer = a - b
    elif "total" in prompt:
        answer = a + b
    elif "per" in prompt or "each" in prompt or "a day" in prompt or "an hour" in prompt:
        answer = a * b
    else:
        answer = a * b
    return AgentResult(
        answer=str(answer),
        steps=3,
        input_tokens=len(task.prompt) // 4,
        output_tokens=8,
    )


def main() -> None:
    parser = argparse.ArgumentParser(prog="agent-eval-lite")
    parser.add_argument("--model", default="gpt-4o-mini",
                        help="model name for cost estimation (default: gpt-4o-mini)")
    parser.add_argument("--output", default=None,
                        help="also write the Markdown report to this path")
    args = parser.parse_args()

    benchmark = run_eval("Benchmark (clean)", CLEAN_TASKS, mock_agent, model=args.model)
    deployment = run_eval("Deployment-like (messy)", MESSY_TASKS, mock_agent,
                          model=args.model)
    report = render_comparison(benchmark, deployment)
    print(report)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(report)
        print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()

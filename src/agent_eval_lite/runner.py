"""Run an agent over a task suite and measure what benchmarks don't."""

from __future__ import annotations

import time
from collections.abc import Callable

from .metrics import classify_failure, estimate_cost_usd, normalize_answer
from .types import AgentResult, EvalReport, Task, TaskResult


def run_eval(
    name: str,
    tasks: list[Task],
    agent_fn: Callable[[Task], AgentResult],
    model: str = "local",
    timeout_s: float = 30.0,
    max_steps: int = 10,
) -> EvalReport:
    """Run `agent_fn` on every task and return measured results.

    `agent_fn` takes a Task and returns an AgentResult. Exceptions are
    caught and recorded as crashes, never raised — one bad task must not
    kill the whole eval.
    """
    report = EvalReport(name=name)
    for task in tasks:
        start = time.perf_counter()
        error: str | None = None
        timed_out = False
        result = AgentResult(answer="")
        try:
            result = agent_fn(task)
        except Exception as exc:  # noqa: BLE001 - record, don't crash the run
            error = f"{type(exc).__name__}: {exc}"
        latency = time.perf_counter() - start
        if latency > timeout_s:
            timed_out = True

        passed = (
            error is None
            and not timed_out
            and normalize_answer(result.answer) == normalize_answer(task.expected)
        )
        failure = classify_failure(
            error=error or result.error,
            timed_out=timed_out,
            steps=result.steps,
            max_steps=max_steps,
            passed=passed,
        )
        report.results.append(
            TaskResult(
                task=task,
                passed=passed,
                answer=result.answer,
                latency_s=round(latency, 3),
                input_tokens=result.input_tokens,
                output_tokens=result.output_tokens,
                cost_usd=round(
                    estimate_cost_usd(model, result.input_tokens, result.output_tokens),
                    6,
                ),
                steps=result.steps,
                failure=failure,
            )
        )
    return report

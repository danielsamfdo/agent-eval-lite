"""Cost estimation and failure classification."""

from __future__ import annotations

# USD per 1M tokens (input, output). Update as prices move.
PRICES_PER_1M: dict[str, tuple[float, float]] = {
    "gpt-4o": (2.50, 10.00),
    "gpt-4o-mini": (0.15, 0.60),
    "claude-sonnet": (3.00, 15.00),
    "claude-haiku": (0.80, 4.00),
    "local": (0.0, 0.0),
}


def estimate_cost_usd(model: str, input_tokens: int, output_tokens: int) -> float:
    """Rough USD cost for one agent call. Unknown models cost $0 (flagged)."""
    in_price, out_price = PRICES_PER_1M.get(model, (0.0, 0.0))
    return (input_tokens / 1_000_000) * in_price + (output_tokens / 1_000_000) * out_price


def classify_failure(
    *,
    error: str | None,
    timed_out: bool,
    steps: int,
    max_steps: int,
    passed: bool,
) -> str | None:
    """One-line taxonomy for why a task failed. None means it passed."""
    if passed:
        return None
    if timed_out:
        return "timeout"
    if steps >= max_steps:
        return "loop"
    if error:
        lowered = error.lower()
        if "tool" in lowered or "function" in lowered or "schema" in lowered:
            return "tool_error"
        return "crash"
    return "wrong_answer"


def normalize_answer(answer: str) -> str:
    """Loose comparison: strip whitespace, commas, casing, trailing .0."""
    text = answer.strip().lower().replace(",", "")
    if text.endswith(".0"):
        text = text[:-2]
    return text

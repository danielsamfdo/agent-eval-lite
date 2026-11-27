"""Render eval reports as Markdown — the benchmark-vs-deployment gap first."""

from __future__ import annotations

from .types import EvalReport


def _pct(rate: float) -> str:
    return f"{rate * 100:.0f}%"


def render_comparison(benchmark: EvalReport, deployment: EvalReport) -> str:
    """Side-by-side Markdown report for the two suites."""
    gap_pp = (deployment.pass_rate - benchmark.pass_rate) * 100
    lines = [
        "# AgentEval-Lite report",
        "",
        "Your agent's benchmark score is not its production score. "
        "Same tasks, same answers — one suite is clean, the other is "
        "written the way users actually write.",
        "",
        "| Suite | Pass rate | Avg latency | Cost / task |",
        "| ----- | --------: | ----------: | ----------: |",
        f"| Benchmark (clean) | {_pct(benchmark.pass_rate)} ({benchmark.passed}/{benchmark.total}) | "
        f"{benchmark.avg_latency_s:.2f}s | ${benchmark.cost_per_task_usd:.4f} |",
        f"| Deployment-like (messy) | {_pct(deployment.pass_rate)} ({deployment.passed}/{deployment.total}) | "
        f"{deployment.avg_latency_s:.2f}s | ${deployment.cost_per_task_usd:.4f} |",
        f"| **Gap** | **{gap_pp:+.0f}pp** | | |",
        "",
        "## Failure breakdown (deployment-like suite)",
        "",
    ]
    breakdown = deployment.failure_breakdown
    if not breakdown:
        lines.append("No failures. Suspicious — check that the messy suite is messy.")
    else:
        for kind, count in sorted(breakdown.items(), key=lambda kv: -kv[1]):
            lines.append(f"- **{kind}**: {count}")
    lines += [
        "",
        "## Per-task results (deployment-like suite)",
        "",
        "| Task | Passed | Answer | Expected | Failure | Latency |",
        "| ---- | :----: | ------ | -------- | ------- | ------: |",
    ]
    for r in deployment.results:
        lines.append(
            f"| {r.task.id} | {'✅' if r.passed else '❌'} | {r.answer or '—'} | "
            f"{r.task.expected} | {r.failure or '—'} | {r.latency_s:.2f}s |"
        )
    lines.append("")
    return "\n".join(lines)

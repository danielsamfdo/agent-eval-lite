"""Plug in your own agent — 15 lines, no API key needed for the shape.

Replace `my_agent` with a real call: your agent framework, an LLM
client, a local Ollama model, anything that takes a prompt and returns
an answer. The runner handles timing, cost math, and failure labels.
"""

from __future__ import annotations

from agent_eval_lite import AgentResult, Task, run_eval
from agent_eval_lite.evals.math_tasks import CLEAN_TASKS, MESSY_TASKS
from agent_eval_lite.report import render_comparison


def my_agent(task: Task) -> AgentResult:
    # TODO: call your agent here. This stub echoes the expected answer
    # for clean tasks and guesses for messy ones — swap in real logic.
    answer = task.expected if task.id.startswith("clean") else "?"
    return AgentResult(
        answer=answer,
        steps=2,
        input_tokens=len(task.prompt) // 4,  # rough estimate: 1 token ~ 4 chars
        output_tokens=6,
    )


if __name__ == "__main__":
    benchmark = run_eval("Benchmark (clean)", CLEAN_TASKS, my_agent,
                         model="gpt-4o-mini")
    deployment = run_eval("Deployment-like (messy)", MESSY_TASKS, my_agent,
                          model="gpt-4o-mini")
    print(render_comparison(benchmark, deployment))

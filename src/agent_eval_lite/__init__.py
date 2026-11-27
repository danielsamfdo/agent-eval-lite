"""agent-eval-lite: measure what benchmarks don't.

Benchmarks score your agent on clean prompts. Production hands it
typos, missing context, and distractor numbers. This package runs the
same tasks both ways and shows the gap — plus latency, cost, and a
one-line failure taxonomy per task.
"""

from __future__ import annotations

from .runner import run_eval
from .types import AgentResult, EvalReport, Task

__all__ = ["AgentResult", "EvalReport", "Task", "run_eval"]
__version__ = "0.1.0"

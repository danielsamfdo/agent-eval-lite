"""Core types for agent-eval-lite."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Task:
    """One eval task: a prompt plus the expected answer."""

    id: str
    prompt: str
    expected: str
    category: str = "general"


@dataclass
class AgentResult:
    """What an agent returns for one task.

    `agent_fn` should return this. Token counts may be estimates;
    the runner only uses them for cost math.
    """

    answer: str
    steps: int = 1
    input_tokens: int = 0
    output_tokens: int = 0
    error: str | None = None


@dataclass
class TaskResult:
    """One task's outcome, with measurements attached."""

    task: Task
    passed: bool
    answer: str
    latency_s: float
    input_tokens: int
    output_tokens: int
    cost_usd: float
    steps: int
    failure: str | None = None


@dataclass
class EvalReport:
    """Aggregated results for one suite of tasks."""

    name: str
    results: list[TaskResult] = field(default_factory=list)

    @property
    def total(self) -> int:
        return len(self.results)

    @property
    def passed(self) -> int:
        return sum(1 for r in self.results if r.passed)

    @property
    def pass_rate(self) -> float:
        return self.passed / self.total if self.total else 0.0

    @property
    def avg_latency_s(self) -> float:
        if not self.results:
            return 0.0
        return sum(r.latency_s for r in self.results) / len(self.results)

    @property
    def total_cost_usd(self) -> float:
        return sum(r.cost_usd for r in self.results)

    @property
    def cost_per_task_usd(self) -> float:
        return self.total_cost_usd / self.total if self.total else 0.0

    @property
    def failure_breakdown(self) -> dict[str, int]:
        counts: dict[str, int] = {}
        for r in self.results:
            if r.failure:
                counts[r.failure] = counts.get(r.failure, 0) + 1
        return counts

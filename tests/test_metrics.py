"""Tests for the cost math, failure taxonomy, and aggregation."""

from agent_eval_lite import AgentResult, Task, run_eval
from agent_eval_lite.metrics import classify_failure, estimate_cost_usd
from agent_eval_lite.report import render_comparison


def test_estimate_cost_known_model():
    # gpt-4o-mini: $0.15 / $0.60 per 1M tokens
    cost = estimate_cost_usd("gpt-4o-mini", 1_000_000, 1_000_000)
    assert cost == 0.15 + 0.60


def test_estimate_cost_unknown_model_is_zero():
    assert estimate_cost_usd("mystery-model", 10_000, 10_000) == 0.0


def test_classify_failure_wrong_answer():
    assert classify_failure(error=None, timed_out=False, steps=2,
                            max_steps=10, passed=False) == "wrong_answer"


def test_classify_failure_passed_is_none():
    assert classify_failure(error=None, timed_out=False, steps=2,
                            max_steps=10, passed=True) is None


def test_classify_failure_tool_error():
    assert classify_failure(error="Tool call failed: bad schema", timed_out=False,
                            steps=2, max_steps=10, passed=False) == "tool_error"


def test_classify_failure_loop():
    assert classify_failure(error=None, timed_out=False, steps=10,
                            max_steps=10, passed=False) == "loop"


def test_run_eval_pass_rate_and_gap():
    tasks = [Task(id="t1", prompt="2+2?", expected="4"),
             Task(id="t2", prompt="3+3?", expected="6")]

    def always_right(task: Task) -> AgentResult:
        return AgentResult(answer=task.expected, steps=1,
                           input_tokens=10, output_tokens=5)

    def always_wrong(task: Task) -> AgentResult:
        return AgentResult(answer="nope", steps=1,
                           input_tokens=10, output_tokens=5)

    good = run_eval("good", tasks, always_right)
    bad = run_eval("bad", tasks, always_wrong)
    assert good.pass_rate == 1.0
    assert bad.pass_rate == 0.0
    assert good.failure_breakdown == {}
    assert bad.failure_breakdown == {"wrong_answer": 2}

    report = render_comparison(good, bad)
    assert "Gap" in report
    assert "-100pp" in report

# AgentEval-Lite

**Your agent scores 90% on benchmarks and 50% in prod. This tells you why.**

Benchmarks score agents on clean prompts. Production hands them typos,
missing context, and distractor numbers. AgentEval-Lite runs the *same*
tasks both ways — clean suite vs. deployment-like suite — and shows the
gap, plus latency, cost per task, and a one-line failure taxonomy.

```text
| Suite                   | Pass rate | Avg latency | Cost / task |
| ----------------------- | --------: | ----------: | ----------: |
| Benchmark (clean)       | 100% (5/5) | 0.00s      | $0.0000     |
| Deployment-like (messy) |  60% (3/5) | 0.00s      | $0.0000     |
| Gap                     |   -40pp   |             |             |
```

## Quickstart

```bash
pip install -e .
python -m agent_eval_lite                 # runs the built-in demo eval
python -m agent_eval_lite --output REPORT.md
pytest                                    # tests
```

No API key needed for the demo — it ships with a naive mock agent that
aces the clean suite and stumbles on the messy one. That is the point.

## Bring your own agent

```python
from agent_eval_lite import AgentResult, Task, run_eval
from agent_eval_lite.evals.math_tasks import CLEAN_TASKS, MESSY_TASKS
from agent_eval_lite.report import render_comparison

def my_agent(task: Task) -> AgentResult:
    answer = call_your_agent(task.prompt)   # your framework, LLM, local model
    return AgentResult(answer=answer, steps=3,
                       input_tokens=120, output_tokens=40)

benchmark = run_eval("Benchmark (clean)", CLEAN_TASKS, my_agent, model="gpt-4o-mini")
deployment = run_eval("Deployment-like (messy)", MESSY_TASKS, my_agent, model="gpt-4o-mini")
print(render_comparison(benchmark, deployment))
```

See `examples/quickstart.py` for the full runnable version.

## What it measures

- **Pass rate, twice** — clean suite vs. deployment-like suite, same answers.
- **The gap** — benchmark minus deployment, in percentage points. The headline number.
- **Latency** — per task, averaged per suite.
- **Cost** — estimated USD per task from token counts and a small model price table (`metrics.PRICES_PER_1M`). Unknown models cost $0 and are flagged by being free, not by being cheap.
- **Failure taxonomy** — every miss gets one label: `wrong_answer`, `tool_error`, `timeout`, `loop`, `crash`.

## How it works

1. You give it tasks (`Task(id, prompt, expected)`) and an `agent_fn`.
2. The runner times each call, catches exceptions (one bad task never kills the run), and scores answers with loose matching.
3. The report renders the comparison as Markdown — paste it straight into a PR or a post.

Write your own messy suite by rephrasing your real user prompts: typos, filler words, extra numbers that don't matter, missing units. If the messy suite scores the same as the clean one, it isn't messy enough.

## Roadmap

- [ ] More built-in suites (multi-step tool use, retrieval QA)
- [ ] Cost/latency regression tracking across runs (`--history`)
- [ ] LLM-as-judge scoring for open-ended answers
- [ ] HTML report with charts

## Contributing

Small, focused PRs welcome — especially new eval suites (clean + messy pairs) and failure-taxonomy cases from real production incidents.

## License

MIT — see [LICENSE](LICENSE).

# Campaign decision architecture

The CLI reads each request, builds a plan using only evidence available at its cutoff, and writes one trace per plan. The evaluator runs separately against the generated CSV, the trace, and the underlying archive.

```mermaid
flowchart TD
    R["Request and campaign brief"] --> I["Interpret request constraints"]
    R --> S["Select cutoff-visible reports"]
    S --> M["Compute primary and secondary metrics"]
    I --> B["Apply booking terms"]
    M --> B
    B --> P["Assemble recommendation"]
    S --> C["Reconstruct comparisons"]
    S --> V["Inspect requested creative evidence"]
    C --> P
    V --> P
    P --> O["Prediction CSV and traces"]
    O --> E["Independent evidence and relevance audit"]
    S --> E
```

| Component | Responsibility |
| --- | --- |
| [archive.py](archive.py) | Reads the supplied CSV and SQLite files. Selects delivery, report, placement, cap and test evidence using each case’s decision date. |
| [intelligence.py](intelligence.py) and [case_spec.py](case_spec.py) | Send interpretation and creative inspection requests when a model is configured. Cache completed responses by model, endpoint, prompt and input. The optional structured-ask path checks quoted spans against the request. |
| [decision.py](decision.py) | Computes qualifying metrics, handles unsettled reports, and applies eligibility, placement caps and the applicable guardrail. It evaluates indivisible booking combinations where signed terms require them. |
| [agent.py](agent.py) | Assembles allocations, cites reports, reconstructs completed comparisons, and proposes tests where the request calls for them. The recorded arms support observed differences. Causal attribution requires an isolated change. |
| [questions.py](questions.py) and [explain.py](explain.py) | Produce supported calculations, identify reasons to exclude placements, quantify distance from some client limits, and describe changes grounded in existing copy. |
| [evaluation/main.py](evaluation/main.py) and [independent.py](evaluation/independent.py) | Match plans to traces, check eligibility and spending, and independently recompute supported metrics from read-only SQLite. The relevance check audits proposal alignment and creative source citations. |

## Outputs and verification

- The agent writes the requested CSV plus JSONL traces and usage metadata. Run the evaluator using that same report directory.
- Pending values stay unknown until the report settles. Confirmed zero is kept as a measured value.
- Without Gemini configuration the runner uses its evidence-only path. For a reproducible model-backed replay, keep the model settings, prompt configuration, and response checkpoints from the selected run.
- Match the final CSV, scored traces, evaluation report, and usage report before packaging. Worked answers test cited behavior on 37 examples. The full scored audit checks 500 generated plans against the archive.

[Setup and reproduction](README.md)

The delivered-cut path follows recorded comparison arm IDs to the corresponding deliveries and checks the playback window before requesting visual observations. The comparison cites what each arm showed and records missing observations. The evaluator checks each claim against the catalog and reported windows. Comparing a physical media file alone can miss differences between the portions that actually ran.

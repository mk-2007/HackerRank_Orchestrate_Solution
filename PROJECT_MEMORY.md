# Project memory

Update this file at each milestone with verification evidence, blockers, and the next runnable check. Keep the development transcript separately in the append-only log.

```mermaid
flowchart TD
    B["Architecture verified"] --> S["37 worked allocations matched"]
    S --> A["500-case evidence-only audit passed"]
    A --> M["Live text and vision smoke test pending"]
    M --> L["Model-backed sample audit pending"]
    L --> F["Model-backed scored run pending"]
    F --> P["Final packaging and submission pending"]
    T["Transcript recording active"] --> P
    G["Personal solution remote configured"] --> F
```

| Item | State and evidence |
| --- | --- |
| Source checkout | Official kickoff snapshot with attribution and a fresh personal Git history. Working branch main tracks solution/main. The original starter remote is origin. |
| Agent | Local CSV and SQLite evidence tools, cutoff filtering, confirmed metrics, shared and variant caps, fixed quote combinations, visual asset reads, and an optional OpenAI-compatible model client. |
| Sample gate | All 37 worked allocations and unallocated amounts matched. Checked pending versus confirmed zero, eligibility thresholds, and aggregate versus local constraints for fixed booking combinations. |
| Baseline scored gate | 500 unique output rows and 500 automated PASS verdicts. The local run inspected 65 distinct media assets and decoded video frames for 149 cases. Qualitative creative accuracy is outside this automated pass count. |
| Model gate | Mocked transport, image payload, token counting, and caching passed. Live Gemini endpoint has not been verified. Next run code/smoke_model.py, then reproduce and audit the model-backed worked sample. |
| Packaging | Baseline is a reproducible checkpoint. Final submission depends on a live model run, verification, and export of the finished development session. |
| Transcript | Append-only log active. Coding-session export and scored decision traces are separate deliverables. |
| Timing | Verify the live submission cutoff before relying on a wall-clock deadline. Reserve interview time after submission. |

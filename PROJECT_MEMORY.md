# Project memory

Update this file at each milestone with its verification evidence, current blockers, and the next runnable check. Keep the development transcript separately in the append-only log.

```mermaid
flowchart TD
    B["Repository review (verified)"] --> D["Architecture (documented)"]
    D --> S["Starbucks raw-data baseline (next)"]
    D --> L["Model and media access (pending)"]
    S --> A["Metric and allocation gates (pending)"]
    L --> C["Creative and comparison gates (pending)"]
    A --> F["500-case run and evaluation (pending)"]
    C --> F
    F --> P["Reproduction and packaging (pending)"]
    T["Transcript active"] --> P
    G["Personal remote and push blocked"] --> P
```

| Item | State and evidence |
| --- | --- |
| Source checkout | Official challenge checkout, branch main, baseline 44cc3a7. Eight SQLite databases, 500 scored requests, 37 disjoint worked cases. |
| Architecture | See code/ARCHITECTURE.md. LLM and VLM handle interpretation and creative observations. Code performs metric calculations, constraints, and validation. |
| Current checkpoint | Architecture and gates defined. No agent or evaluator implementation yet. |
| Next check | Reconstruct the Starbucks sample from raw tables and verify the $55 Boston and $110 Seattle allocations with $15 unallocated. Add failure checks for a pending secondary result and a cap collision. |
| Model access | Provider, credentials, and text/media runtime access unverified. |
| Git publishing | Personal remote is on the separate parent repository. Use the official checkout history for solution commits and explicitly target the personal remote, after confirming write access and retrieving its current refs. GitHub DNS failed on the latest read-only probe. Never force-push. |
| Transcript | Append-only log verified. Export the finished session for packaging. |
| Timing | Use the participant's stated time window for planning. Verify the live submission cutoff before relying on a wall-clock deadline. Reserve interview time after submission. |

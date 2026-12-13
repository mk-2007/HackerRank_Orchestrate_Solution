# Campaign decision agent architecture

## Decision flow

```mermaid
flowchart TD
    R["Request CSV and campaign brief"] --> I["Structured LLM interpretation"]
    R --> E["Read-only evidence tools"]
    E --> M["Cutoff and metric engine"]
    E --> V["Local creative inspection"]
    I --> M
    I --> V
    M --> A["Constrained allocation"]
    M --> C["Comparison reconstruction"]
    A --> P["Evidence-grounded plan"]
    C --> P
    V --> P
    P --> G["Contract and evidence validation"]
    G --> O["CSV and scored traces"]
    O --> J["Independent evaluator"]
```

| Component | Responsibility |
| --- | --- |
| Request interpretation | Use an LLM to extract typed constraints from the request and brief. Capture the qualifying event, exclusions, signed terms, permitted booking options, test requirements, and ambiguous instructions with source excerpts. Validate structured output before the solver uses it. |
| Evidence tools | Read CSV and SQLite locally. Join scopes, deliveries, variants, reports, caps, and comparison arms. Give each retrieved record a source ID. Expose pending metadata without exposing later realized counts. |
| Metric engine | Select the applicable snapshot by cutoff and settlement. Compute rates from raw counts and cost from matched spend and outcomes. Preserve per-delivery provenance and full precision for threshold checks. |
| Creative inspection | Read catalog copy and local media. Split carousel paths, inspect relevant images and timestamped video frames, and use a VLM where visual details affect the decision. Record the asset path, frame or segment, observation, and confidence. Segment engagement supports a test idea. Allocation depends on qualifying outcomes and applicable limits. |
| Allocation | Enumerate feasible options for indivisible signed blocks. For divisible budgets, rank feasible placements by the requested objective and respect shared scope caps and placement caps. Apply request-specific economic terms and rounding. Account for every cent including the unallocated remainder. |
| Comparisons and rationale | Reconstruct completed arms from recorded assignments. Pool only comparable deliveries with compatible definitions and windows. Explain observed differences and limit causal claims to isolated changes. Propose tests with controlled variables, a switch rule, and cost and timing checks when requested. Use the model to synthesize cited findings from validated facts. |
| Validator and writer | Validate schema, source IDs, cutoff, status, allocations and budget. Retry malformed model output with validation feedback. Surface unresolved cases for review. Emit the submitted CSV directly from the runner. |
| Independent evaluator | Recompute key checks from raw inputs and traces. Evaluate creative and comparison support with a separate rubric. Record each verdict and concrete findings, with model call, token, and cost totals from the scored run. |

## Model and runtime decisions

- Use language and vision models for decisions that depend on prose, images, or video. Keep report selection, arithmetic, constraint enforcement, and CSV validation in code.
- Compare model configurations on worked examples with the same rubric, recording factual accuracy, coverage, latency and cost. Choose a provider after confirming access and running text and local-media smoke tests.
- Cache by model, prompt version, and input content. Include the cutoff and relevant evidence in the cache key. Bound concurrency and retries. Route unresolved or conflicting evidence to review. Track fallback use in traces and report it in evaluation.
- Keep scored cases free from case-ID answer maps, filename-derived recommendations, and copied sample outputs. Use worked examples to develop checks and reserve a subset for a final development comparison.
- Trace retrieved source IDs, report decisions, tool results, constraint checks, model usage, and the resulting plan. Keep the scored traces separate from the coding-session export.

## Milestone gates

| Gate | Evidence required before proceeding |
| --- | --- |
| Retrieval | Starbucks case reconstructs Boston and Seattle evidence from raw tables. No future counts enter decision features. Carousel paths resolve individually. |
| Metrics and allocation | Reproduce the worked allocation and run targeted checks for pending versus zero, duplicate snapshots, missing denominators, boundary equality, shared caps, capacity, whole blocks, and rounding. |
| Language and media | Check extracted terms against source text. Inspect representative stills, carousels, and video segments. Confirm that changing a relevant constraint or asset changes the corresponding decision or recommendation. |
| Comparisons | Exercise incomplete arms, multi-delivery arms, incompatible windows, peer evidence, and proposed tests that miss budget or deadline. |
| Full run | Parse exactly 500 unique rows with the required header and JSON fields. Run the evaluator over all traces and review remaining warnings by objective and evidence type. |
| Packaging | Reproduce from an extracted code archive and verify the CSV, evaluation reports, both classes of traces, and transcript archive contents. |

## Model layer (`enhance.py`)

verified plan and trace -> tool investigation (hard cases) -> batched writer -> fact checks -> one repair ->
coverage review -> CSV and traces. A provider quota or transport failure stops before anything is published.
Each trace records the investigation steps, writer status, rejected-text reasons and original rationale.


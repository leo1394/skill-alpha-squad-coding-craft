# Choosing and changing execution modes

Use the user's explicit strategy or infer their preference from the request.
Default to Quality First. No separate strategy selection is required. All
strategies preserve correctness, required checks, approvals and user limits.

| Preference | How to decide close calls |
| --- | --- |
| Quality First | Favor independent challenges to risky assumptions and parallel work that improves delivery without weakening the design. |
| Balanced | Add roles when confidence or time saved clearly offsets coordination. |
| Speed First | Overlap ready work on the critical path. Keep mandatory checks. |
| Economy | Reuse evidence and keep one owner unless specialist work avoids significant risk or likely rework. |

## Decide per phase

Identify the bottleneck and compare a proposed assignment with doing it in
the current context. What distinct evidence or deliverable will it provide?
What can proceed while it runs? Include context transfer, waiting, conflict
resolution and the checks needed after integration. Decline duplicate work.

- A localized edit with an existing check stays Solo.
- A coupled order state machine stays with one writer. Choose Solo +
  Verification for an independent replay of the state transitions.
- For an upload pipeline, keep lifecycle and retries with the orchestrator.
  Delegate a compression adapter with a stable input and output in Directed.
- With a proven storage interface, isolated adapters and conformance cases,
  go directly to Parallel. Keep shared registration with one integrator.
- With uncertain architecture, parallelize distinct investigations such as
  tracing persisted state and finding counterexamples in historical tests.
  Consolidate findings before implementing the shared state model.

A phase can combine one writer with several read-only investigations. Treat
this as parallel investigation only. A second writer requires a separate
check of interfaces, write ownership and independent acceptance.

## Change direction

If a second adapter starts changing the shared interface, hold dependent
writes, collect the conflicting examples and return the decision to the
orchestrator. Continue unaffected checks. Resume only work that still fits the
revised plan, in Directed or Solo if the work now shares one owner.

Use available host controls to pause or redirect. If a running writer cannot
be interrupted, stop dispatching conflicting work and wait for its handoff
before transferring ownership. Inspect partial edits and retain useful work.
Revalidate a late result against the current code. Never assume cancellation.

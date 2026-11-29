# Single-repository correction loop

Read this only for material delegated work where an independent observation
could change the fix. Simple tasks stay with the orchestrator. Keep the record
in the task handoff or existing notes; this reference does not require a new
tracking system.

## Minimal record

For each key acceptance item, note: expected behavior and its source, observed
behavior, tested commit or identifiable worktree state, and unchecked conditions.
Before a consequential dispatch, note the likely cause and the evidence
that would support it. After a mismatch, note the smallest corrective action,
owner, and the observation needed to close it. A later test of an earlier
revision remains useful history but cannot establish the final revision's
behavior.

## Single-repository walkthrough

User report: after filtering orders to `pending`, refreshing the page displays
a completed order. The expected behavior comes from that report: the filter
persists and every visible order remains pending after refresh.

1. At revision `r0`, the orchestrator records the report as a reproducer and
   predicts that query parsing is the cause. An `explorer` traces both URL
   parsing and list restoration without changing code. The orchestrator gives
   a `worker` a bounded fix and the original reproducer.
2. At revision `r1`, the worker changes query parsing. A `tester`, whose
   expected result was prepared from the user's original trigger rather than
   the patch, repeats filter → refresh on `r1`. A completed order still appears
   because cached list restoration bypasses the filter. The observation
   disproves the one-path diagnosis; it is not a pass because parsing alone is
   fixed.
3. The orchestrator reopens only the filter package to cover cache restoration
   and predicts that both entry paths must apply the same status predicate. The
   worker corrects that path at `r2`. The tester repeats the original trigger
   and a no-filter control on the final integrated `r2`. If both pass, record
   the evidence and any untested conditions rather than claiming universal
   coverage.
4. The orchestrator records that the first repair was incomplete because the
   package boundary excluded a path in the trigger. For later refresh-related
   bugs, inspect both URL parsing and state restoration before assigning the
   fix. A fresh load without restored state is a counterexample to applying
   this lesson mechanically.

The walkthrough checks four decisions: the tester's expectation stays
independent of the patch; the failed `r1` observation triggers local correction;
the final claim uses `r2` evidence; and the lesson changes future scoping
without ranking the worker from one attempt. No extra role is mandatory when
the task does not need it.

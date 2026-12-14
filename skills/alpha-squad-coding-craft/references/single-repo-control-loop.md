# Single-repository correction loop

Use for a material fix when evidence could change the approach. Simple tasks
stay with the orchestrator. Keep the record in the handoff or existing notes.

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
3. The orchestrator checks ownership before another patch. With one source
   of truth and a missed call, the worker can reuse the existing predicate.
   With two conflicting owners, pause dependent writes and choose one owner
   before changing the restoration path at `r2`. The tester repeats the trigger
   and a no-filter control on the final integrated `r2`. If both pass, record
   the evidence and any untested conditions rather than claiming universal
   coverage.
4. The orchestrator records that the first repair was incomplete because the
   package boundary excluded a path in the trigger. For later refresh-related
   bugs, inspect both URL parsing and state restoration before assigning the
   fix. A fresh load without restored state is a counterexample to applying
   this lesson mechanically.

## When a local repair cannot work

Suppose the cache stores only a paginated, unfiltered subset. The expected
pending order may never reach the local predicate. This disproves the premise
that filtering a restored page can produce the correct result. Stop patching
the predicate. Compare the existing filtered query with a complete local data
source, then prove the smallest viable path using a pending order outside the
cached page. Keep one owner until that check passes. Verify refresh, pagination
and the unfiltered control together on the final state. If no available source
can satisfy the requirement, report the constraint before expanding scope.

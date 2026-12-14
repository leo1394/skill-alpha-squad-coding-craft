# Spending effort where it helps

Before costly fan-out or retries, compare the incremental quality or elapsed
time benefit with the extra context, coordination and integration work.
A larger token count can be justified by a concrete benefit. Do not optimize
for a fixed token reduction or a target agent count.

- Check user limits and task-scoped usage when available. Reserve capacity
  for integration and verification. If metering is incomplete, track attempts,
  repeated reads and waiting as signals. Never invent a remaining balance.
- Give each agent only the relevant evidence and open question. Reuse current
  findings. Repeat checks when code, assumptions or coverage changed or when
  an independent check tests a material risk.
- After a failed targeted repair, revisit the diagnosis. Two failures of the
  same hypothesis end automatic retries on that hypothesis. A decisive
  counterexample ends it immediately. Resume with changed direction and new
  evidence. A different model alone does not resolve a design error.
- Honor stricter host or user limits. When optional Laya structured execution
  applies, retain its stage ledger and [attempt limits](laya-execution.md).
  Changing modes or owners never resets the stage or budget.
- If a binding limit prevents completing required checks, stop affected work
  and report the remaining gap. Ask for direction only if a user decision is
  needed. Do not silently waive verification.

At a meaningful handoff compare the forecast with observed results, separating
execution, dependency waits, decision waits and integration rework where known.
Keep a conditional lesson for similar work and a counterexample. Avoid ranking
agents from one outcome or claiming unmeasured savings. Keep notes in task
context unless persistence is authorized. Laya feedback still requires its own
consent and a supported schema.

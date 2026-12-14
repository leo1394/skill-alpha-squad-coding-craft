# Engineering decisions before implementation

Use for material engineering choices, including fixes and refactors without
an MVP package. Reuse existing decisions and document only what affects work.
Keep this in the plan or handoff unless the task calls for a design document.

## Brief

1. Trace one real input through the current data flow, including failure or
   restoration. Name the invariant the user depends on and its acceptance test.
2. Identify who owns each state transition, where the authoritative data lives,
   what depends on it and which interfaces must remain compatible.
3. Compare the proposed change with the simplest viable alternative. Name the
   most fragile assumption and an observable counterexample that rules it out.
4. For an uncertain path, have the orchestrator prove a small end-to-end slice
   before splitting dependent writes. Reuse existing executable evidence when
   it covers the risk. Keep unproven shared decisions with one owner.

## Challenge the design

For consequential or hard-to-reverse decisions, request an architecture review
when a second perspective can change the decision. Give the reviewer the user
outcome, constraints, proposal and relevant code. Ask for a counterexample,
a simpler alternative and the cheapest test that distinguishes them. Resolve
material objections before dependent implementation.

If the installed reviewer only accepts completed changes, the orchestrator
challenges the proposal and can ask an explorer to trace a disputed assumption
against real paths and fixtures. Report that evidence accurately. If independent
review is required, honor the skill's independent review requirement.

After implementation, review the actual diff and integrated behavior for
regressions, compatibility and untested failure paths. Reopen design when
multiple local fixes conflict with the same invariant.

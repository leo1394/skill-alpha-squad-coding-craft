# MVP Design Mode

Use this reference only for a complex product or feature-scope task that meets
at least two Task sizing criteria in `SKILL.md`. Do not require an MVP package
for a complex bug fix, migration, refactor, or narrowly specified implementation.
The user's explicit scope and constraints take precedence.

## Clarify the first valuable outcome

State the core problem in one sentence. Identify the primary user, one most
important outcome, one or two success metrics, and what is outside the first
version. Resolve critical ambiguity with one or two focused questions; make
ordinary implementation assumptions explicit and continue when safe.
The orchestrator may perform limited read-only discovery to ground this work
before assigning any specialist agent.

## Prioritize

List the candidate features or work items. Mark each Must, Should, Could, or
Won't for the first version and rate impact and effort roughly as high, medium,
or low. Select the smallest set of Must items that completes a usable journey
from entry to outcome. Cut optional work from the first implementation and
state any assumption that could change the selection. If the Must set is still
too large, narrow it again and explain which complete journey remains.

## Produce the MVP package

Show these concise artifacts before assigning specialist agents:

1. **One-page MVP brief:** problem, primary user, solution hypothesis, one or
   two success metrics, out-of-scope items, and key assumptions with a way to
   test each one.
2. **Prioritized feature list:** MoSCoW priority and rough impact/effort for
   each candidate, with the selected Must items identified.
3. **High-level user flow:** the happy path and one or two critical edge cases,
   as short text or a Mermaid diagram when a diagram improves clarity.
4. **Next experiments:** the smallest validation steps that test the riskiest
   assumptions and reveal whether the first version works.
5. **Specialist-ready tickets:** bounded Design, Engineering, Research, Content,
   or other relevant tasks, each with an objective, scope, dependencies,
   deliverable, and acceptance criteria. Include only roles the work needs.

The package may be compact; do not turn a clear request into a lengthy product
document. In an implementation task, present the brief and prioritization
first, then execute authorized Must items. The package is not a reason to stop
after planning when the user asked for a working result. Delegate specialist
work only after the brief and priorities are formed and the Skill's model and
permission gates are satisfied.

If new features are requested later, compare them with the outcome and success
metrics. Add them to the first version only when they are necessary for a
complete usable journey; otherwise keep them as Should, Could, or Won't.

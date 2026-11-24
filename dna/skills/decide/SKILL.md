---
name: decide
description: Choose between options (ideas, stacks, architectures, scope cuts) with criteria fixed before scoring, independent scores first, feasibility as a veto, and a one-line entry in the decision ledger. Use whenever a team or a person must pick one option and later explain why.
argument-hint: <the decision to make>
---

# Decide

## 1. Fix the criteria first

Take criteria from whoever decides success (a rubric, a client, a platform), quoting the source.
If there is none, use impact, effort, risk and fit with the team. Mark any **veto** criteria, such
as "feasible in the time we have": failing a veto removes the option whatever its total.

## 2. Score independently, then compare

- With a team: each person scores 1–5 alone before any discussion, so the loudest voice does not
  set the anchor. Collect, reveal, discuss only the top two.
- Alone or with the agent only: the agent scores, then argues the strongest case for the
  runner-up before confirming.
- Use findings from `/dna:discover` explicitly. If discovery flagged the chosen option as crowded,
  the decision must say how the option escapes the crowd.

## 3. Record it

Append one row to the project's `DECISIONS.md` (create it from this header if missing):

```markdown
| Date | Decision | Alternatives | Why | Revisit if |
|---|---|---|---|---|
```

"Revisit if" is a concrete trigger ("core flow not working by 14:00", "fewer than 100 views after
5 videos"), not "if needed".

Write a full ADR only when the trade-off will be questioned later by someone who was not in the
room. Keep it under one page: context, options with pros and cons, decision, consequences, and how
we would know it was wrong.

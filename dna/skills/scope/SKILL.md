---
name: scope
description: Turn a chosen idea into a Must/Should/Could/Won't list, a walking-skeleton build order and a timeline with checkpoints computed back from the deadline. Use right after a decision, when a plan is slipping, or when someone asks what to build first.
argument-hint: <deadline or horizon>
---

# Scope

## 1. MoSCoW in fifteen minutes

| Must | Should | Could | Won't |
|---|---|---|---|

- **Must** is the smallest thing that proves the value end to end. If it is not done, nothing
  else matters.
- **Won't** is as important as Must. Write it down so nobody builds it by accident.
- Each item names how it will be verified (see `/dna:verify`).

## 2. Build order: skeleton, muscle, skin

1. **Skeleton:** the core flow working for real, end to end, with plain screens or output.
2. **Muscle:** real states, error handling, the screens or outputs people will see.
3. **Skin:** polish and Could items, only when the skeleton is verified.

## 3. Timeline back from the deadline

Place checkpoints as shares of the available working time, then adjust to real windows (venue
hours, sleep, other commitments):

| Share of time | Checkpoint |
|---|---|
| 10% | Decision made, scope written, environment running for everyone |
| 35% | Skeleton verified end to end |
| 75% | **Feature freeze**: from here only fixes, polish and deliverables |
| 90% | Deliverables done (demo recording, docs, submission drafts) |
| 100% | Deadline, with a buffer already spent on nothing |

Each checkpoint has an owner. At each one ask: are we on time, and if not, what moves from
Should to Won't? Is anyone blocked for more than 20 minutes? Is the work pushed?

For horizons of weeks or more, replace the table with milestones that each end in something
verified and shown to the people who decide success.

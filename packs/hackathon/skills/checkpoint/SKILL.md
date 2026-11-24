---
name: checkpoint
description: Run a hackathon checkpoint - compare the real state against PLAN.md, verify the core flow instead of trusting claims, cut scope when behind, check deliverables and official announcements, and at code freeze confirm what the judges will see on the remote. Use at each planned checkpoint, when the team feels behind, and at code freeze.
argument-hint: [freeze]
---

# Checkpoint

Takes five minutes. Run it at every checkpoint in `PLAN.md` and whenever someone feels behind.

## 1. Where are we, really

- Time now against the next checkpoint in `PLAN.md`.
- Core flow status, **observed** with `/dna:verify`, not reported. "Almost working" is not working.
- Anyone blocked for more than 20 minutes: name them and who unblocks them (teammate or mentor).

## 2. Cut, don't hope

If behind, move items from Should to Won't now, starting with the lowest impact per hour. Past
the feature freeze, only fixes, polish and deliverables. Record each cut as a line in
`DECISIONS.md`.

## 3. Deliverables and announcements

- Walk the deliverables in `EVENT.md`: which exist, which have an owner, which are at risk.
- The demo recording is made early (before the final push), not at the deadline.
- `AI_USAGE.md` and `prompts/` are updated now, not at the end, if the event requires them.
- Check the official channel recorded in `EVENT.md` for changed deadlines or rules.

## 4. Pushed means on the remote

Run `git fetch` and compare against the remote's main branch, not a local clone. A reviewer of
the Open Payments results once judged a stale local clone and wrongly reported a README missing.

## 5. Freeze mode (`/hackathon:checkpoint freeze`)

At the code freeze:

- Everything the judges will see is on the remote main branch; the repo is public if required.
- Record the last commit's time on the remote against the freeze time in `EVENT.md`.
- **No commits after the freeze**, not even docs, unless the rules allow it. In Medellín, two
  teams with strong projects pushed after the freeze, and an honest judging penalizes that.
- `LIMITATIONS.md` names what does not work, in short lines.

Update the status line at the top of `PLAN.md` and tell the team the next checkpoint and owner.

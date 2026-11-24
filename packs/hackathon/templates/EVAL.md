# Evaluation protocol

Written and committed **before** looking at any result. Changing it afterwards requires a line in
`DECISIONS.md` explaining why.

## What we measure

| Metric | Definition | Why it matters to the judges | Gate (minimum to claim success) |
|---|---|---|---|

## Data

- Organizer data never enters git. Location: {{DATA_DIR}} (gitignored).
- Held-out set: {{HELDOUT_DESCRIPTION}}. Sealed; only its sha256 is versioned: `{{HELDOUT_HASH}}`.
  Nobody tunes on it. It is opened once, for the final run.
- Development set: {{DEV_SET_DESCRIPTION}}.

## Paid model calls

Hard cap: {{BUDGET_CAP}}. Spend in steps (free checks, one call, a few, one full run), stop at the
first surprise, report the cost of each step. Tests and CI use a stub.

## Final run

Date, command, commit and results go here, unedited.

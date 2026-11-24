# Hackathon pack

For hackathons (24–48 h) and datathons (several days). Needs the `dna` plugin.

| Skill | When |
|---|---|
| `/hackathon:kickoff <folder> <event URLs…>` | Event start: reads the rules, writes the project harness and a timed plan |
| `/hackathon:ideate` | Recon of winners and crowded themes, candidate canvases, judge scoring, decision |
| `/hackathon:checkpoint [freeze]` | Every checkpoint, and at code freeze |
| `/hackathon:pitch` | Once the core flow works; again before presenting |

Agent: `judge` scores with the event's own rubric.

## What it writes into a project

`AGENTS.md` (+ `CLAUDE.md` importing it), `EVENT.md`, `PLAN.md`, `DECISIONS.md`,
`LIMITATIONS.md`, `.harness/manifest.json`, and when the event needs them `AI_USAGE.md` +
`prompts/` and `EVAL.md`. No product code, ever.

## Where its rules come from

| Rule | Source |
|---|---|
| Quote the pre-built and AI policies verbatim; generate process files only when unsure | Open Payments 2026: code before the start meant disqualification |
| Re-check the official channel at every checkpoint | Open Payments: the upload deadline moved from 12:00 to 11:00 two days before |
| Core flow end to end before anything else; no login screens | Open Payments judges: "el primer paso es un pago completo"; Alex Lakatos on login screens |
| Pitch leads with the differentiator when the theme is crowded | Our Medellín repo headlined the most crowded corner (`RESULTS.md`) |
| Compare against the fetched remote, not a local clone | A stale clone caused a wrong finding in `RESULTS.md` |
| No commits after the freeze | Two strong Medellín teams pushed after the freeze (`RESULTS.md`) |
| Extended mode: one task per PR, teammate approval, ADRs | Factored 2026 (10 days, 253 commits) |
| Data rules: sealed held-out set, gates before results, capped model spend | Factored 2026 `eval/preregistration.md`, `live-llm-check` |
| Tool-neutral `AGENTS.md` with `CLAUDE.md` importing it | Factored team used Kiro, Claude Code and Codex together |
| Short limitations lines | Factored's limitations file grew rows of several hundred words |

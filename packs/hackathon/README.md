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
| Quote the pre-built and AI policies verbatim; generate process files only when unsure | A 2-day hackathon where code written before the start meant disqualification |
| Re-check the official channel at every checkpoint | The same event moved its upload deadline an hour earlier two days before |
| Core flow end to end before anything else; no login screens | That event's judges said in public talks that their first check was one complete flow, and that login screens waste time |
| Pitch leads with the differentiator when the theme is crowded | We headlined the most crowded theme of an event while our differentiators were buried |
| Compare against the fetched remote, not a local clone | A stale local clone caused a wrong finding in one of our reviews |
| No commits after the freeze | Post-freeze commits are visible in git history; we saw strong projects lose credibility over them |
| Extended mode: one task per PR, teammate approval, ADRs | A 10-day datathon with five people and 250+ commits |
| Data rules: sealed held-out set, gates before results, capped model spend | The same datathon's evaluation protocol and paid-model budget |
| Tool-neutral `AGENTS.md` with `CLAUDE.md` importing it | Teammates used Kiro, Claude Code and Codex in the same repo |
| Short limitations lines | A limitations file grew rows of several hundred words that nobody could skim |

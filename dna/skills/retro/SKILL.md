---
name: retro
description: Close a project, event or milestone by turning what happened into lessons with evidence and a proposed change to the project, its pack or the DNA, written so harness-forge can take them in as a reviewed pull request. Use at the end of a hackathon, a release, a milestone, or when someone says "what did we learn".
argument-hint: [project path]
---

# Retro

## 1. Gather evidence, not impressions

Read the project's `PLAN.md`, `DECISIONS.md`, limitations, git log (commit times against the
plan's checkpoints), and any result (scores, feedback, metrics, views). Ask the team only what
the files cannot tell: what surprised them, what they would ask at kickoff next time.

## 2. Write `RETRO.md` in the project

```markdown
# Retro — <project> (<date>)

## Outcome
<result against the success criteria set at the start, with the evidence>

## Lessons
### <short title>
- What happened: <fact, with a link, commit, timestamp or quote>
- Cost: <time lost, points lost, bug shipped>
- Change: <a new question at kickoff | a new check | a rule | a template change>
- Belongs in: project | pack:<name> | dna
```

A lesson without a fact is an opinion: drop it or find the fact. A lesson without a concrete
change is a diary entry: name the question, check, rule or template it should become.

"Belongs in" follows one rule: **dna** only if the lesson would hold for any kind of project and
has been seen in two packs; otherwise the pack; otherwise only this project.

## 3. Send it home

If the harness-forge repo is available locally, copy the lessons marked pack or dna to
`lessons/inbox/<YYYY-MM-DD>-<project>.md` there and offer to open a pull request. Never edit a
pack or the DNA directly from a retro; a human reviews every change to the harness.

---
name: kickoff
description: Start a hackathon or datathon project from the event's own documents - extract deadlines, rules, the pre-built policy, rubric, prizes and deliverables, ask the team only what is missing, and write a thin project harness and a timed plan into a target folder. Use at the start of an event (or when its rules are published) with the event's URLs or files.
argument-hint: <target folder> <event URLs or files...>
---

# Hackathon kickoff

Goal: in 10–15 minutes, go from "the hackathon just started" to a repo where every teammate and
every agent knows the deadlines, the rules, how the project is judged and what to do first.
Process and rules only: **this skill never writes product code.**

## 0. Target folder

Confirm the target folder with the user. It must be empty or new; never write outside it. The
project repo is born here, at the event, not forked from anything older.

## 1. Read every source and write `EVENT.md`

Read all URLs and files given (rules, FAQ, kickoff slides, judging page, AI policy, data
dictionary). Fill `../../templates/EVENT.md` into the target folder. Rules:

- Every fact cites its source (URL or file and section). Quote rules verbatim where wording
  matters: the pre-built policy, the AI policy, the judging criteria and their scale.
- Exact times with time zone: start, coding windows, code freeze, each submission deadline.
- Anything the sources do not answer goes to "Open questions", not to a guess.
- Record where official changes are announced (Discord, email, site). Deadlines move: the Open
  Payments organizers moved the upload deadline from 12:00 to 11:00 two days before the event.

## 2. The pre-built gate

Classify the event's policy from the quoted text:

| Policy | What this harness may generate |
|---|---|
| Public tools and libraries allowed (most events) | Process files, plus official scaffolders run live (create-next-app, uv init…) |
| Only code written during the event | Process files only; scaffolders run live by the team, not from saved templates |
| Ambiguous or silent | Process files only, and draft a one-paragraph question to the organizers |

Always: the harness-forge repo is public and generic, contains no product code, and its use is
declared in the submission (in `AI_USAGE.md` when the event asks for one).

## 3. Ask only what is missing

One batch of at most six questions, skipping anything the sources answered:

1. Team: names, strengths, who is comfortable presenting.
2. AI tools per person (Claude Code, Codex, Kiro, Cursor…). The harness stays tool-neutral.
3. Stack preference or constraints.
4. Target prize or track, if there is more than one and a team can win only one.
5. Repo language (default English) and pitch language.
6. Does the event provide data or score submissions with a metric? (switches on the data rules)

## 4. Choose the mode

- **Sprint** (event ≤ 48 h): trunk-based, push often, decisions as ledger lines, tests on the
  core flow only.
- **Extended** (several days, like Factored's 10-day datathon): issues, one task per PR, a
  teammate's approval before merge, ADRs for real trade-offs, CI from day one.
- **Data rules** (when question 6 is yes), in either mode: never commit organizer data; seal a
  held-out set and record only its hash; write metrics and gates in `EVAL.md` before looking at
  results; spend on paid model calls in small measured steps with a hard cap.

## 5. Write the harness

From `../../templates/`, fill into the target folder:

| File | Notes |
|---|---|
| `AGENTS.md` | Canonical agent file, short. Hard rules from `EVENT.md`, mode rules, commands once they exist |
| `CLAUDE.md` | One line: `@AGENTS.md`, so every tool reads the same rules |
| `EVENT.md` | From step 1 |
| `PLAN.md` | Checkpoints computed with `/dna:scope` from the real coding windows |
| `DECISIONS.md` | Ledger header |
| `LIMITATIONS.md` | Header; judges read it |
| `AI_USAGE.md` and `prompts/` | Only when the event's AI policy asks for them |
| `EVAL.md` | Only with the data rules |
| `.harness/manifest.json` | From `manifest.json`: pack version, mode, answers from step 3, files generated |
| `.gitignore` | `.env*` except `.env.example`, data folders when the data rules apply |

Keep `AGENTS.md` under about 80 lines. Rules nobody can trace to the event or to the DNA do not
go in. The code-freeze time in `AGENTS.md` and in `PLAN.md` must be the same; if the team
freezes before the official deadline as a buffer, state both times in both files.

## 6. Commit and hand off

Run `git init` if needed and propose one commit, `chore(harness): kickoff from harness-forge
hackathon <version>`. Commit with the real clock: never set or rewrite author or committer
dates, even to match the event start. Commit times are the evidence of freeze integrity. If the
real time is before the event start, stop: the kickoff runs at the event, not before. Do not
push or create remote repos without the team saying so.

Then show the team, in their language: the three nearest deadlines, the open questions for the
organizers, and the next step, `/hackathon:ideate` (or straight to `/dna:scope` if the idea is
already chosen).

# AGENTS.md

Canonical instructions for every agent (Claude Code, Codex, Kiro, Cursor…) and every human in
this repo. `CLAUDE.md` imports this file; do not duplicate it elsewhere. Keep it short.

## Project

{{PROJECT_ONE_LINER}} — built at {{EVENT_NAME}}. Event facts, rules and rubric: `EVENT.md`.
Plan and checkpoints: `PLAN.md`. Decisions: `DECISIONS.md`. Known limits: `LIMITATIONS.md`.

## Hard rules

1. **Code freeze: {{CODE_FREEZE_WITH_TZ}}.** Nothing is pushed after it. {{OTHER_DEADLINES}}
2. **Never commit secrets.** Credentials live in `.env` (gitignored); reference them by name.
3. **Core flow first.** Nothing else matters until `{{CORE_FLOW}}` works end to end and has been
   observed working.
4. **Not verified means not done.** Logic: a test. UI: a real screenshot. Integration: a real
   sandbox call. If you cannot verify it here, say so.
5. **No login or account screens** unless the core flow needs them; hard-code demo users.
6. **Won't list is binding.** Do not build anything in `PLAN.md`'s Won't column.
{{EVENT_RULES}}
{{MODE_RULES}}
{{DATA_RULES}}

## Commands

{{COMMANDS}} <!-- until the stack exists: "Add the run, test and verify commands here." -->

The verify command is the one that must pass before anything is called done.

## Workflow

{{WORKFLOW}}

## Language

Repo artifacts in {{REPO_LANGUAGE}}. Talk to people in their own language.

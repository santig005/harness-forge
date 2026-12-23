# AGENTS.md

Instructions for agents and humans changing harness-forge itself. `CLAUDE.md` imports this file.

## What this is

A Claude Code plugin marketplace: `dna/` (shared principles and skills) and `packs/<name>/` (one
plugin per kind of project). Architecture and roadmap: `docs/design.md`.

## Rules

1. **Every rule cites its fact.** A new rule, check or question in a skill names the incident,
   measurement or source it came from (inline, or in the pack's README table). No fact, no rule.
   This repo is public, so evidence is described generically ("a 10-day datathon", "a production
   app with real users"): no private repo paths, no names of other teams or people, no event or
   organizer data. Link a source only when it is public.
2. **Thin beats complete.** A pack's generated `AGENTS.md` stays under about 80 lines; DNA plus
   one pack stays under about 15 skills. Prefer sharpening an existing skill to adding one.
3. **Packs never generate product code.** They write process files and run official scaffolders
   live, only when the project's rules allow it.
4. **Packs may tighten the DNA, never drop a principle.** Changing a principle changes every pack:
   check each one in the same PR.
5. **Lessons arrive through `lessons/inbox/`** and become changes in a reviewed PR. Nothing
   auto-merges, and no skill edits the harness on its own.
6. **Bump the plugin's `version`** in its `.claude-plugin/plugin.json` when its behavior changes.
7. Repo artifacts in English; talk to people in their language.

## Checks before a PR

- `python scripts/check.py` passes; CI runs it on every PR. It checks
  manifests, frontmatter, and the paths and `/plugin:skill` commands the docs mention.
- `claude plugin validate .` passes for the marketplace, and `claude plugin validate <plugin dir>`
  for each plugin touched.
- Every skill has `name` and `description` frontmatter; the description says when to use it.
- Paths a skill references (`../../templates/…`, `../../PRINCIPLES.md`) exist.

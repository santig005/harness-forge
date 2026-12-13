# Session handoffs and context cost in a long-running agent project (2026-12-13)

Source: a daily short-form video project run by one operator through an orchestrator chat plus subagents, with
several Claude Code sessions often open in parallel on the same checkout. Figures come from the project's own
transcript-based cost tool (it reads `usage` from `~/.claude/projects/<project>/*.jsonl` and prices it with the
official table) and from the hooks described below, built and tested in one session. Reference implementation in
the source project: `tools/session_hooks.py` (~200 lines), `.claude/skills/traspaso/SKILL.md`, the hook entries in
`.claude/settings.json`, and `series/PRODUCCION.md` for the cost rules.

## Lessons

### The size of the context, not the task, is what a long session pays for
- What happened: in the session that built these hooks, two small infrastructure stages processed 2.65 M and
  3.12 M tokens for 16–17 model messages each, with 94 % and 99 % of it being cache re-reads of the same context
  (context around 180–205 K). An earlier orchestrator session had to be closed for context size, and a fork
  measured 398 K of inherited context against 61 K for a fresh agent given the same job. Every step re-reads
  everything: cost ≈ context × steps.
- Cost: nothing broke, but the expensive part was invisible — no one sees the context grow until a session
  is already slow and costly, and closing it by hand depended on someone noticing.
- Change: a `UserPromptSubmit` hook that measures the current context and, past a threshold (250 K here, via an
  env var), injects `additionalContext` asking the model to propose a handoff **when the current topic is closed,
  never mid-task**. It fires once per user message (hooks have no timer). Measurement needs no cost tool: read only
  the tail of `transcript_path` (a few MB; ~0.15 s on a multi-MB transcript), take the last main-chain assistant
  entry (`isSidechain` false, model not `<synthetic>`) and sum `input_tokens + cache_creation_input_tokens +
  cache_read_input_tokens + output_tokens`. Any error → inject nothing; a hook must never block the session.
- Belongs in: dna (candidate). Nothing in it is video-specific, but so far it has only been seen in one video-pack
  project; per the two-pack rule it waits here until a second pack confirms it. Proposed home when it does:
  a `hooks/` folder in `dna` with a self-contained script, plus one line in `PRINCIPLES.md` (cost = context × steps;
  hand off at topic boundaries).

### A handoff must survive parallel sessions: one file per handoff, open until absorbed
- What happened: the first design kept one "Handoff" section at the top of the weekly plan and a `SessionStart`
  hook injected the topmost one. The operator pointed out at once that with two or more sessions closing in
  parallel, the second section buries the first: still in the file, but never injected. The project routinely has
  several sessions active at once (the cost tool's own "other sessions written in the last 2 minutes" warning lists
  2–3 of them).
- Cost: caught at design time, so none yet; in use it would silently drop the pending items of every session
  but the last.
- Change: one file per handoff (`<dir>/<YYYY-MM-DD-HHMM>-<session8>.md`) with a front-matter `state: open|absorbed`.
  `SessionStart` (matcher `startup|clear|compact`; not `resume`, which already has its history) injects **all**
  open ones, newest in full and the rest as pointers once they pass a size cap (12 K chars here). A `/handoff`
  skill writes the new file, carries over every pending item from the open handoffs it actually read, then marks
  exactly those as absorbed by name — never "all open", so one written by another session in the meantime stays
  open and reaches the next session. Separate files mean parallel sessions never edit the same file. Tested with
  four parallel handoffs: all four injected; absorbing three left the unread fourth and the new one open;
  absorbing twice is a no-op. Every new session sees all open handoffs (opening a session consumes nothing), so
  when the operator opens several fresh chats at once, the split of topics between them is said in the prompt.
- Belongs in: dna (candidate, same two-pack caveat). Proposed: the skill as `dna/skills/handoff/`, the injector in
  the same hook script as the context check.

### A completion notice's token count is the final context, not the consumption
- What happened: the subagent completion notice reports a token total that the project logged as each stage's
  cost for weeks. Reading the transcripts showed it is the context size at the end: one panel job reported
  256,380 tokens; the transcript held 9.7 M processed tokens (97 % cache re-reads), 4.58 USD at list price.
  Work done directly in the main chat was not logged at all.
- Cost: weeks of cost records that compared stages, models and videos on the wrong number.
- Change: if the DNA keeps a cost-logging rule, it should ship (or point to) a small transcript reader:
  per message id (last `usage` wins), split by round (`promptId` of each new user turn), tokens by kind
  (input, 5 min / 1 h cache writes, cache reads, output, thinking, web searches) priced from a table **read from the
  official pricing page with its check date, never from memory**. Optional for the handoff hook above, which only
  needs the context size.
- Belongs in: dna (candidate, same caveat; the source project's version is `tools/costo_claude.py`, ~440 lines).

### Small traps met while building the hooks
- What happened, each observed in this session on Windows with Git Bash:
  - Hook JSON with non-ASCII text came out as mojibake through a cp1252 pipe ("sesiÃ³n"). Emitting ASCII-only
    JSON (`ó` escapes) makes it encoding-proof.
  - `python3` does not exist on that machine, `python` does; the cloud image is the opposite. Command used:
    `"$(command -v python3 || command -v python)" "$CLAUDE_PROJECT_DIR/tools/…"`.
  - `TZ=America/Bogota date` in Git Bash returned UTC (05:22 instead of 00:49). Dates for file names come from the
    script (Python with a fixed offset), not from `date`.
  - A project skill created mid-session answered "Unknown skill" when invoked right away and appeared in the skill
    list a few minutes later; hooks added to an already-existing `.claude/settings.json` were picked up live.
  - Pipe-testing a hook with a Git Bash path (`/c/Users/...`) inside the JSON fails in Python; the harness passes a
    Windows path, so tests should use `cygpath -m`.
- Cost: a few test rounds each.
- Change: a "Writing hooks" checklist next to the hook scripts with these five lines.
- Belongs in: dna (with the hooks above).

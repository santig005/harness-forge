# harness-forge

**English** · [Español](README.es.md)

A shared **DNA** and per-project-type **packs** that set up an agent harness for a new project in
minutes: how to research, decide, scope, verify and learn, plus the rules of the domain.
Distributed as a Claude Code plugin marketplace; the skills follow the open SKILL.md format, so
Codex, Cursor and other tools can read them too.

| Plugin | What it gives a project |
|---|---|
| [`dna`](dna/) | [Principles](dna/PRINCIPLES.md), `/dna:discover`, `/dna:decide`, `/dna:scope`, `/dna:verify`, `/dna:retro`, and an independent `reviewer` agent |
| [`hackathon`](packs/hackathon/) | `/hackathon:kickoff`, `/hackathon:ideate`, `/hackathon:checkpoint`, `/hackathon:pitch`, and a `judge` agent that scores with the event's own rubric |
| [`video`](packs/video/) | `/video:kickoff`, `/video:reference`, `/video:storyboard`, `/video:qa`, a `viewer` agent and a probe that measures any video |

Coming next: the forge itself, which creates new packs and turns project
retros into reviewed improvements. See [docs/design.md](docs/design.md).

## Install

In Claude Code:

```
/plugin marketplace add santig005/harness-forge
/plugin install hackathon@harness-forge
```

Installing a pack also installs `dna`, which it depends on. For the video pack, use
`video@harness-forge`.

## A hackathon in practice

The event starts at 9:00. Create an empty folder, open Claude Code there and run:

```
/hackathon:kickoff . https://<event rules> https://<judging page> ./kickoff-slides.pdf
```

The repo then has the deadlines, the quoted rules, the rubric, a plan with checkpoints and a thin
`AGENTS.md` every teammate's agent reads. The target is 10 to 15 minutes; a timed dry run is still on
the [roadmap](docs/design.md#roadmap). Then `/hackathon:ideate`, build, `/hackathon:checkpoint` at
each checkpoint, `/hackathon:pitch`, and `/dna:retro` when it is over.

### What a kickoff writes

**Example, not a real event.** We invented a 24-hour hackathon and its two-person team, then followed
the kickoff skill's steps by hand on its rules and judging pages. These are excerpts from three of the
ten files that came out:

`EVENT.md`, facts with their source:

| When | What | Source |
|---|---|---|
| Wed 23 Dec 17:00 | Demo video upload, **one hour before the freeze** | rules §1 |
| Wed 23 Dec 18:00 | **Code freeze** | rules §1 |

| Rule | Verbatim text | Source |
|---|---|---|
| Pre-built policy | "All project code must be written after the opening. Public libraries and frameworks are allowed." | rules §2 |

`PLAN.md`, checkpoints computed back from the deadlines over the hours the venue is open:

| When | Checkpoint | Owner | Done |
|---|---|---|---|
| Tue 19:30 | Decision made, scope written, environment running for everyone | Dev A | |
| Tue 23:00 | Skeleton: core flow verified end to end | Dev A | |
| Wed 14:15 | **Feature freeze**: only fixes, polish and deliverables from here | Dev B | |
| Wed 16:30 | Demo recorded (upload closes 17:00), deliverables drafted, pitch rehearsed once | Dev B | |
| Wed 18:00 | **Code freeze**: everything on the remote main branch | Dev A | |

`AGENTS.md`, three of its ten hard rules (the file has 38 lines):

```markdown
1. **Code freeze: Wed 23 Dec 2026, 18:00 UTC-5.** Nothing is pushed after it. Demo video: 17:00. Submission form: 18:30.
7. **Only code written after the opening** (rules §2). Public libraries are fine; no code from older projects.
9. **Log every AI tool and prompt** in `AI_USAGE.md` and `prompts/` as you go (rules §3).
```

Each fact points to its source, and what the rules do not answer (here, whether one team can win both
prizes) goes to a list of questions for the organizers instead of being guessed.

**"Nothing pre-built" events:** the pack writes process files only, never product code; the
kickoff quotes the event's policy and generates less when the policy is strict or unclear. Keep
this repo public and declare its use in the submission.

## Contributing

Every rule cites the fact it came from, agent files stay short, and lessons arrive through
[`lessons/`](lessons/) as reviewed pull requests. See [AGENTS.md](AGENTS.md).

`python scripts/check.py` runs the same checks as CI: manifests, skill frontmatter, and the paths and
commands the documentation mentions. It only needs Python 3.9 or later.

## License

[MIT](LICENSE)

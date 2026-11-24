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
/plugin marketplace add <this repo: a local path or owner/repo on GitHub>
/plugin install dna@harness-forge
/plugin install hackathon@harness-forge
```

## A hackathon in practice

The event starts at 9:00. Create an empty folder, open Claude Code there and run:

```
/hackathon:kickoff . https://<event rules> https://<judging page> ./kickoff-slides.pdf
```

About fifteen minutes later the repo has the deadlines, the quoted rules, the rubric, a plan with
checkpoints and a thin `AGENTS.md` every teammate's agent reads. Then `/hackathon:ideate`,
build, `/hackathon:checkpoint` at each checkpoint, `/hackathon:pitch`, and `/dna:retro` when it
is over.

**"Nothing pre-built" events:** the pack writes process files only, never product code; the
kickoff quotes the event's policy and generates less when the policy is strict or unclear. Keep
this repo public and declare its use in the submission.

## Contributing

Every rule cites the fact it came from, agent files stay short, and lessons arrive through
[`lessons/`](lessons/) as reviewed pull requests. See [AGENTS.md](AGENTS.md).

# Design

How harness-forge is organized, why, and what comes next. Research behind it: the conversation
of 2026-11-15 and the sources at the end.

## Three levels

```
harness-forge (this repo, a Claude Code plugin marketplace)
├─ forge/   the parent: creates packs, harvests lessons, watches the field   (not built yet)
├─ dna/     principles + skills every pack uses: discover, decide, scope, verify, retro
└─ packs/   one plugin per kind of project; each has a kickoff that writes a project harness
              │
              ▼
           project repos — new and empty at birth, never forks; they install dna + one pack
              │
              └── /dna:retro ──► lessons/inbox/ ──► reviewed PR into a pack or the dna
```

- **The forge creates packs; packs create projects.** Only the forge creates packs, so the
  judgment about what makes a good harness lives in one place.
- **Projects install, they do not copy.** An improvement to the DNA reaches every project on
  `/plugin update`. What a kickoff writes into a project is thin and project-specific, and
  `.harness/manifest.json` records the pack version and the answers, so a later upgrade can
  re-apply a newer pack (the Copier idea).
- **One repo for forge, DNA and packs** so a DNA change is tested against every pack in the same
  PR. A pack that grows its own maintainers or must be private moves to its own repo and stays
  listed in `marketplace.json`.

## Packs are combinations of axes, not an endless list of types

| Axis | Values | Decides |
|---|---|---|
| Horizon | hours · days–weeks · months+ | How much ceremony (DNA principle 3) |
| Platform | web · mobile · IoT · media · data | Stack, environment, scaffolders |
| Verification medium | tests · screenshots · rendered video · hardware · metrics | Which sensors the pack installs |
| Risk | toy · real users · money or personal data | Hard guards |
| Who decides success | judges · users · a client · a platform algorithm | What discovery and scoring look at |

Variants inside a domain are interview answers, not new packs: short vs long video, 2D vs 3D,
fixed characters vs news are questions in a future video pack, each switching on its own checks.

## Rules for changing the harness

1. Every rule cites the fact it came from: an incident, a measured result, a source. No fact, no
   rule.
2. Agent files stay thin (DNA principle 7). A pack adds a skill only when an existing one cannot
   absorb the need; keep the total active skills of DNA + one pack under about 15.
3. Lessons enter through `lessons/inbox/` and a reviewed PR. Nothing auto-merges.
4. A lesson moves to the DNA only when it holds in two packs.

## Roadmap

1. **DNA v0 and hackathon pack v0** (done, 2026-11-23). Sources: our own projects — a
   strategy-heavy 2-day hackathon, a technical, data-heavy 10-day datathon, and the
   incident-derived agent rules of a production app with real users.
2. **Dry run:** a kickoff against a real event's published rules, timed.
3. **Video pack v0** (done, 2026-11-23): kickoff, reference, storyboard, qa, a `viewer` agent and
   `tools/probe.py`. First real use: a no-voice philosophy short built from a reference reel.
4. **Forge v0:** `/forge:new-pack` (interview and research a domain's checks, emit a pack that
   follows this design), tested by generating a mobile or IoT pack nobody wrote by hand.
5. **Forge loops:** `/forge:harvest` (cluster inbox lessons, propose PRs) and `/forge:radar`
   (monthly scan of curated sources; a new practice enters only if it changes a concrete check or
   rule). Both open PRs; neither merges.
6. **Evals for packs** with `claude plugin eval`, so a change to a skill is measured, not assumed.

## Sources

- OpenAI, [Harness engineering](https://openai.com/index/harness-engineering) — map, not manual; every mistake is a harness bug.
- Böckeler, [Harness engineering](https://martinfowler.com/articles/exploring-gen-ai/harness-engineering.html) — guides and sensors; harness templates per service topology.
- Anthropic, [Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) — initializer, feature list, progress file, browser verification.
- Gloaguen et al., [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988) — generated context files lower success and raise cost.
- Every, [Compound engineering](https://every.to/guides/compound-engineering) — plan, work, review, compound.
- [aschi2/meta-harness](https://github.com/aschi2/meta-harness) — packs, manifest, maintenance as PRs that never auto-merge.
- Lee et al., [Meta-Harness](https://arxiv.org/abs/2603.28052) — automated harness search; the far end of a self-improving forge.
- [Skill sprawl](https://dev.to/shimo4228/15-days-of-skill-sprawl-in-claude-code-lessons-from-3-audits-27em) — too many active skills degrade selection.
- [Copier updates](https://copier.readthedocs.io/en/v9.3.0/updating/) — keeping generated projects in sync with their template.

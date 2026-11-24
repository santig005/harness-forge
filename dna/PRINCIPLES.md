# DNA principles

Shared by every pack. Each principle carries the evidence it came from; a principle that loses its
reason gets deleted, not kept "just in case". Packs may tighten a principle, never drop one.

## 1. Know who decides success before building

Write down who judges the result (judges, users, a client, the algorithm of a platform) and by
which criteria, quoting the source. Score ideas against those criteria, not against taste.
*Why:* in every hackathon we studied, judges scored against a published rubric; teams that built
for it advanced, teams that built "a nice app" did not (`inteligencia-artesanal-playbook/WINNERS.md`).

## 2. Pareto: the smallest thing that proves value, end to end, first

Build a walking skeleton of the core flow (ugly, but real) before any polish. Rank work by
impact over effort; cut from the bottom when time runs short. Write a Won't list so nobody builds
those items by accident.
*Why:* "a polished screen with a broken payment loses to an ugly screen with a working one"; the
Open Payments judges' first check was one complete payment.

## 3. Ceremony scales with horizon and risk

| Horizon | Ceremony |
|---|---|
| Hours (≤ 48 h) | One plan file, decisions as one-liners, trunk-based, push often, tests on the core flow only |
| Days to weeks | Issues, one task per PR, a teammate's review, ADR only for real trade-offs, CI |
| Months or more | Designed to scale, roadmap, agent branches, a human promotes to the main branch |

Risk adds guards regardless of horizon: real users, real money or personal data mean no direct
push to the main branch, backups before migrations, and secret scanning.
*Why:* Factored (10 days) needed ADRs and review gates; the same process in a 9-hour build is a tax.

## 4. Evidence over opinion, and criteria before data

A claim about users, demand, popularity or competition carries a link or a number. Decide what
would make you continue, adjust or kill an idea before you look at the data. Prefer an API count
to a model's impression.
*Why:* models confidently invent popularity; Factored froze its evaluation gates before unsealing
the held-out set so results could not be tuned after the fact.

## 5. Not verified means not done

Verification matches the medium: tests for logic, a real screenshot for UI, a rendered file for
video, a flashed board for firmware, a held-out metric for models. Run deterministic checks
first, then an independent reviewer who did not write the work. Never grade your own work. If you
cannot verify in this session, say so explicitly instead of claiming success.
*Why:* Mercampus T-100 — a test checked that `bg-primary` appeared in the code and passed while
the card rendered almost white.

## 6. Decisions are written down, cheaply

One line per decision in the decision ledger: what, why, the alternatives, what would make us
revisit it. A full ADR only when the trade-off will be questioned later.
*Why:* a ledger line costs a minute and saves the "why did we do this?" meeting.

## 7. Thin context: a map, not a manual

Agent files hold only what the agent cannot discover by reading the repo: hard rules, commands,
where decisions live. Keep them short; they are read on every turn.
*Why:* LLM-generated context files lowered task success and raised cost by over 20%
(Gloaguen et al., arXiv 2602.11988); OpenAI's harness post: "give the agent a map, not a
1,000-page manual".

## 8. Respect what already exists

Before changing data shapes, ask what happens to the records already there. Before deleting
code, find who uses it. Anything that must happen outside the repo (an env var, a secret, a
dashboard setting) is written as its own line where the next person will look.
*Why:* Mercampus T-12c (a correct change would have locked out the 11 real accounts), T-111 (a
file that looked dead carried identity), T-113 (renamed env vars broke production).

## 9. Honest limits

Keep a short list of what does not work or was not verified. Reviewers and judges trust a team
that names its limits.
*Why:* Factored's `docs/limitations.md` was read by the judges. Keep each entry short; a
limitations file nobody can skim helps nobody.

## 10. Close the loop

Every project ends with a retro. Lessons go back to the pack or the DNA as a pull request with
evidence, reviewed by a human and never auto-merged.
*Why:* compounding only happens if lessons leave the project (Every's compound engineering); an
unreviewed self-modifying harness drifts.

## Language

Talk to people in their language. Write repo artifacts (code, agent files, commits, PRs) in the
language the project chose at kickoff; default to English so any collaborator or tool can read
them. *Why:* Mercampus T-66 and Factored rule 7 both landed there after trying otherwise.

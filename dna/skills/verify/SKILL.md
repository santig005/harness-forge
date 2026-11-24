---
name: verify
description: Prove that a change or deliverable actually works, using the check that matches its medium (tests, real screenshots, rendered video, flashed hardware, held-out metrics), then an independent reviewer. Use before saying something is done, before a PR, at checkpoints, and whenever a claim of success has not been observed.
argument-hint: <what to verify>
---

# Verify

"Done" means observed working, not written. Never grade your own work.

## 1. Deterministic checks first

| Medium | Verified means | Not enough |
|---|---|---|
| Logic | Tests pass; a bug fix has a regression test that failed before the fix | "The code looks right" |
| UI | A real screenshot at phone and desktop width, both themes if the app has them | A test that greps for a class name |
| API or integration | A real call against the sandbox or staging, response shown | A mocked call |
| Deployed app | Opened from a device off the dev machine's network | It works on localhost |
| Video or audio | The rendered file, sampled frames, audio and captions in sync | The project file compiles |
| Firmware or hardware | Compiled, flashed, serial output read | It compiles |
| Data or model | Metric on a held-out set frozen before tuning | Training-set accuracy |
| Pitch or docs | Read in full by someone playing the target audience | Spell-checked |

Run the project's verify command if it has one. Show the output, do not paraphrase it.

## 2. Independent review

Spawn the `reviewer` agent with only two things: the goal (what this should do, for whom) and
where the artifact is. Do not pass your reasoning or your opinion of the work; a reviewer that
knows what you intended reviews your intention, not the result.

## 3. Report honestly

- Verified: what was checked, how, with the output or screenshot path.
- Not verified: what could not be checked in this session and why (no browser, no device, no
  credentials). Never round "not verified" up to "done".
- Add anything that stays unverified to the project's limitations list.

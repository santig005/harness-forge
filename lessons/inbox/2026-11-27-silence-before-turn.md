# Plan a silence before the turn (held from the 2026-11-27 reels scan)

Split out of `applied/2026-11-27-reels-scan-4.md` when the rest was applied (pack video 0.6.0). Held because its
source is a written rule in another repo, not a measurement: apply it only after retention at the reveal on our own
channels supports it.

## Lessons

### Plan a silence before the turn
- What happened: the toolbox's directing guide asks for at least two real near-silences before the turn or the
  peak, with one of the film's most important sounds landing right after, and at least two sound transitions
  (the next shot's sound arrives early, or the last shot's sound runs over the cut). It is a written rule, not a
  measurement; the guide says it comes from the failures its authors saw most.
- Why it matters: our storyboard says "silence is a cue too" but never plans one; our 30 s explainers run music
  and voice wall to wall, and the reveal lands on the same bed as everything else.
- Change (proposed): storyboard places one near-silence (bed out, voice only, or nothing for 0.3–0.6 s) right
  before the reveal, with the reveal's sound as the first hit after it; qa reads it from `sound_probe` silences.
  Validate on the next episode against retention at the reveal before making it a rule.
- Belongs in: pack:video

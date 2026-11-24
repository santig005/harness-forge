# Retro — from hand-built episodes to a series kit (2026-11-24)

Outcome: after two hand-built episodes, a shared kit (cards, faces, beat reactions, look switch), a base score with
swappable instrument kits, and an episode generator. Episode 3 went from generator to a validated render in about 30
minutes of wall clock, against several hours for episode 2. The same grid then carried a second look (paper cut-out).

## Lessons

### Extract the kit on the third episode, not the first
- What happened: episodes 1–2 were written by hand; their shared parts became the kit and the generator. Building
  the kit first would have guessed the wrong abstractions (the grid, the CTA split and the beat reactions only
  appeared while iterating).
- Change: video pack README — for a series, write episodes 1–2 by hand, extract the kit when starting episode 3.
- Belongs in: pack:video (and it is the DNA's rule of three)

### A long final card breaks the pulse the rest of the video set
- What happened: the CTA held two bars; the independent viewer flagged it as the one place the rhythm broke. The
  reference held its CTA about 2.7 s. Split into two one-bar cards in all episodes and in the generator.
- Change: storyboard rule — in grid-cut styles no card lasts longer than the others; split long lines.
- Belongs in: pack:video

### Keep the arrangement, swap the timbres
- What happened: the paper look needed acoustic sound; the score kept its structure (grid, card hits, held breath,
  melody after the cut) and only swapped instrument functions with the same signatures.
- Change: none in the pack; a pattern for any series with more than one look.
- Belongs in: project

### Before changing the meter, look at the signal
- What happened: three paper-wipe bars read "no sound on the card". The spectrogram showed the knock exactly on the
  bar line. Two tool changes followed: SuperFlux onset detection (kept: steady noise no longer floods the onset
  stream; clicks bias −0.1 ms, reference numbers unchanged) and a percentile threshold (reverted: it doubled false
  onsets on the clicks). The remaining misses were a mix problem: a soft woodblock under a paper rustle. Moving the
  rustle off the bar line and making the slap louder gave 15/15.
- Change: qa skill — when a sync check fails, read the spectrogram at that time first; every change to a probe is
  re-validated on the synthetic clicks and the reference before its numbers are trusted.
- Belongs in: pack:video

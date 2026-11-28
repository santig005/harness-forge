# Scan — a second read of Animated Shorts (2026-11-25)

Source: a public short-form reel promoting [mromidev/claude-animated-shorts](https://github.com/mromidev/claude-animated-shorts)
(MIT), the skill whose look-match loop the first scan already took. This pass read the rest of it: `SKILL.md`, the
shared brief and motion report of its look study, and `short_qa.py`. The skill measures its targets on 20 videos of
one channel. Only ideas were taken, with a citation.

## Lessons

### One-frame jumps are glitches unless the storyboard planned them
- Source: its QA flags frames whose change is over 3× the local median, outside planned cuts, flashes and crossfades.
- Change: `probe.py` lists pops as events [start, end]. Two changes from the source: the reference level is the
  upper quartile of the frames that changed nearby (with the plain median, animation on twos flags every drawing,
  and a subject on twos over a drifting background flags too), and hard cuts are left out. qa checks each event
  against the storyboard.
- Validation: synthetic clips: one intruding frame on ones and on twos and a 3-frame camera snap are flagged; clean
  clips on ones, twos and threes, a small subject, a subject on twos over drift, a hard cut and a still stretch are
  not. On a fast-edited reel it flagged a cut covering half the frame (missed by scene detection) and UI elements
  cutting in, all real.
- Belongs in: pack:video

### Reactions lead the word; stillness keeps the camera alive
- Source: measured on its reference: expression or action changes land 0–3 frames before the word onset (its own
  render was ~2 frames late); slow push-ins in 70% of quiet frames, median 0.14 %/frame, no hand-held float; its QA
  reads a still span of 12 frames or more as a freeze.
- Change: storyboard (voice clock line; rule 10).
- Belongs in: pack:video

### One reference video is an anecdote
- Source: its targets are medians and ranges over 20 videos of the channel; burned-in captions are masked before
  measuring ink and colour, since their outlines read as lines.
- Change: reference.
- Belongs in: pack:video

### Render traps that cost a pass
- Source: its gotchas: pixel-sized post values that do not scale with output height make 0.5× stills disagree with
  the 1.33× final; Remotion writes a silent audio track, so the mux must map the mix explicitly.
- Change: qa sections 2 and 3.
- Belongs in: pack:video

### The viewer looks for misreadings
- Source: its verifier caught a one-rope swing reading as a hanging, a flag reading as another country's and a cut-off
  foreground bush reading as a ball (our own plank-as-oar is the same class).
- Change: `viewer` agent, new item.
- Belongs in: pack:video

### Not taken
- Sandboxes with one agent owning each file and a merge step: it works, but heavy for the pack; a DNA candidate if
  a second pack needs it.
- Its look values (light presets, ink widths, palettes, proportions): style, not process.
- Film grain inflating the file 4× and Remotion temp bundles filling the disk: engine notes, not video process.

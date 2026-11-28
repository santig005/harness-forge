# Scan — one scene in seventeen animation looks (2026-11-25)

Source: a public 20 s short-form reel showing the same lunar-lander descent animated in seventeen code-made looks,
about one second each (dark pixel grunge, stick figure, paper cut-out, HD pixel sprite 3D, cardboard diorama,
minimal counter, hand puppet theatre, whiteboard, pixel art, limited animation, low-poly neon 3D, woodcut,
sketchnote, coloured shadow puppetry, stop-motion clay, silent film, paper craft). The prompts were gated behind a
comment and were not read. Measured with `probe.py`, one frame per look and 1:1 crops.

## Lessons

### Cadence is part of a look, and a contact sheet hides it
- What happened: repeated frames per look, on the phone area of the reel: ~20% for most looks (consistent with a
  24 fps render converted to 30), 52–62% for paper cut-out, cardboard diorama, pixel art and stop-motion clay
  (on twos), 89% for woodcut. "Stop-motion clay" was smooth shaded 3D at 1:1; holding each drawing two frames was
  most of what sold it. Neither the probe nor `STYLE.md` captured this, and a 2-fps sheet cannot show it.
- Change: `probe.py` reports drawings per second (per tile, read from the tiles that move most, so a background on
  ones does not hide a subject on twos), with a cadence label and a per-second list; reference adds cadence to the
  Rendering row; qa checks it against the reference.
- Validation: synthetic clips at 30 and 24→30 fps on ones, twos and threes, a small subject on twos, a subject on
  twos over a background drifting on ones, and a still stretch all read correctly (twos over drift: 14.2 for a
  true 12, label correct). On the reel, seconds inside a hand-made look read 12–15 and the reel overall reads ones.
- Belongs in: pack:video

### A look is chosen from frames, not from its name
- What happened: the reel is a look test: same subject, motion and timing; only the look changes. Our series kit
  already carried a second look on the same grid.
- Change: kickoff — when the look is undecided, render one beat in 3–4 looks with the same timing and choose from
  the frames.
- Belongs in: pack:video

### Not taken
- The catalogue of seventeen names: thin beats complete, and a name says little about the rendering (it is the
  1:1-crop rule again).

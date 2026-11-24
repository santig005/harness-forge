# Retro — first video made with the video pack (2026-11-23)

Outcome: a 33 s no-voice short built from a reference reel, inside an existing repo. Every
measured target passed on the second render (1 cut, no still stretch, −14.7 LUFS, loop seam
0.007). About 2 hours from reference link to final render.

## Lessons

### A state change the viewer cannot see did not happen
- What happened: planks flying off the boat read as an oar to the independent viewer; the core
  idea (replaced plank by plank) was invisible although the code did exactly that.
- Cost: one full render and a review cycle.
- Change: a storyboard rule — every replacement, count or transformation gets a visible marker
  (before/after color, a flash, a counter), and moving debris never crosses the subject toward
  the camera.
- Belongs in: pack:video (storyboard skill)

### The 2 fps contact sheet misleads about timing
- What happened: the viewer claimed a card appeared before the hard cut; the probe measured the
  cut at 21.33 s and the card at 21.5 s.
- Cost: none, caught by measuring.
- Change: the qa skill says timing claims from a contact sheet are checked against the probe or
  a frame extracted at the exact time before acting on them.
- Belongs in: pack:video (qa skill)

### Loops need the pose, not only the camera, to return
- What happened: the first stills showed the last frame differing from the first (smile, head
  pose) although the camera returned.
- Cost: one stills pass.
- Change: storyboard rule 7 adds "every animated value (pose, light, sky) returns to its opening
  value"; qa compares frame 0 with the last frame side by side.
- Belongs in: pack:video

### Stills before the full render paid for themselves again
- What happened: the first stills pass caught an iris rotated to the top of the eye, a macro shot
  too close, and wrapped text, all before a 3.5-minute render.
- Change: none; confirms dna principle 5 and the reference step order.
- Belongs in: dna (evidence for principle 5, second pack)

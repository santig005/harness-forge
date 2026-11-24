# Retro — deeper reference analysis (2026-11-24)

Outcome: the user said the first two videos missed the reference's look and sound. A deeper pass
found the look was pixel art (not clay 3D) and the sound a 16-bar, 112.5 BPM score on a strict
16th grid with the edit cut to the bar. Rebuilding one episode on that grid matched duration,
cut, key, grid share and loudness; card sync went from 25% to 61% (reference 78%).

## Lessons

### Thumbnails hide rendering technique
- What happened: STYLE.md v1 said "soft toy 3D" from a 216 px contact sheet; 1:1 crops show Bayer
  dithering, a ~4 px pixel grid and outlines.
- Cost: two episodes built in the wrong look.
- Change: reference skill requires three full-size frames and 1:1 crops before describing style.
- Belongs in: pack:video

### Sound is half the style and can be measured
- What happened: v1 described sound as "plucks + effects". sound_probe found tempo, key, class
  shares, the bass slot (4th 16th), silences, and that captions sit on bar lines; AudioSet tags
  gave a timbre target (ringtone/ding) we tuned toward.
- Change: tools/sound_probe.py; reference and qa skills use it; STYLE.md carries sound targets.
- Belongs in: pack:video

### Fades make on-beat captions read late
- What happened: cards that faded out 0.1 s before the beat measured as off-beat (4/16 synced).
  Hard swaps on the beat: 11/18.
- Change: qa skill note; storyboard swaps cards on the beat in grid-cut styles.
- Belongs in: pack:video

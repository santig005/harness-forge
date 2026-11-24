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

### Calibrate the measuring tool before trusting a bad number
- What happened: card sync read 61%; synthetic clicks showed sound_probe placed onsets 31.6 ms early
  (sd 3.5) and caption detection counted rolling digits and clocks behind the card. Corrected:
  15/16 (94%), the same as the reference; planned cards 14/14.
- Change: bias correction in sound_probe.py and a `--cards=<storyboard>` check of planned card
  times, free of detection noise.
- Belongs in: pack:video (tools)

### Props that react to the beat give motion and sync at once
- What happened: widening the opening dropped its motion to 0.003; a squash on every beat for the
  faced clocks brought it back above the floor and matched the reference's reacting props.
- Change: storyboard idea for grid-cut styles: give props a beat reaction (period = beat, so loops close).
- Belongs in: pack:video

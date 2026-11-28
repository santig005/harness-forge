# Scan — a second list of public video skills (2026-11-25)

Source: a short-form post listing fifteen GitHub repos to turn Claude into a video editor. Read on 2026-11-25.
Two were already applied in the first scan (HyperFrames, FFmpeg Skill by kajisho5). Only ideas were taken, with
a citation; no text was copied (two repos declare no license).

Repos read in depth: [Barty-Bart/motion-graphics](https://github.com/Barty-Bart/motion-graphics) (`sound-effects`,
`explainer-engaging`), [mattypark/Motion-graphics-skill](https://github.com/mattypark/Motion-graphics-skill)
(`motion-video-director`), [AgriciDaniel/claude-shorts](https://github.com/AgriciDaniel/claude-shorts).

Not taken: a three.js API reference (not process; thin beats complete), a diffusion motion-transfer research repo
(not a skill), two editors for camera footage (long-to-short, talking heads: another kind of project), a hub of
motion packs whose verify scripts our probes already cover, a second ffmpeg recipe skill, and a curated list
of 180 video repos (kept as a source for later scans). One listed repo did not exist.

## Lessons

### A public video needs the licence of every sound
- Source: Motion-graphics' sound pass lists each sound's source and licence in a credits file, checks the licence
  page for the use case before every export, and refuses to call an unknown licence fine.
- Change: kickoff writes a sound policy into the brief; qa section 5 checks `CREDITS.txt`.
- Belongs in: pack:video

### Loudness alone does not catch clipping after encoding
- Source: the same skill measures true peak and a mono fold-down on the exported MP4; the director skill targets
  −14 LUFS with true peak ≤ −1.5 dBTP.
- Change: qa section 1 measures true peak in stereo and mono.
- Belongs in: pack:video

### "You cannot hear" ends with a handoff, and voices can be measured
- Source: the sound pass hands a person the five riskiest timestamps to check with headphones. The director skill
  and claude-shorts take word timestamps from Whisper and time captions to them.
- Change: qa section 3 transcribes the MP4, diffs it against the script and leaves five timestamps; storyboard takes
  its clock from word timestamps when there is a voice.
- Belongs in: pack:video

### A voice pollutes the music's numbers
- Source: the director skill's reference protocol separates voice, music and effects with Demucs before measuring.
- Change: reference splits stems and probes the music stem.
- Belongs in: pack:video

### Frames are a function of time, and so is the seam
- Source: Motion-graphics' explainer contract: no state carried between frames, history baked once from t = 0,
  fonts embedded with a warning on fallback, and a sound tail past the loop point folded back onto the start.
- Change: qa section 5 (history, fonts); storyboard rule 7 (sound tail).
- Belongs in: pack:video

### Deferred
- Whooshes two frames early and risers ending on the hit; anchoring the bar line to the kick below 120 Hz (our
  probe finds the 16th phase, not which 16th is beat 1). Apply when a real video needs them.

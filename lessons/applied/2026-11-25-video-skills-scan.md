# Scan — public agent skills for making videos (2026-11-25)

Source: a short-form reel ranking ten Claude Code / Codex video skills by GitHub stars. All ten repos
exist and were read on 2026-11-25. Only ideas were taken, with a citation; no text was copied (one repo is
AGPL-3.0 and three declare no license).

Repos read in depth: [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) (`motion-doctrine`,
`seam-gate`), [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft),
[mromidev/claude-animated-shorts](https://github.com/mromidev/claude-animated-shorts),
[kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill).

## Lessons

### Scenes authored one by one kill momentum at every cut
- Source: HyperFrames' motion doctrine. A cut lands mid-motion on both sides, on the same axis and
  direction, ideally with one object carrying the eye across. A scene that finishes entering early gets
  more story, not idle breathing. A 0.3–0.75 s stillness goes between an action and its result.
- Change: storyboard rule 10.
- Belongs in: pack:video

### Sync is only true in the delivered file
- Source: Video Shotcraft. After rendering, it pulls the audio back out of the finished video and checks
  every cut against the beat (error ≤ 3 frames). It also caps whole-frame beat hits at three per film,
  so only the element layer reacts to the other beats.
- Change: qa section 3 measures the muxed MP4, never the stand-alone mix; storyboard rule 9 caps
  whole-frame hits.
- Belongs in: pack:video

### A look-match needs side-by-side frames and a score per area
- Source: Animated Shorts. Its look was reached in four verifier rounds on side-by-side sheets
  (ours vs reference), each area scored out of 10 (colour, light, ink, textures, characters, depth,
  composition), with a numbered fix list naming frames. Scores rose from 3–7 to 5–7 across rounds.
- Change: qa section 4 and the `viewer` agent score style distance per area on side-by-side sheets.
- Belongs in: pack:video

### Render hygiene that saves a re-render
- Source: Video Shotcraft and Bang Motion forbid unseeded randomness and wall-clock time, so every frame
  is reproducible. Shotcraft delivers each music video twice, with and without the music track and
  with effects kept, so the creator can post with platform audio. FFmpeg Skill checks the export
  against a platform's limits.
- Change: qa section 5.
- Belongs in: pack:video

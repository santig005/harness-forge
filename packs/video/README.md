# Video pack

For short and long videos made with code (Remotion, three.js), AI generation, or both. Needs the
`dna` plugin.

| Skill | When |
|---|---|
| `/video:kickoff <folder> [idea]` | New series or channel: interview, theme saturation, series brief |
| `/video:reference <url or file>` | A video to emulate: turn it into a measurable `STYLE.md` |
| `/video:storyboard <topic>` | Before building: beats, cards, sourced facts, sound cues, loop |
| `/video:qa <render>` | After every render: measurements, frames, first-time viewer |

Agent: `viewer` watches frames as a first-time scroller and names the swipe points.

Tools: `tools/probe.py` measures the picture (cuts, motion per second, still stretches, cadence in
drawings per second, one-frame pops, loudness, loop seam, contact sheet); `tools/sound_probe.py` measures the sound (tempo, 16th-grid share,
event classes, notes and key, silences, AudioSet tags with `--tags`, and sound-to-picture sync
against chance). The same numbers describe a reference and check our render. Optional, installed
when a video has a voice: `openai-whisper` (word timestamps) and `demucs` (split voice from music).

## Series

Write episodes 1 and 2 by hand; when starting episode 3, extract what they share into a series kit (cards,
look switch, base score, an episode generator). Earlier, the kit guesses the wrong abstractions; later, every episode
pays for the duplication. The kit also lists what an episode may vary (opening image, set, signature move, ending)
and what it may not (character, look, counter, captions, end card), so storyboard can check each new episode against
the last two.

## Where its rules come from

| Rule | Source |
|---|---|
| Look at frames before rendering in full, and after | A pipeline whose stills and contact sheets caught layout bugs before 80-minute cloud renders |
| Timing from cues, never fixed seconds | Re-timing every visual by hand after each voice change |
| A visual change at least every 2 s; no still stretch over 1.5 s | Measured on a reference explainer short (34 s, one hard cut, no stretch under the motion floor) |
| −14 LUFS | The platforms' loudness target; the reference measured −14.2 |
| Original characters only | Trademark risk of a public channel using a well-known mascot's look |
| You cannot hear: measure loudness and waveforms, and say so | Agents claiming audio was fine without any way to listen |
| Read 1:1 crops before naming a rendering style | A dithered pixel-art render was described as clay 3D from contact-sheet thumbnails |
| Measure the edit against the beat | The reference cut one card per bar and its only hard cut on a downbeat; matching that grid took our card sync from 25% to 61% |
| Cut mid-motion, same axis and direction; no idle breathing; stillness before the result | A public motion doctrine for agent-made video ([HyperFrames](https://github.com/heygen-com/hyperframes)) |
| Measure sync on the muxed MP4; at most three whole-frame hits | A public skill that re-checks cuts against the beat in the finished file ([Video Shotcraft](https://github.com/Vincentwei1021/video-shotcraft)) |
| Side-by-side sheets scored per area | A public look-match loop that reached its style in four scored rounds ([Animated Shorts](https://github.com/mromidev/claude-animated-shorts)) |
| Seeded randomness; a version without music | Same skills; posting with platform audio needs the music-free cut |
| Source and licence of every sound in `CREDITS.txt`; unknown blocks publishing | A public sound-pass skill that checks each sound's licence page for the use case before export ([motion-graphics](https://github.com/Barty-Bart/motion-graphics)) |
| True peak ≤ −1.5 dBTP, stereo and mono; five timestamps for headphones | Same skill (mono check, timestamps for a person) and a public director skill's loudness target ([Motion-graphics-skill](https://github.com/mattypark/Motion-graphics-skill)) |
| History baked from t = 0; fonts embedded; loop sound tail folded onto the start | The same repo's frame-as-a-function-of-time contract for rendered explainers |
| Voice timing from word timestamps; QA diffs the transcript | Public skills that time captions to Whisper word timestamps (Motion-graphics-skill, [claude-shorts](https://github.com/AgriciDaniel/claude-shorts)) |
| Split stems before probing a reference with voice | The director skill's reference protocol (Demucs before measuring sound) |
| Cadence (drawings per second) in `STYLE.md` and QA | A reel of one scene in 17 code-made looks: the hand-made ones held each drawing two frames or more (52–89% repeated frames against ~20% for the rest); "stop-motion clay" was smooth 3D on twos |
| Undecided look: one beat in 3–4 looks, same timing | The same reel; our series kit carried a second look on the same grid |
| Every pop is planned; one-frame jumps are glitches | Animated Shorts' frame-by-frame QA, which flags jumps over 3× the local motion outside planned cuts and flashes |
| Visual reactions 0–3 frames before the word | Measured by the same skill on its 20-video reference; its own render was about 2 frames late |
| Stillness stops the action, not the camera | Same reference: slow push-ins in 70% of quiet frames (median 0.14 %/frame); its QA reads a still span of 12 frames as a freeze |
| Several reference videos, median and range; mask burned-in captions | Same skill: targets from 20 videos of one channel, caption band masked before measuring ink and colour |
| Pixel-sized values scale with output height; one still at final scale | Same skill: stills at 0.5× and a final at 1.33× disagree when outline width or blur do not scale |
| The mix is the MP4's first audio track | Same skill: Remotion writes a silent audio track, so the mux maps the mix explicitly |
| The viewer names misreadings | Same skill's verifier: a one-rope swing read as a hanging, a flag as another country's, a cut-off bush as a ball |
| Compress a dynamic voice before the loudness pass; recheck loudness when the voice engine changes | Our first episode with a commercial neural voice mixed to −15.5 LUFS (voice crest ~22 dB) through a chain that gave −14.4 with the free voice; −22 dB / 3:1 on the voice reached −14.0 (`lessons/applied/2026-11-27-dynamic-tts-loudness.md`) |
| Each episode differs from the last two on the kit's variable list | A mascot series where two episodes shared a kitchen and two opened on a calm wide shot; 55.8 % stayed on one of them against a 70 % reference (`lessons/applied/2026-11-27-reels-scan-4.md`) |
| Look written as measurable limits; the face stays a flat texture | A public reel stating a look as six numbered limits; on our own mascot the literal limits scored below the smooth baseline (5.5/5 vs 7/6) and beat it (8.5/8) once the face was a flat texture (`lessons/applied/2026-11-26-reels-scan-3.md`) |
| Voiced cues anchored to words, not seconds | A public open-source shorts tool keys each cue to a script word; every re-recorded take of our voice moved all the cue times (same lesson) |
| Sound sources: licensed catalogue, then generated, never ripped | A public reel on sound tools for agents: a catalogue API returning the licence per file fills `CREDITS.txt` without guessing (same lesson) |
| Decisions table and approved style frame beside `STYLE.md` | A public film toolbox that keeps a user's style as its fixed rules, a table of decisions against the base, and the approved frame (same lesson as the series row) |

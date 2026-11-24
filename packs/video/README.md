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

Tools: `tools/probe.py` measures the picture (cuts, motion per second, still stretches, loudness,
loop seam, contact sheet); `tools/sound_probe.py` measures the sound (tempo, 16th-grid share,
event classes, notes and key, silences, AudioSet tags with `--tags`, and sound-to-picture sync
against chance). The same numbers describe a reference and check our render.

## Series

Write episodes 1 and 2 by hand; when starting episode 3, extract what they share into a series kit (cards,
look switch, base score, an episode generator). Earlier, the kit guesses the wrong abstractions; later, every episode
pays for the duplication.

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

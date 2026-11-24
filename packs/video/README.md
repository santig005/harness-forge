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

Tool: `tools/probe.py` measures any video (cuts, motion per second, still stretches, loudness,
loop seam, contact sheet). The same numbers describe a reference and check our render.

## Where its rules come from

| Rule | Source |
|---|---|
| Look at frames before rendering in full, and after | A pipeline whose stills and contact sheets caught layout bugs before 80-minute cloud renders |
| Timing from cues, never fixed seconds | Re-timing every visual by hand after each voice change |
| A visual change at least every 2 s; no still stretch over 1.5 s | Measured on a reference explainer short (34 s, one hard cut, no stretch under the motion floor) |
| −14 LUFS | The platforms' loudness target; the reference measured −14.2 |
| Original characters only | Trademark risk of a public channel using a well-known mascot's look |
| You cannot hear: measure loudness and waveforms, and say so | Agents claiming audio was fine without any way to listen |

# A more natural TTS voice broke the loudness target (2026-11-27)

Applied in pack video 0.6.0: qa (crest factor, compress first) and kickoff (recheck loudness on a voice change).

## Lessons

### Compress a dynamic voice before the loudness pass
- What happened: the first episode narrated with a commercial neural TTS (ElevenLabs) mixed to −15.5 LUFS instead
  of −14. The voice takes had a ~22 dB crest factor, against the free TTS the earlier episodes used, which mixed to
  −14.4 with the same chain. A linear loudness normalisation under a −1.5 dBTP ceiling, with a wide loudness range
  (a planned half-second bed drop), stopped short. A gentle compressor on the voice (−22 dB threshold, 3:1) plus a
  final gain-and-limit step reached −14.0 LUFS with the sample peak at −3.1 dBFS.
- Why it matters: qa already checks −14 ± 1 LUFS, but nothing says why a mix misses it or where to fix it. Changing
  to a better voice looks like a free upgrade and silently changes the mix.
- Change (proposed): qa, when loudness is more than 1 LU low, reports the voice stem's crest factor; kickoff's sound
  policy notes that a change of voice engine means checking the loudness chain again.
- Belongs in: pack:video

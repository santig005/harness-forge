"""Break a video's sound into events and line them up with what happens on screen.

usage: python sound_probe.py <video> [out_dir] [--tags] [--cards=<storyboard json with cards[].t>]
needs ffmpeg, numpy, matplotlib; --tags also needs `transformers` + torch (AudioSet tagger, downloads a model once)

Writes <out_dir>/sound.json and timeline.png and prints a report:
- tempo (BPM) and how tightly events sit on the 16th-note grid
- every onset with its class (kick/bass, tick, pluck/tonal, noise/whoosh), pitch (note name), decay and level
- sound-to-picture sync: share of each sound class that lands on a visual event (cut, motion spike, card change)
- silences, and (with --tags) what an AudioSet model hears in each second
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

SR = 22050
N_FFT = 2048
HOP = 256
NOTE = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]


def load_audio(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def stft(x):
    win = np.hanning(N_FFT).astype(np.float32)
    n = 1 + (len(x) - N_FFT) // HOP
    frames = np.lib.stride_tricks.as_strided(x, (n, N_FFT), (x.strides[0] * HOP, x.strides[0]))
    return np.abs(np.fft.rfft(frames * win, axis=1))  # (time, freq)


def note_name(f):
    if f <= 0:
        return "-"
    m = int(round(69 + 12 * np.log2(f / 440)))
    return f"{NOTE[m % 12]}{m // 12 - 1}"


def visual_events(path, dur):
    """per-frame change (30 fps), hard cuts, and changes in the caption band (top 25% of the frame)"""
    W, H = 72, 128
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-vf", f"fps=30,scale={W}:{H},format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    f = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32) / 255
    d_all = np.abs(np.diff(f, axis=0)).mean(axis=(1, 2))
    d_top = np.abs(np.diff(f[:, int(H * 0.08): int(H * 0.25)], axis=0)).mean(axis=(1, 2))
    t = (np.arange(len(d_all)) + 1) / 30

    def spikes(d, k):
        base = np.convolve(d, np.ones(15) / 15, mode="same")
        thr = base + k * d.std()
        idx = [i for i in range(1, len(d) - 1) if d[i] > thr[i] and d[i] >= d[i - 1] and d[i] >= d[i + 1]]
        out = []
        for i in idx:
            if not out or t[i] - out[-1] > 0.12:
                out.append(round(float(t[i]), 3))
        return out

    return {"t": t, "motion": d_all, "motion_spikes": spikes(d_all, 1.2), "caption_changes": spikes(d_top, 1.5)}


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    src = Path(args[0])
    out = Path(args[1]) if len(args) > 1 else src.parent / f"{src.stem}_sound"
    out.mkdir(parents=True, exist_ok=True)
    x = load_audio(src)
    dur = len(x) / SR
    S = stft(x)
    freqs = np.fft.rfftfreq(N_FFT, 1 / SR)
    times = (np.arange(S.shape[0]) * HOP + N_FFT / 2) / SR
    L = np.log1p(100 * S)

    # onset strength: SuperFlux-style positive flux (Böck & Widmer 2013): compare each frame with a frequency-max-
    # filtered frame two hops back, so steady noise (paper rustle, rain) does not read as a stream of onsets
    from scipy.ndimage import maximum_filter1d
    ref = maximum_filter1d(L, size=3, axis=1)
    flux = np.zeros((L.shape[0] - 1, L.shape[1]))
    flux[1:] = np.maximum(0, L[2:] - ref[:-2])
    bands = {"low": freqs < 200, "mid": (freqs >= 200) & (freqs < 3000), "high": freqs >= 5000}
    env = flux.sum(axis=1)
    band_env = {k: flux[:, m].sum(axis=1) for k, m in bands.items()}
    # calibrated end to end (window, SuperFlux lag, AAC priming) on synthetic clicks at known times
    env_t = times[1:] + 0.024

    # peak picking with an adaptive threshold
    med = np.array([np.median(env[max(0, i - 20): i + 20]) for i in range(len(env))])
    thr = med + 0.6 * env.std()
    onsets = []
    for i in range(2, len(env) - 2):
        if env[i] > thr[i] and env[i] == env[i - 2: i + 3].max():
            if not onsets or env_t[i] - env_t[onsets[-1]] > 0.045:
                onsets.append(i)

    # tempo from the onset envelope autocorrelation (70-180 BPM)
    e = env - env.mean()
    ac = np.correlate(e, e, mode="full")[len(e) - 1:]
    fps_env = SR / HOP
    lags = np.arange(len(ac)) / fps_env
    ok = (lags > 60 / 180) & (lags < 60 / 70)
    beat = lags[ok][np.argmax(ac[ok])]
    bpm = 60 / beat
    # grid phase: the offset that puts most onsets on 16th notes
    sixteenth = beat / 4
    ot = np.array([env_t[i] for i in onsets])
    phases = np.linspace(0, sixteenth, 40, endpoint=False)
    hits = [np.mean(np.abs(((ot - p + sixteenth / 2) % sixteenth) - sixteenth / 2) < 0.03) for p in phases]
    phase = phases[int(np.argmax(hits))]
    on_grid = float(max(hits))

    vis = visual_events(src, dur)
    vis_marks = np.array(sorted(set(vis["motion_spikes"] + vis["caption_changes"])))

    events = []
    band_def = {"sub": (30, 150), "lowmid": (150, 600), "mid": (600, 3000), "air": (5000, SR / 2)}
    for i in onsets:
        t0 = env_t[i]
        k = i + 1
        E = S[k: k + 3].mean(axis=0) ** 2
        tot = E.sum() + 1e-12
        share = {b: float(E[(freqs >= lo) & (freqs < hi)].sum() / tot) for b, (lo, hi) in band_def.items()}
        dom = max(("sub", "lowmid", "mid"), key=lambda b: share[b])
        # pitch: strongest peak in the dominant band (or 150-2500 Hz)
        lo, hi = band_def[dom] if dom != "sub" else (35, 150)
        m = (freqs > lo) & (freqs < hi)
        f0 = float(freqs[m][np.argmax(S[k][m])])
        # decay: time until the dominant band falls 12 dB below its level at the onset
        bm = (freqs >= band_def[dom][0]) & (freqs < band_def[dom][1])
        lvl = 10 * np.log10((S[k: k + int(0.6 * fps_env), :][:, bm] ** 2).sum(axis=1) + 1e-12)
        below = np.nonzero(lvl < lvl[0] - 12)[0]
        decay = (below[0] if len(below) else len(lvl)) / fps_env
        p = S[k][(freqs > 300) & (freqs < 8000)] + 1e-9
        flat = float(np.exp(np.mean(np.log(p))) / np.mean(p))
        lowm = (freqs > 30) & (freqs < 300)
        lf = [float(freqs[lowm][np.argmax(S[j][lowm])]) for j in range(k, min(S.shape[0], k + int(0.15 * fps_env)))]
        glide = (lf[-1] - lf[0]) if len(lf) > 2 else 0.0
        if share["sub"] > 0.35:
            cls = "kick/bass"
        elif share["lowmid"] > 0.45:
            cls = "low pluck/tom"
        elif share["air"] > 0.01 and flat > 0.4:
            cls = "hat/noise"
        else:
            cls = "bell/mallet"
        near = float(np.min(np.abs(vis_marks - t0))) if len(vis_marks) else 9
        events.append({
            "t": round(float(t0), 3), "class": cls, "pitch_hz": round(f0, 1), "note": note_name(f0) if cls in ("bell/mallet", "low pluck/tom", "kick/bass") else "-",
            "decay_s": round(decay, 3), "level_db": round(float(lvl[0]), 1), "low_glide_hz": round(glide, 1), "flatness": round(flat, 3),
            "bands": {b: round(v, 3) for b, v in share.items()},
            "on_16th": bool(abs(((t0 - phase + sixteenth / 2) % sixteenth) - sixteenth / 2) < 0.03), "visual_event_within_50ms": near <= 0.05,
        })

    # silences: RMS below -45 dB relative to the loudest second, for over 0.2 s
    rms = np.sqrt(np.convolve(x ** 2, np.ones(int(0.05 * SR)) / int(0.05 * SR), mode="same") + 1e-12)
    db = 20 * np.log10(rms / rms.max())
    quiet = db < -45
    silences, start = [], None
    for i in range(0, len(quiet), int(0.01 * SR)):
        if quiet[i] and start is None:
            start = i
        elif not quiet[i] and start is not None:
            if (i - start) / SR > 0.2:
                silences.append([round(start / SR, 2), round(i / SR, 2)])
            start = None

    by = {}
    for ev in events:
        b = by.setdefault(ev["class"], {"count": 0, "on_visual": 0, "on_16th": 0, "notes": {}})
        b["count"] += 1
        b["on_visual"] += ev["visual_event_within_50ms"]
        b["on_16th"] += ev["on_16th"]
        if ev["note"] != "-":
            b["notes"][ev["note"]] = b["notes"].get(ev["note"], 0) + 1
    # the other direction: how many visual events get a sound
    chance = 1 - np.exp(-len(events) / dur * 0.1)  # odds a random instant has a sound within ±50 ms
    caption_hit = [c for c in vis["caption_changes"] if np.min(np.abs(ot - c)) <= 0.05]
    spike_hit = [c for c in vis["motion_spikes"] if np.min(np.abs(ot - c)) <= 0.05]

    report = {
        "duration": round(dur, 2), "bpm": round(bpm, 1), "beat_s": round(float(beat), 4), "on_16th_grid_share": round(on_grid, 2),
        "events_per_second": round(len(events) / dur, 2), "classes": by, "silences": silences,
        "caption_changes": vis["caption_changes"], "caption_changes_with_sound": len(caption_hit),
        "motion_spikes": vis["motion_spikes"], "motion_spikes_with_sound": len(spike_hit), "chance_of_sound_within_50ms": round(float(chance), 2),
        "caption_interval_s": round(float(np.median(np.diff(vis["caption_changes"]))), 3) if len(vis["caption_changes"]) > 1 else None, "events": events,
    }

    if "--tags" in sys.argv:
        report["tags_per_second"] = tag_seconds(x, dur)
    cards_arg = next((a.split('=', 1)[1] for a in sys.argv if a.startswith('--cards=')), None)
    if cards_arg:
        # our own videos: check each planned card time against the sounds, no detection noise
        planned = [c['t'] for c in json.loads(Path(cards_arg).read_text(encoding='utf-8'))['cards'] if c['t'] > 0]
        offs = [float(ot[np.argmin(np.abs(ot - c))] - c) for c in planned]
        report['planned_cards'] = [{'t': c, 'nearest_sound_ms': round(o * 1000)} for c, o in zip(planned, offs)]
        report['planned_cards_with_sound'] = sum(abs(o) <= 0.05 for o in offs)

    (out / "sound.json").write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    plot(out / "timeline.png", x, env_t, env, events, vis, dur, report.get("tags_per_second"))

    print(f"{src.name}: {dur:.1f} s, tempo {bpm:.1f} BPM (beat {beat:.3f} s), {len(events)} sound events ({len(events) / dur:.1f}/s)")
    print(f"on the 16th-note grid: {on_grid:.0%}")
    for c, b in sorted(by.items(), key=lambda kv: -kv[1]["count"]):
        notes = ", ".join(f"{n}×{k}" for n, k in sorted(b["notes"].items(), key=lambda kv: -kv[1])[:6])
        print(f"  {c:13s} {b['count']:4d}  on grid {b['on_16th'] / b['count']:.0%}  on a visual event {b['on_visual'] / b['count']:.0%}  {notes}")
    print(f"caption changes with a sound within 50 ms: {len(caption_hit)}/{len(vis['caption_changes'])}")
    print(f"motion spikes with a sound within 50 ms: {len(spike_hit)}/{len(vis['motion_spikes'])}")
    print(f"(by chance alone: {chance:.0%}); median gap between caption changes {report['caption_interval_s']} s = {report['caption_interval_s'] / beat if report['caption_interval_s'] else 0:.2f} beats")
    if 'planned_cards' in report:
        print(f"planned card changes with a sound within 50 ms: {report['planned_cards_with_sound']}/{len(report['planned_cards'])}")
    print(f"silences over 0.2 s: {silences or 'none'}")
    print(f"wrote {out / 'sound.json'} and timeline.png")


def tag_seconds(x, dur):
    import torch
    from transformers import ASTFeatureExtractor, ASTForAudioClassification

    name = "MIT/ast-finetuned-audioset-10-10-0.4593"
    fe = ASTFeatureExtractor.from_pretrained(name)
    model = ASTForAudioClassification.from_pretrained(name).eval()
    # AST expects 16 kHz
    idx = np.linspace(0, len(x) - 1, int(len(x) * 16000 / SR)).astype(int)
    y = x[idx]
    out = []
    for s in range(int(np.ceil(dur))):
        seg = y[s * 16000: (s + 1) * 16000]
        if len(seg) < 4000:
            break
        with torch.no_grad():
            logits = model(**fe(seg, sampling_rate=16000, return_tensors="pt")).logits[0]
        p = torch.sigmoid(logits)
        top = torch.topk(p, 5)
        out.append({"s": s, "tags": [[model.config.id2label[int(i)], round(float(v), 2)] for v, i in zip(top.values, top.indices)]})
    return out


def plot(path, x, env_t, env, events, vis, dur, tags):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    colors = {"kick/bass": "#e2543c", "low pluck/tom": "#ff9f43", "bell/mallet": "#ffd23f", "hat/noise": "#8fb0ff"}
    fig, ax = plt.subplots(3, 1, figsize=(22, 9), sharex=True, gridspec_kw={"height_ratios": [1.2, 1.4, 1]})
    fig.patch.set_facecolor("#14112a")
    for a in ax:
        a.set_facecolor("#14112a")
        a.tick_params(colors="#ddd")
        for s in a.spines.values():
            s.set_color("#555")
    t = np.arange(len(x)) / SR
    ax[0].plot(t[::20], x[::20], color="#bbb", lw=0.4)
    ax[0].set_ylabel("wave", color="#ddd")
    for ev in events:
        ax[1].vlines(ev["t"], 0, 1, color=colors[ev["class"]], lw=1.4)
        if ev["note"] != "-":
            ax[1].text(ev["t"], 1.02, ev["note"], color=colors[ev["class"]], fontsize=6, rotation=90, ha="center", va="bottom")
    ax[1].set_ylim(0, 1.25)
    ax[1].set_yticks([])
    for c, col in colors.items():
        ax[1].plot([], [], color=col, label=c)
    ax[1].legend(loc="upper right", facecolor="#14112a", labelcolor="#ddd", fontsize=8, ncol=4)
    ax[1].set_ylabel("sound events", color="#ddd")
    ax[2].plot(vis["t"], vis["motion"], color="#7fe8ff", lw=0.8)
    for c in vis["caption_changes"]:
        ax[2].axvline(c, color="#ffd23f", lw=1.2, ls="--")
    for c in vis["motion_spikes"]:
        ax[2].plot(c, vis["motion"][min(len(vis["motion"]) - 1, int(c * 30) - 1)], "o", color="#e2543c", ms=3)
    ax[2].set_ylabel("picture change\n(yellow = caption)", color="#ddd")
    ax[2].set_xlabel("seconds", color="#ddd")
    ax[2].set_xticks(np.arange(0, dur + 0.01, 1))
    if tags:
        for tg in tags:
            ax[0].text(tg["s"] + 0.05, ax[0].get_ylim()[1] * 0.85, tg["tags"][0][0][:14], color="#ffd23f", fontsize=6, rotation=0)
    plt.tight_layout()
    plt.savefig(path, dpi=90, facecolor=fig.get_facecolor())


if __name__ == "__main__":
    main()

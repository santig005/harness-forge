"""Measure a video: format, hard cuts, loudness, motion over time, still stretches, loop seam, contact sheet.

usage: python probe.py <video> [out_dir]    (needs ffmpeg/ffprobe on PATH, numpy)
writes <out_dir>/probe.json, sheet.jpg (2 fps), wave.png, and prints a short report.
Used by /video:reference (to turn a reference into numbers) and /video:qa (to check our render).
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

W, H = 96, 170  # tiny grayscale frames are enough to measure change


def run(args):
    return subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace")


def probe(path):
    j = json.loads(run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height,r_frame_rate",
                        "-of", "json", str(path)]).stdout)
    v = next(s for s in j["streams"] if s["codec_type"] == "video")
    num, den = map(int, v["r_frame_rate"].split("/"))
    return {"duration": float(j["format"]["duration"]), "width": v["width"], "height": v["height"], "fps": num / den,
            "has_audio": any(s["codec_type"] == "audio" for s in j["streams"])}


def frames(path, fps):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-vf", f"fps={fps},scale={W}:{H},format=gray", "-f", "rawvideo", "-"],
                         capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32) / 255


def cuts(path):
    err = run(["ffmpeg", "-hide_banner", "-i", str(path), "-vf", r"select='gt(scene\,0.3)',showinfo", "-an", "-f", "null", "-"]).stderr
    return [round(float(x.split("pts_time:")[1].split()[0]), 2) for x in err.splitlines() if "pts_time:" in x]


def loudness(path):
    err = run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128", "-vn", "-f", "null", "-"]).stderr
    tail = err[err.rfind("Summary:"):]
    pick = lambda key: float(tail.split(key)[1].split()[0]) if key in tail else None
    return {"integrated_lufs": pick("I:"), "range_lu": pick("LRA:")}


def main():
    src = Path(sys.argv[1])
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else src.parent / f"{src.stem}_probe"
    out.mkdir(parents=True, exist_ok=True)
    info = probe(src)

    # motion: mean absolute change between frames sampled at 10 fps, smoothed over 0.5 s
    f = frames(src, 10)
    diff = np.abs(np.diff(f, axis=0)).mean(axis=(1, 2))
    smooth = np.convolve(diff, np.ones(5) / 5, mode="same")
    still_thr = max(0.004, float(np.percentile(smooth, 20)) * 0.6)
    stretches, start = [], None
    for i, v in enumerate(np.append(smooth, 1)):
        if v < still_thr and start is None:
            start = i
        elif v >= still_thr and start is not None:
            if (i - start) / 10 >= 1.5:
                stretches.append([round(start / 10, 1), round(i / 10, 1)])
            start = None

    c = cuts(src)
    report = {
        **info,
        "hard_cuts": c,
        "avg_shot_seconds": round(info["duration"] / (len(c) + 1), 2),
        "motion_mean": round(float(diff.mean()), 4),
        "motion_per_second": [round(float(smooth[i: i + 10].mean()), 4) for i in range(0, len(smooth), 10)],
        "still_stretches_over_1_5s": stretches,
        "loop_seam_diff": round(float(np.abs(f[0] - f[-1]).mean()), 4),  # ~0 means last frame matches the first
        **(loudness(src) if info["has_audio"] else {}),
    }
    (out / "probe.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-vf", "fps=2,scale=216:-1,tile=10x8", "-frames:v", "1", str(out / "sheet.jpg")])
    if info["has_audio"]:
        run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-filter_complex", "showwavespic=s=1600x200", "-frames:v", "1", str(out / "wave.png")])

    print(f"{src.name}: {info['width']}x{info['height']} {info['fps']:.0f} fps, {info['duration']:.1f} s")
    print(f"hard cuts: {len(c)} {c}  (avg shot {report['avg_shot_seconds']} s)")
    print(f"motion mean {report['motion_mean']}, still stretches >1.5 s: {stretches or 'none'}")
    print(f"loop seam diff {report['loop_seam_diff']} (under ~0.02 reads as a seamless loop)")
    if info["has_audio"]:
        print(f"loudness {report.get('integrated_lufs')} LUFS, range {report.get('range_lu')} LU")
    print(f"wrote {out / 'probe.json'}, sheet.jpg (2 fps, read left to right)" + (", wave.png" if info["has_audio"] else ""))


if __name__ == "__main__":
    main()

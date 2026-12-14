"""Measure short-form videos frame by frame (every frame, at the video's real fps).

For each video it writes, under <out>/<video-stem>/:
  sheets/sheet_0001.jpg ...  contact sheets, 60 frames each (2 s at 30 fps), 10x6 grid;
                             frame = (sheet - 1) * 60 + row * 10 + col  (row, col from 0)
  frames.csv                 one row per frame: luma, contrast, saturation, near-black %,
                             shadow tint, camera shift (1-frame and 15-frame lag), cut flag
  summary.json               the numbers a style bible needs
and <out>/summary_all.json with every video's summary plus the averages.

Compare a reference set with your own render:
  python measure.py --compare ref_out/summary_all.json mine_out/summary_all.json

Needs: ffmpeg + ffprobe on PATH, numpy.
"""
import argparse
import csv
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

W, H = 180, 320          # analysis size (9:16); small is enough for camera and colour stats
LAG = 15                 # frames; slow push-ins hide below 1-frame noise, so also measure over 0.5 s
STILL_PX = 0.15          # per-frame shift (in analysis pixels) under which a frame counts as "still"
CUT_HIST = 0.55          # histogram correlation below this = hard cut


def probe(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
         "stream=r_frame_rate,nb_frames,width,height:format=duration", "-of", "json", str(path)],
        capture_output=True, text=True, check=True).stdout
    info = json.loads(out)
    num, den = info["streams"][0]["r_frame_rate"].split("/")
    return float(num) / float(den), float(info["format"]["duration"])


def contact_sheets(path, outdir, fps):
    sheets = outdir / "sheets"
    sheets.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-i", str(path), "-vf",
         f"fps={fps},scale=216:-2,tile=10x6",
         "-q:v", "3", str(sheets / "sheet_%04d.jpg")],
        check=True)
    return len(list(sheets.glob("sheet_*.jpg")))


def frames(path, fps):
    proc = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-i", str(path), "-vf", f"fps={fps},scale={W}:{H}",
         "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    size = W * H * 3
    while True:
        buf = proc.stdout.read(size)
        if len(buf) < size:
            break
        yield np.frombuffer(buf, np.uint8).reshape(H, W, 3).astype(np.float32) / 255.0
    proc.wait()


_win = np.outer(np.hanning(H), np.hanning(W)).astype(np.float32)


def phase_shift(a, b):
    """Translation of b relative to a, sub-pixel, via phase correlation."""
    fa, fb = np.fft.fft2(a * _win), np.fft.fft2(b * _win)
    r = fa * np.conj(fb)
    r /= np.abs(r) + 1e-9
    c = np.fft.ifft2(r).real
    y, x = np.unravel_index(np.argmax(c), c.shape)

    def sub(v, n, axis):
        m1 = c[(y - 1) % H, x] if axis == 0 else c[y, (x - 1) % W]
        p1 = c[(y + 1) % H, x] if axis == 0 else c[y, (x + 1) % W]
        d = (m1 - p1) / (2 * (m1 - 2 * c[y, x] + p1) + 1e-9)
        v = v + d
        return v - n if v > n / 2 else v

    return sub(x, W, 1), sub(y, H, 0)


def hist(g):
    h, _ = np.histogram(g, bins=32, range=(0, 1))
    h = h.astype(np.float32)
    return (h - h.mean()) / (h.std() + 1e-9)


def measure(path, out_root):
    path = Path(path)
    outdir = out_root / path.stem
    outdir.mkdir(parents=True, exist_ok=True)
    fps, duration = probe(path)
    n_sheets = contact_sheets(path, outdir, round(fps))

    rows, grays, hists = [], [], []
    for i, rgb in enumerate(frames(path, round(fps))):
        r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
        luma = 0.2126 * r + 0.7152 * g + 0.0722 * b
        mx, mn = rgb.max(-1), rgb.min(-1)
        sat = np.where(mx > 0, (mx - mn) / (mx + 1e-9), 0)
        dark = luma <= np.quantile(luma, 0.2)
        row = {
            "frame": i,
            "luma": float(luma.mean()),
            "contrast": float(luma.std()),
            "saturation": float(sat.mean()),
            "near_black_pct": float((luma < 0.04).mean() * 100),
            # shadow tint: blue minus red in the darkest 20 % (positive = blue/purple, negative = brown)
            "shadow_tint": float((b[dark] - r[dark]).mean()),
            "dx1": 0.0, "dy1": 0.0, "dxL": 0.0, "dyL": 0.0, "cut": 0,
        }
        h = hist(luma)
        if grays:
            if float(np.mean(h * hists[-1])) < CUT_HIST:
                row["cut"] = 1
            else:
                row["dx1"], row["dy1"] = phase_shift(grays[-1], luma)
        if len(grays) >= LAG and not any(x["cut"] for x in rows[-LAG + 1:]) and not row["cut"]:
            row["dxL"], row["dyL"] = phase_shift(grays[-LAG], luma)
        grays.append(luma)
        hists.append(h)
        grays = grays[-LAG:]
        hists = hists[-2:]
        rows.append(row)

    with open(outdir / "frames.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    a = {k: np.array([r[k] for r in rows]) for k in rows[0]}
    step = np.hypot(a["dx1"], a["dy1"])
    lag = np.hypot(a["dxL"], a["dyL"])
    moving = (step > STILL_PX) | (lag > STILL_PX * LAG * 0.5)
    cuts = int(a["cut"].sum())
    summary = {
        "video": path.name, "fps": fps, "duration_s": round(duration, 2), "frames": len(rows),
        "contact_sheets": n_sheets,
        "hard_cuts": cuts,
        "seconds_per_shot": round(duration / (cuts + 1), 2),
        "camera_moving_pct": round(float(moving.mean() * 100), 1),
        "camera_still_pct_1frame_only": round(float((step <= STILL_PX).mean() * 100), 1),
        "median_speed_px_per_frame": round(float(np.median(step)), 3),
        "luma_mean": round(float(a["luma"].mean()), 3),
        "contrast_mean": round(float(a["contrast"].mean()), 3),
        "saturation_mean": round(float(a["saturation"].mean()), 3),
        "near_black_pct_mean": round(float(a["near_black_pct"].mean()), 2),
        "shadow_tint_mean": round(float(a["shadow_tint"].mean()), 3),
        "luma_first_half": round(float(a["luma"][: len(rows) // 2].mean()), 3),
        "luma_second_half": round(float(a["luma"][len(rows) // 2:].mean()), 3),
    }
    (outdir / "summary.json").write_text(json.dumps(summary, indent=2))
    print(json.dumps(summary))
    return summary


def compare(ref_file, mine_file):
    ref = json.loads(Path(ref_file).read_text())["average"]
    mine = json.loads(Path(mine_file).read_text())["average"]
    print(f"{'metric':32}{'reference':>12}{'mine':>12}{'gap':>12}")
    for k in ref:
        if k in mine:
            print(f"{k:32}{ref[k]:>12.3f}{mine[k]:>12.3f}{mine[k] - ref[k]:>+12.3f}")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("videos", nargs="*", help="video files or folders of videos")
    p.add_argument("--out", default="analysis")
    p.add_argument("--compare", nargs=2, metavar=("REF_SUMMARY", "MINE_SUMMARY"))
    args = p.parse_args()
    if args.compare:
        return compare(*args.compare)
    paths = []
    for v in args.videos:
        v = Path(v)
        paths += sorted(x for x in v.iterdir() if x.suffix.lower() in {".mp4", ".webm", ".mkv", ".mov"}) if v.is_dir() else [v]
    if not paths:
        sys.exit("no videos given")
    out_root = Path(args.out)
    out_root.mkdir(parents=True, exist_ok=True)
    all_s = [measure(x, out_root) for x in paths]
    numeric = [k for k, v in all_s[0].items() if isinstance(v, (int, float))]
    avg = {k: round(float(np.mean([s[k] for s in all_s])), 3) for k in numeric}
    (out_root / "summary_all.json").write_text(json.dumps({"videos": all_s, "average": avg}, indent=2))
    print("average:", json.dumps(avg))


if __name__ == "__main__":
    main()

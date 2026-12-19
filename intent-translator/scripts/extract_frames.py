#!/usr/bin/env python3
"""Extract evidence from a video (typically a screen recording) for Intent Translator.

Needs: ffmpeg + ffprobe on PATH. Pillow is optional (used for contact sheets).
If ffmpeg is missing the script exits with code 2 and says so; ask the user for
screenshots at the key moments instead.

Examples
  python3 extract_frames.py clip.mp4 --out frames/
  python3 extract_frames.py clip.mp4 --out frames/ --window 6.0:8.0 --window-fps 20
  python3 extract_frames.py clip.mp4 --out frames/ --no-scenes --uniform-fps 1

What it writes (all under --out):
  meta.json           duration, fps, resolution, and what was extracted
  uniform/            frames sampled evenly (default 2 per second)
  scenes/             frames at detected scene changes (cuts / big visual changes)
  window_<a>_<b>/     dense frames around each --window start:end (seconds)
  contact_*.jpg       timestamped contact sheets for cheap viewing (needs Pillow)
Frame file names carry their timestamp in seconds, e.g. f_00006.500.jpg
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def need_ffmpeg():
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        print("ERROR: ffmpeg/ffprobe not found. Ask the user for screenshots at the "
              "key moments (before, during, after) instead.", file=sys.stderr)
        sys.exit(2)


def probe(path):
    r = run(["ffprobe", "-v", "error", "-select_streams", "v:0",
             "-show_entries", "stream=width,height,r_frame_rate,avg_frame_rate:format=duration",
             "-of", "json", path])
    if r.returncode != 0:
        print("ERROR: could not read the video:", r.stderr.strip(), file=sys.stderr)
        sys.exit(1)
    d = json.loads(r.stdout)
    s = d["streams"][0]
    num, den = (s.get("avg_frame_rate") or s.get("r_frame_rate") or "0/1").split("/")
    fps = float(num) / float(den) if float(den) else 0.0
    return {"width": s["width"], "height": s["height"], "fps": round(fps, 3),
            "duration": round(float(d["format"]["duration"]), 3)}


def extract_fps(path, out_dir, fps, start=None, end=None, scale=None, offset=0.0):
    """Extract frames at a fixed rate; name files by absolute timestamp."""
    os.makedirs(out_dir, exist_ok=True)
    cmd = ["ffmpeg", "-v", "error", "-y"]
    if start is not None:
        cmd += ["-ss", str(start)]
    if end is not None:
        cmd += ["-to", str(end)] if start is None else ["-t", str(end - start)]
    cmd += ["-i", path]
    vf = [f"fps={fps}"]
    if scale:
        vf.append(f"scale='min({scale},iw)':-2")
    cmd += ["-vf", ",".join(vf), "-q:v", "3", os.path.join(out_dir, "tmp_%05d.jpg")]
    r = run(cmd)
    if r.returncode != 0:
        print("ffmpeg error:", r.stderr.strip(), file=sys.stderr)
        sys.exit(1)
    base = (start or 0.0) + offset
    names = sorted(f for f in os.listdir(out_dir) if f.startswith("tmp_"))
    out = []
    for i, n in enumerate(names):
        ts = base + i / fps
        new = f"f_{ts:09.3f}.jpg"
        os.replace(os.path.join(out_dir, n), os.path.join(out_dir, new))
        out.append((ts, os.path.join(out_dir, new)))
    return out


def extract_scenes(path, out_dir, threshold, scale=None):
    """Frames where the picture changes a lot; timestamps from ffmpeg's showinfo."""
    os.makedirs(out_dir, exist_ok=True)
    vf = f"select='gt(scene,{threshold})',showinfo"
    if scale:
        vf += f",scale='min({scale},iw)':-2"
    cmd = ["ffmpeg", "-v", "info", "-y", "-i", path, "-vf", vf, "-vsync", "vfr",
           "-q:v", "3", os.path.join(out_dir, "tmp_%05d.jpg")]
    r = run(cmd)
    times = [float(m.group(1)) for m in re.finditer(r"pts_time:([0-9.]+)", r.stderr)]
    names = sorted(f for f in os.listdir(out_dir) if f.startswith("tmp_"))
    out = []
    for n, ts in zip(names, times):
        new = f"f_{ts:09.3f}.jpg"
        os.replace(os.path.join(out_dir, n), os.path.join(out_dir, new))
        out.append((ts, os.path.join(out_dir, new)))
    return out


def contact_sheets(frames, out_prefix, cols=4, thumb_w=360, per_sheet=16):
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        print("Pillow not installed: skipping contact sheets (frames are still usable).",
              file=sys.stderr)
        return []
    sheets = []
    frames = sorted(frames)
    for s in range(0, len(frames), per_sheet):
        chunk = frames[s:s + per_sheet]
        thumbs = []
        for ts, p in chunk:
            im = Image.open(p).convert("RGB")
            h = int(im.height * thumb_w / im.width)
            im = im.resize((thumb_w, h))
            d = ImageDraw.Draw(im)
            label = f"{ts:7.3f}s"
            d.rectangle([0, 0, 86, 18], fill=(0, 0, 0))
            d.text((4, 3), label, fill=(255, 255, 0))
            thumbs.append(im)
        rows = (len(thumbs) + cols - 1) // cols
        th = max(t.height for t in thumbs)
        sheet = Image.new("RGB", (cols * thumb_w, rows * th), (20, 20, 20))
        for i, t in enumerate(thumbs):
            sheet.paste(t, ((i % cols) * thumb_w, (i // cols) * th))
        name = f"{out_prefix}_{s // per_sheet + 1:02d}.jpg"
        sheet.save(name, quality=85)
        sheets.append(name)
    return sheets


def parse_window(w):
    a, b = w.split(":")
    a, b = float(a), float(b)
    if b <= a:
        raise argparse.ArgumentTypeError(f"window {w}: end must be after start")
    return a, b


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video")
    ap.add_argument("--out", default="frames")
    ap.add_argument("--uniform-fps", type=float, default=2.0, help="evenly sampled frames per second")
    ap.add_argument("--no-scenes", action="store_true", help="skip scene-change extraction")
    ap.add_argument("--scene-threshold", type=float, default=0.3)
    ap.add_argument("--window", action="append", type=parse_window, default=[],
                    help="start:end seconds to sample densely (repeatable)")
    ap.add_argument("--window-fps", type=float, default=20.0)
    ap.add_argument("--width", type=int, default=960, help="max frame width in pixels")
    ap.add_argument("--max-uniform", type=int, default=120, help="cap on uniform frames")
    args = ap.parse_args()

    need_ffmpeg()
    if not os.path.isfile(args.video):
        print(f"ERROR: file not found: {args.video}", file=sys.stderr)
        sys.exit(1)
    os.makedirs(args.out, exist_ok=True)
    meta = probe(args.video)

    uniform_fps = args.uniform_fps
    if meta["duration"] * uniform_fps > args.max_uniform:
        uniform_fps = max(0.1, args.max_uniform / meta["duration"])
    uniform = extract_fps(args.video, os.path.join(args.out, "uniform"), uniform_fps, scale=args.width)
    result = {"video": os.path.abspath(args.video), **meta,
              "uniform_fps_used": round(uniform_fps, 3), "uniform_frames": len(uniform),
              "note": "Timing precision is limited by sampling rate: uniform ~ "
                      f"{1 / uniform_fps:.2f}s, windows ~ {1 / args.window_fps:.3f}s."}
    all_frames = list(uniform)

    if not args.no_scenes:
        scenes = extract_scenes(args.video, os.path.join(args.out, "scenes"),
                                args.scene_threshold, scale=args.width)
        result["scene_change_frames"] = [round(t, 3) for t, _ in scenes]
        all_frames += scenes

    result["windows"] = []
    for a, b in args.window:
        a = max(0.0, a)
        b = min(meta["duration"], b)
        d = os.path.join(args.out, f"window_{a:g}_{b:g}")
        frames = extract_fps(args.video, d, args.window_fps, start=a, end=b, scale=args.width)
        result["windows"].append({"start": a, "end": b, "frames": len(frames), "dir": d})
        sheets = contact_sheets(frames, os.path.join(args.out, f"contact_window_{a:g}_{b:g}"))
        result["windows"][-1]["contact_sheets"] = sheets

    result["contact_sheets"] = contact_sheets(
        sorted({(round(t, 3), p) for t, p in uniform + (scenes if not args.no_scenes else [])}),
        os.path.join(args.out, "contact_overview"))

    with open(os.path.join(args.out, "meta.json"), "w") as f:
        json.dump(result, f, indent=2)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

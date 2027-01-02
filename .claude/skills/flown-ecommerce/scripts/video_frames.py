#!/usr/bin/env python3
"""Turn a video into contact sheets so a creative can be looked at. Needs ffmpeg."""
import argparse
import json
import pathlib
import shutil
import subprocess
import sys


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"{cmd[0]} failed: {r.stderr.strip()[-400:]}")
    return r.stdout


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("video")
    p.add_argument("--out", required=True, help="output folder")
    a = p.parse_args()
    for tool in ("ffmpeg", "ffprobe"):
        if not shutil.which(tool):
            sys.exit(f"{tool} is not installed.")
    src = pathlib.Path(a.video).resolve()
    if not src.is_file():
        sys.exit(f"File not found: {src}")
    info = json.loads(run(["ffprobe", "-v", "error", "-show_format", "-show_streams",
                           "-of", "json", str(src)]))
    vid = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    if not vid:
        sys.exit("No video track in this file.")
    dur = float(info["format"].get("duration", 0))
    if dur <= 0:
        sys.exit("Could not read the duration.")
    w, h = vid["width"], vid["height"]
    rot = next((abs(int(d["rotation"])) for d in vid.get("side_data_list", []) if "rotation" in d), 0)
    if rot % 180 == 90:
        w, h = h, w
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)

    def sheet(name, fps, cols, rows, limit=None):
        cmd = ["ffmpeg", "-v", "error", "-y"]
        if limit:
            cmd += ["-t", str(limit)]
        cmd += ["-i", str(src), "-vf", f"fps={fps},scale=270:-2,tile={cols}x{rows}:padding=6",
                "-frames:v", "1", str(out / name)]
        run(cmd)
        return out / name

    hook = sheet("hook_0-3s.jpg", 2, 3, 2, min(dur, 3))
    full = sheet("full.jpg", f"{12 / dur:.6f}", 4, 3)
    audio = any(s["codec_type"] == "audio" for s in info["streams"])
    print(f"Size {w}x{h} ({'vertical' if h > w else 'square' if h == w else 'horizontal'}), "
          f"{dur:.1f} s, sound: {'yes' if audio else 'NO'}")
    print(f"First 3 seconds, one frame each 0.5 s: {hook}")
    print(f"Whole video, one frame each {dur / 12:.1f} s: {full}")
    print("Read left to right, top to bottom. Speech is not analysed.")


if __name__ == "__main__":
    main()

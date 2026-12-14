#!/usr/bin/env python3
"""Make the site's video files from Sunil's finished edits.

For every item: <id>-prev.mp4 (6 s silent loop for the cards), <id>.jpg (poster),
and <id>.mp4 (720p full version with sound for the player).
Hardware encoder only (Mac stays light); one ffmpeg at a time; existing outputs are skipped.
Run: python3 tools/build_media.py      (from the portfolio-site folder)
"""
import os, subprocess, sys

HOME = os.path.expanduser("~")
SRC = f"{HOME}/Movies/finished-edits"  # one finished edit per id
OUT = os.path.join(os.path.dirname(__file__), "..", "media", "w")

# id, source, preview start (s), full? (False = preview + poster only)
ITEMS = [
    # 02 talking heads
    ("th-1", f"{SRC}/th-1.mp4", 6, True),
    ("th-2", f"{SRC}/th-2.mp4", 5, True),
    ("th-3", f"{SRC}/th-3.mp4", 4, True),
    ("th-4", f"{SRC}/th-4.mp4", 8, True),
    ("th-5", f"{SRC}/th-5.mp4", 5, True),
    ("th-6", f"{SRC}/th-6.mp4", 3, True),
    # 03 brand & real estate ads
    ("ad-1", f"{SRC}/ad-1.mp4", 4, True),
    ("ad-5", f"{SRC}/ad-5.mp4", 4, True),
    ("ad-3", f"{SRC}/ad-3.mp4", 3, True),
    ("ad-2", f"{SRC}/ad-2.mp4", 6, True),
    ("ad-4", f"{SRC}/ad-4.mp4", 2, True),
    # 05 story films
    ("sf-2", f"{SRC}/sf-2.mp4", 10, True),
    ("sf-1", f"{SRC}/sf-1.mp4", 12, True),
    ("sf-3", f"{SRC}/sf-3.mp4", 14, True),
    # 04 travel (loops only)
    ("tr-hills1", f"{SRC}/tr-hills1.mp4", 4, False),
    ("tr-hills2", f"{SRC}/tr-hills2.mp4", 1, False),
    ("tr-hills3", f"{SRC}/tr-hills3.mp4", 1, False),
    ("tr-beach", f"{SRC}/tr-beach.mp4", 4, False),
    ("tr-night", f"{SRC}/tr-night.mp4", 4, False),
]


def probe(src):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                          "stream=width,height:format=duration", "-of", "default=nw=1", src],
                         capture_output=True, text=True, check=True).stdout
    d = dict(l.split("=", 1) for l in out.split() if "=" in l)
    return int(d["width"]), int(d["height"]), float(d["duration"])


def ff(args):
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *args], check=True)


def build(i, src, start, full):
    w, h, dur = probe(src)
    tall = h > w
    start = min(start, max(0, dur - 6.5))
    # 9:16 cards at 540x960, 16:9 at 1280x720
    pv = "scale=540:960:force_original_aspect_ratio=increase,crop=540:960" if tall else "scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720"
    fl = "scale=720:1280:force_original_aspect_ratio=decrease" if tall else "scale=1280:720:force_original_aspect_ratio=decrease"
    p = lambda suf: os.path.join(OUT, i + suf)
    if not os.path.exists(p("-prev.mp4")):
        ff(["-ss", str(start), "-t", "6", "-i", src, "-an", "-vf", pv + ",fps=30", "-c:v", "h264_videotoolbox",
            "-b:v", "2M" if tall else "3M", "-movflags", "+faststart", p("-prev.mp4")])
    if not os.path.exists(p(".jpg")):
        ff(["-ss", str(start + 2), "-i", src, "-frames:v", "1", "-vf", pv, "-q:v", "4", p(".jpg")])
    if full and not os.path.exists(p(".mp4")):
        ff(["-i", src, "-vf", fl + ",fps=30", "-c:v", "h264_videotoolbox", "-b:v", "2.5M", "-c:a", "aac", "-b:a", "128k",
            "-movflags", "+faststart", p(".mp4")])
    print(f"ok {i} ({'9:16' if tall else '16:9'}, {dur:.0f}s)", flush=True)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    only = set(sys.argv[1:])
    for it in ITEMS:
        if only and it[0] not in only:
            continue
        try:
            build(*it)
        except Exception as e:  # keep going: one missing source must not stop the rest
            print(f"FAIL {it[0]}: {e}", flush=True)

#!/usr/bin/env python3
"""Summarise a set of clips: order, length, sound, and a strip of stills for each.

Usage: clip_overview.py OUT_DIR CLIP [CLIP ...]     (needs ffmpeg)
"""
import json
import pathlib
import subprocess
import sys
import tempfile

STILLS = 6
FIT = "scale=240:426:force_original_aspect_ratio=decrease,pad=240:426:(ow-iw)/2:(oh-ih)/2,setsar=1"

if len(sys.argv) < 3:
    sys.exit(__doc__)
out = pathlib.Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)

clips = []
for name in sys.argv[2:]:
    path = pathlib.Path(name).resolve()
    probe = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries",
         "stream=codec_type:format=duration:format_tags=creation_time", "-of", "json", str(path)],
        capture_output=True, text=True)
    info = json.loads(probe.stdout or "{}")
    kinds = {s.get("codec_type") for s in info.get("streams", [])}
    length = float(info.get("format", {}).get("duration", 0) or 0)
    if "video" not in kinds or length <= 0:
        print(f"SKIPPED {path.name}: not a readable video")
        continue
    taken = info["format"].get("tags", {}).get("creation_time")
    clips.append((path, length, "audio" in kinds, taken))

if clips and all(c[3] for c in clips):
    clips.sort(key=lambda c: c[3])
    print("Order: by recorded time. Check with the user; editing or sharing apps can reset it.")
else:
    print("Order: as given, because some clips have no recorded time.")

total = 0.0
for n, (path, length, sound, taken) in enumerate(clips, 1):
    sheet = out / f"{n:02d}_{path.stem}.png"
    with tempfile.TemporaryDirectory() as tmp:
        for i in range(STILLS):
            at = length * (i + 0.5) / STILLS
            subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{at:.3f}", "-i", str(path),
                            "-frames:v", "1", "-vf", FIT, f"{tmp}/{i}.png"], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{tmp}/%d.png",
                        "-vf", f"tile={STILLS}x1:padding=4", "-frames:v", "1", "-update", "1", str(sheet)],
                       check=True)
    print(f"{n:02d}  {path.name}  {length:.1f}s  sound: {'yes' if sound else 'no'}"
          f"  recorded: {taken or 'unknown'}  stills: {sheet}")
    total += length
print(f"{len(clips)} clips, {total:.1f}s in total")

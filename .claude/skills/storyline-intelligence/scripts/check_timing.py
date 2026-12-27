#!/usr/bin/env python3
"""Check that each voiceover line fits its time slot.

Usage: check_timing.py SCRIPT.md [words_per_second]
Reads Markdown tables that have "Time" and "Voiceover" columns.
Times look like 0-7s, 12.5-18s or 0:58-1:06. Text in (brackets) or [brackets] is not counted.
"""
import re
import sys

if len(sys.argv) < 2:
    sys.exit(__doc__)
pace = float(sys.argv[2]) if len(sys.argv) > 2 else 2.3


def seconds(text):
    value = 0.0
    for part in text.split(":"):
        value = value * 60 + float(part)
    return value


columns, found, problems = None, 0, 0
for line in open(sys.argv[1], encoding="utf-8"):
    if not line.strip().startswith("|"):
        columns = None
        continue
    cells = [re.sub(r"\*\*|<br\s*/?>", " ", c).strip() for c in line.strip().strip("|").split("|")]
    lowered = [c.lower() for c in cells]
    if "time" in lowered and "voiceover" in lowered:
        columns = (lowered.index("time"), lowered.index("voiceover"))
        continue
    if columns is None or set("".join(cells)) <= set("-: ") or len(cells) <= max(columns):
        continue
    slot, spoken = cells[columns[0]], cells[columns[1]]
    times = re.findall(r"\d+(?::\d+)*(?:\.\d+)?", slot)
    if len(times) != 2 or seconds(times[1]) <= seconds(times[0]):
        print(f"UNREADABLE TIME  {slot}")
        problems += 1
        continue
    found += 1
    room = seconds(times[1]) - seconds(times[0])
    words = len(re.findall(r"[\w’'-]*\w[\w’'-]*", re.sub(r"\([^)]*\)|\[[^\]]*\]", " ", spoken)))
    need = words / pace
    status = "no voiceover" if not words else "TOO LONG" if need > room + 0.3 else "ok"
    problems += status == "TOO LONG"
    extra = f", cut about {words - int(room * pace)} words" if status == "TOO LONG" else ""
    print(f"{status:<13}{slot:<14}{words:>3} words, needs {need:.1f}s of {room:.1f}s{extra}")
if not found:
    sys.exit("No table rows with Time and Voiceover columns found.")
print(f"{found} rows checked, {problems} to fix (at {pace} words per second)")
sys.exit(1 if problems else 0)

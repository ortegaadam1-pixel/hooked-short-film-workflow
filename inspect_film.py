"""Offline export inspection and playback record. Never grants approval."""
import argparse
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path
import subprocess

MODES = ("narrated", "dialogue", "visual", "silent")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def ratio_of(value):
    a, b = map(int, value.split(":"))
    require(a > 0 and b > 0, "Use a positive W:H ratio")
    return Fraction(a, b)


def measure(info, mode, ratio):
    require(mode in MODES, "Choose a supported sound mode")
    streams = [s for s in info["streams"] if not s.get("disposition", {}).get("attached_pic")]
    video = next((s for s in streams if s["codec_type"] == "video"), None)
    audio = [s for s in streams if s["codec_type"] == "audio"]
    require(video is not None, "Missing moving picture")
    require(bool(audio) == (mode != "silent"), "Audio streams disagree with the selected mode")
    fmt = info["format"]
    origin = Fraction(fmt.get("start_time", "0"))
    duration = Fraction(fmt["duration"])
    require(duration > 0, "Missing duration")
    for stream in streams:
        lengths = []
        if stream.get("duration_ts") not in (None, "N/A"):
            lengths.append(int(stream["duration_ts"]) * Fraction(stream["time_base"]))
        if stream.get("duration") not in (None, "N/A"):
            lengths.append(Fraction(stream["duration"]))
        if lengths:
            offset = Fraction(stream.get("start_time", str(origin))) - origin
            duration = max(duration, max(lengths) + max(0, offset))
    require(duration < 60, "Trim the full export below 60.000 seconds")
    sar = video.get("sample_aspect_ratio")
    display = Fraction(video["width"], video["height"])
    if sar not in (None, "N/A", "0:1"):
        display *= ratio_of(sar)
    rotation = next((s["rotation"] for s in video.get("side_data_list", []) if "rotation" in s),
                    video.get("tags", {}).get("rotate", 0))
    angle = Fraction(rotation)
    require(angle % 90 == 0, "Inspect nonstandard rotation manually")
    if angle % 180:
        display = 1 / display
    require(display == ratio_of(ratio), "Wrong display ratio")
    return dict(duration_ms=math.ceil(duration * 1000), seconds_exact=str(duration),
                headroom_seconds=float(60-duration), display_ratio=str(display),
                video_index=video["index"], audio_streams=len(audio))


def inspect(movie, mode, ratio):
    source = str(movie.resolve())
    info = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_streams",
            "-show_format", "-of", "json", source]))
    result = measure(info, mode, ratio)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-i", source,
                    "-map", "0:"+str(result["video_index"]), "-map", "0:a?", "-f", "null", "-"],
                   check=True)
    h = hashlib.sha256()
    with movie.open("rb") as f:
        for block in iter(lambda: f.read(1024*1024), b""):
            h.update(block)
    return dict(result, sha256=h.hexdigest(), mode=mode, requested_ratio=ratio)


def passes(mode):
    return ["picture", "combined"] + ([] if mode == "silent" else ["sound"])


def validate(data, actual):
    require(data["technical"] == actual, "Export or technical record changed")
    require(data["open_issues"] == [], "Review unresolved issues")
    notes = set()
    for name in passes(actual["mode"]):
        item = data["passes"][name]
        note = " ".join(item["observations"].lower().split())
        require(item["status"] == "complete" and item["method"].strip() and note
                and note not in notes, "Incomplete or duplicated findings for "+name)
        notes.add(note)
        end = 0
        for a,b in sorted(item["intervals_ms"]):
            require(type(a) is int and type(b) is int and 0 <= a <= end and a < b <= actual["duration_ms"],
                    "Gap or invalid interval in "+name)
            end = max(b,end)
        require(end == actual["duration_ms"], "Incomplete playback coverage for "+name)


def run(action, movie, record, mode=None, ratio=None):
    if action == "start":
        require(mode in MODES, "Choose --mode for this film")
        actual = inspect(movie, mode, ratio or "9:16")
        entries = {k:dict(status="pending", method="", observations="", intervals_ms=[])
                   for k in passes(mode)}
        with record.open("x", encoding="utf8") as f:
            json.dump(dict(technical=actual, passes=entries, open_issues=[]),f,indent=2)
        print("Record created. Playback pending.",actual)
    else:
        data = json.loads(record.read_text(encoding="utf8"))
        tech = data["technical"]
        validate(data, inspect(movie, mode or tech["mode"], ratio or tech["requested_ratio"]))
        print("Record complete. Playback and creative approval require independent review.")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("action", choices=["start","check"])
    cli.add_argument("movie", type=Path)
    cli.add_argument("record", type=Path)
    cli.add_argument("--mode",choices=MODES)
    cli.add_argument("--ratio")
    try:
        run(**vars(cli.parse_args()))
    except (ValueError, TypeError, KeyError, OSError, ArithmeticError, subprocess.CalledProcessError) as error:
        cli.exit(1, f"Review incomplete: {error}\n")

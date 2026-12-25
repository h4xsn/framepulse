"""Compare positive per-frame durations recorded in milliseconds."""
import argparse
import csv
import json
import math
from statistics import fmean


def read_frames(path):
    with open(path, encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream)
        column = next((key for key in rows.fieldnames or []
                       if key.strip().lower() in {"frame_ms", "msbetweenpresents"}), None)
        if column is None:
            raise ValueError("Expected frame_ms or MsBetweenPresents column")
        for row in rows:
            try:
                ms = float(row[column])
                if not math.isfinite(ms) or ms <= 0:
                    raise ValueError
            except (TypeError, ValueError):
                raise ValueError(f"{path}, line {rows.line_num} has invalid duration") from None
            yield ms


def summarize(frames, target=60):
    times = sorted(frames)
    count = len(times)
    if not count or target <= 0:
        raise ValueError("Provide at least one frame and a positive target")
    slow = times[-math.ceil(count / 100):]
    return {
        "frames": count,
        "average_fps": round(1000 / fmean(times), 2),
        "one_percent_low_fps": round(1000 / fmean(slow), 2),
        "p99_ms": times[math.ceil(count * 0.99) - 1],
        "over_budget_pct": round(100 * sum(t > 1000 / target for t in times) / count, 2),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("captures", nargs="+")
    parser.add_argument("--target", type=int, default=60)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    try:
        reports = {path: summarize(read_frames(path), args.target) for path in args.captures}
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
    if args.json:
        print(json.dumps(dict(target=args.target, captures=reports), indent=2))
        return
    print(f"{'Capture':24} {'Frames':>8} {'Avg FPS':>9} {'1% low':>9} {'P99 ms':>9} {'Over %':>9}")
    for path, report in reports.items():
        print(f"{path:24} {report['frames']:8}", *(f"{v:9.2f}" for v in list(report.values())[1:]))


if __name__ == "__main__":
    main()

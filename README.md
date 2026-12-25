# FramePulse

A Python 3.10+ command-line tool for comparing frame pacing across game captures. Uses only the standard library.

## Try it

~~~sh
python framepulse.py baseline.csv tuned.csv --target 60
python framepulse.py baseline.csv --target 120 --json
python -m unittest
~~~

The included 300-frame samples are synthetic. Their averages differ by about 3 FPS, but the slowest 1% improve from 16.26 to 34.99 FPS. This illustrates why a similar average can hide uneven frame pacing.

## Bring your own capture

Supply one CSV per run with a header named `frame_ms` or `MsBetweenPresents`. Each row must contain a finite, positive frame duration in milliseconds. Use one process per file and compare similar scenes and durations.

| Column | Calculation |
| --- | --- |
| Avg FPS | 1000 divided by mean duration |
| 1% low | 1000 divided by mean duration of the slowest 1%, rounded up to a whole frame count |
| P99 ms | 99th percentile using nearest rank |
| Over % | Percentage of frames taking longer than 1000 / target FPS milliseconds |

The CLI analyzes existing data. It does not record gameplay or change system settings.

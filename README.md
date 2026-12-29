# Formula Kite Wind

A lightweight command-line tool for analyzing session wind observations.

## Run

Python 3.10+; no external dependencies.

```bash
python wind.py examples/synthetic.csv
python -m unittest -v
```

CSV columns: `speed_kt` (knots), `direction_deg` (meteorological wind-from direction, 0° = north), optional `gust_kt` (knots; defaults to observed speed if omitted). Additional columns are ignored.

Outputs include mean speed, max gust, circular mean direction and directional consistency (resultant length, 0–1). Calm samples are excluded from direction averaging; an undefined circular mean returns null.

## Sample data

The example CSV is synthetic, not race telemetry. This prototype uses equally weighted observations; it does not forecast wind or adjust for irregular sampling intervals.

## Roadmap

Forecast comparison, time-series plots, sensor calibration and field validation.

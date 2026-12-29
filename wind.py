"""Summarize CSV wind observations (knots and meteorological degrees)."""
import argparse
import csv
import json
import math
from statistics import mean

def summarize(rows):
    speeds, gusts, directions = [], [], []
    for row in rows:
        speed = float(row["speed_kt"])
        direction = float(row["direction_deg"])
        gust = float(row["gust_kt"]) if row.get("gust_kt") else speed
        if not all(map(math.isfinite, (speed, direction, gust))) or speed < 0 or gust < speed or not 0 <= direction <= 360:
            raise ValueError("Require finite speed >= 0, gust >= speed and direction in [0,360].")
        speeds.append(speed)
        gusts.append(gust)
        if speed > 0:
            directions.append(math.radians(direction))
    if not speeds:
        raise ValueError("No observations")
    x = mean(math.cos(d) for d in directions) if directions else 0
    y = mean(math.sin(d) for d in directions) if directions else 0
    strength = math.hypot(x, y)
    return {"samples": len(speeds), "mean_speed_kt": round(mean(speeds), 3),
            "max_gust_kt": round(max(gusts), 3),
            "mean_direction_deg": round(math.degrees(math.atan2(y, x)) % 360, 3) % 360 if strength > 1e-10 else None,
            "direction_resultant": round(strength, 3)}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv_file")
    args = p.parse_args()
    try:
        with open(args.csv_file, newline="", encoding="utf-8-sig") as f:
            print(json.dumps(summarize(csv.DictReader(f)), indent=2))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        p.error(str(exc))

if __name__ == "__main__":
    main()

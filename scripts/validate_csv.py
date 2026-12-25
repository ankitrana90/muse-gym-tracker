#!/usr/bin/env python3
"""Validate exercise.csv so a bad edit cannot break the dashboard."""
import csv
import datetime
import sys

EXPECTED = ["exercise", "date", "category", "weight lbs", "reps",
            "distance_meter", "incline", "time_seconds"]


def main(path="exercise.csv"):
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != EXPECTED:
            print(f"Bad header: {reader.fieldnames}\nExpected: {EXPECTED}")
            return 1
        rows = list(reader)

    problems = []
    for i, r in enumerate(rows, start=2):
        if not r["exercise"].strip() or not r["category"].strip():
            problems.append(f"Row {i}: exercise and category are required")
        try:
            datetime.datetime.strptime(r["date"].strip(), "%d-%m-%Y")
        except ValueError:
            problems.append(f"Row {i}: date must be DD-MM-YYYY, got {r['date']!r}")
        for col in ("weight lbs", "reps", "distance_meter", "incline", "time_seconds"):
            value = r[col].strip()
            if value:
                try:
                    float(value)
                except ValueError:
                    problems.append(f"Row {i}: {col} must be numeric or blank, got {value!r}")

    if problems:
        print("\n".join(problems[:50]))
        if len(problems) > 50:
            print(f"...and {len(problems) - 50} more")
        return 1
    print(f"exercise.csv OK: {len(rows)} rows")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "exercise.csv"))

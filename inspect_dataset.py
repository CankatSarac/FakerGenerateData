"""Summarise a CSV dataset without installing any additional packages.

Examples:
    python inspect_dataset.py employee_records.csv
    python inspect_dataset.py car_park.csv --preview 3
"""

import argparse
import csv
import json
from pathlib import Path


def inspect_csv(path, preview_rows=0):
    """Return the schema, data row count, missing cells and optional preview."""
    with Path(path).open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.reader(handle)
        columns = next(reader, None)
        if not columns or any(not name.strip() for name in columns):
            raise ValueError("CSV must have a header with non-empty column names.")
        if len(set(columns)) != len(columns):
            raise ValueError("CSV must have unique column names.")

        missing = dict.fromkeys(columns, 0)
        preview = []
        row_count = 0
        for line_num, row in enumerate(reader, start=2):
            if len(row) != len(columns):
                raise ValueError(f"Record {line_num}: expected {len(columns)} fields, got {len(row)}.")
            row_count += 1
            for name, value in zip(columns, row):
                if not value.strip():
                    missing[name] += 1
            if len(preview) < preview_rows:
                preview.append(dict(zip(columns, row)))

    return {
        "rows": row_count,
        "columns": columns,
        "missing_cells": missing,
        "preview": preview,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path, help="Path to a UTF-8 CSV file")
    parser.add_argument("--preview", type=int, default=0, metavar="N",
                        help="Include the first N rows (default: 0)")
    args = parser.parse_args()
    if args.preview < 0:
        parser.error("--preview must be non-negative")
    try:
        result = inspect_csv(args.csv_path, args.preview)
    except (OSError, UnicodeError, ValueError, csv.Error) as exc:
        parser.exit(1, f"Error: {exc}\n")
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

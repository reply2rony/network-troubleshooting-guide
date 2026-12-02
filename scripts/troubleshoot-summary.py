#!/usr/bin/env python3
"""Starter learning template: summarise a network troubleshooting guide CSV.

Usage:
    python3 scripts/troubleshoot-summary.py network-troubleshooting-guide.csv
    python3 scripts/troubleshoot-summary.py network-troubleshooting-guide.csv --as-of 2026-12-02

Reads a CSV with columns: step_id, step, layer, priority,
status, owner, due_date, note. Status must be one of: Done,
In progress, Not started, Not applicable. Priority must be one
of: High, Medium, Low. Prints the total steps, the counts by
status and by layer, the completion percentage, the steps that
are overdue, the steps due within 14 and 30 days of the
reference date, and the high-priority steps that are not done
yet. Sample data only; it is not a production tool. Always
verify the checks against the real network before trusting
the list.
"""
import argparse
import csv
import datetime
import sys
from collections import defaultdict

VALID_STATUSES = ("Done", "In progress", "Not started", "Not applicable")
VALID_PRIORITIES = ("High", "Medium", "Low")


def parse_date(text, line_no):
    try:
        return datetime.date.fromisoformat(text.strip())
    except ValueError:
        print(f"Line {line_no}: due_date '{text}' is not a YYYY-MM-DD date.")
        raise SystemExit(1)


def load_rows(path):
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        required = {"step_id", "step", "layer", "priority",
                    "status", "owner", "due_date"}
        if reader.fieldnames is None or not required.issubset(reader.fieldnames):
            print(f"CSV must have columns: {', '.join(sorted(required))}")
            raise SystemExit(1)
        seen_ids = set()
        for line_no, row in enumerate(reader, start=2):
            step_id = row["step_id"].strip()
            if not step_id:
                print(f"Line {line_no}: step_id must not be empty.")
                raise SystemExit(1)
            if step_id in seen_ids:
                print(f"Line {line_no}: step_id '{step_id}' is duplicated.")
                raise SystemExit(1)
            seen_ids.add(step_id)
            status = row["status"].strip()
            if status not in VALID_STATUSES:
                print(f"Line {line_no}: status '{status}' is not one of "
                      f"{', '.join(VALID_STATUSES)}.")
                raise SystemExit(1)
            priority = row["priority"].strip()
            if priority not in VALID_PRIORITIES:
                print(f"Line {line_no}: priority '{priority}' is not one of "
                      f"{', '.join(VALID_PRIORITIES)}.")
                raise SystemExit(1)
            rows.append({
                "step_id": step_id,
                "step": row["step"].strip(),
                "layer": row["layer"].strip(),
                "priority": priority,
                "status": status,
                "owner": row["owner"].strip(),
                "due_date": parse_date(row["due_date"], line_no),
            })
    return rows


def print_counts(title, groups):
    print(title)
    for name in sorted(groups, key=lambda k: groups[k], reverse=True):
        print(f"  {name:<15} {groups[name]}")
    print()


def main():
    ap = argparse.ArgumentParser(
        description="Summarise a network troubleshooting guide CSV.")
    ap.add_argument("csv_file", help="path to the CSV file to summarise")
    ap.add_argument("--as-of", default=None,
                    help="reference date YYYY-MM-DD (default: today)")
    args = ap.parse_args()

    if args.as_of:
        try:
            ref = datetime.date.fromisoformat(args.as_of)
        except ValueError:
            print(f"--as-of '{args.as_of}' is not a YYYY-MM-DD date.")
            raise SystemExit(1)
    else:
        ref = datetime.date.today()

    try:
        rows = load_rows(args.csv_file)
    except FileNotFoundError:
        print(f"File not found: {args.csv_file}")
        raise SystemExit(1)

    if not rows:
        print("No data rows found in the CSV.")
        raise SystemExit(1)

    total = len(rows)
    by_status = defaultdict(int)
    by_layer = defaultdict(int)
    for row in rows:
        by_status[row["status"]] += 1
        by_layer[row["layer"]] += 1

    done = by_status.get("Done", 0)
    applicable = total - by_status.get("Not applicable", 0)
    pct = round(100 * done / applicable) if applicable else 0

    print(f"Reference date: {ref.isoformat()}")
    print(f"Steps: {total}")
    print(f"Done: {done} of {applicable} applicable steps ({pct}%)")
    print()
    print_counts("By status:", by_status)
    print_counts("By layer:", by_layer)

    overdue = [r for r in rows
               if r["status"] != "Done"
               and r["status"] != "Not applicable"
               and r["due_date"] < ref]
    print("Overdue (not done and past the due date):")
    if overdue:
        for row in sorted(overdue, key=lambda r: r["due_date"]):
            print(f"  {row['step_id']} - {row['step']} "
                  f"(was due {row['due_date'].isoformat()}) "
                  f"[{row['status']}]")
    else:
        print("  None.")
    print()

    for window in (14, 30):
        upcoming = [r for r in rows
                    if r["status"] != "Done"
                    and r["status"] != "Not applicable"
                    and 0 <= (r["due_date"] - ref).days <= window]
        print(f"Due within {window} days:")
        if upcoming:
            for row in sorted(upcoming, key=lambda r: r["due_date"]):
                days = (row["due_date"] - ref).days
                print(f"  {row['step_id']} - {row['step']} - "
                      f"{row['due_date'].isoformat()} "
                      f"(in {days} days) [{row['priority']}]")
        else:
            print("  None.")
        print()

    high_open = [r for r in rows
                 if r["priority"] == "High" and r["status"] != "Done"
                 and r["status"] != "Not applicable"]
    print("High priority and not done yet:")
    if high_open:
        for row in sorted(high_open, key=lambda r: r["due_date"]):
            print(f"  {row['step_id']} - {row['step']} - "
                  f"due {row['due_date'].isoformat()} [{row['status']}]")
    else:
        print("  None.")
    print()
    print("Check before using: open the network and confirm")
    print("each step yourself. A tick in a checklist is not proof")
    print("the fault is fixed.")


if __name__ == "__main__":
    main()

"""Reconcile expected meter records, photo evidence and approvals using CSV."""
import argparse
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

KEY = ("month", "site_id", "meter_id")
HERE = Path(__file__).resolve().parent


def read_csv(path, required):
    with path.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        missing = set(required) - set(reader.fieldnames or ())
        if missing:
            raise ValueError(f"{path.name}: missing columns {sorted(missing)}")
        rows = []
        for line, row in enumerate(reader, 2):
            clean = {k: (row.get(k) or "").strip() for k in required}
            if any(not clean[k] for k in KEY):
                raise ValueError(f"{path.name}:{line}: blank key component")
            rows.append(clean)
        return rows


def key(row):
    return tuple(row[k] for k in KEY)


def group(rows):
    grouped = defaultdict(list)
    for row in rows:
        grouped[key(row)].append(row)
    return grouped


def reconcile(expected, evidence, approvals):
    """Return one row per expected key, plus exceptions and summary counts."""
    exp, ev, ap = map(group, (expected, evidence, approvals))
    detail, exceptions = [], []

    def issue(k, kind, count):
        exceptions.append(dict(zip(KEY, k), issue=kind, record_count=count))

    for k, rows in sorted(exp.items()):
        if len(rows) > 1:
            issue(k, "Duplicate expected key", len(rows))
        photos = ev.get(k, [])
        decisions = ap.get(k, [])
        if not photos:
            photo = "Missing"
            issue(k, "Missing evidence", 0)
        elif len(photos) > 1:
            photo = "Review"
            issue(k, "Duplicate evidence", len(photos))
        elif photos[0]["verification_status"].lower() == "verified" and photos[0]["evidence_id"]:
            photo = "Verified"
        else:
            photo = "Review"
            issue(k, "Unverified or incomplete evidence", 1)

        if not decisions:
            approval = "Pending"
        elif len(decisions) > 1:
            approval = "Review"
            issue(k, "Duplicate approval", len(decisions))
        else:
            status = decisions[0]["approval_status"].lower()
            if status in ("approved", "pending", "rejected"):
                approval = status.title()
            else:
                approval = "Review"
                issue(k, "Invalid approval status", 1)

        detail.append(dict(zip(KEY, k), area=rows[0]["area"] if len(rows) == 1 else "",
                           photo_status=photo, approval_status=approval))

    for label, records in (("Evidence", ev), ("Approval", ap)):
        for k, rows in sorted(records.items()):
            if k not in exp:
                issue(k, f"Unexpected {label.lower()} key", len(rows))

    photo_counts = Counter(row["photo_status"] for row in detail)
    approval_counts = Counter(row["approval_status"] for row in detail)
    count = len(detail)
    summary = {
        "expected_meters": count,
        "photo_status": {s: photo_counts[s] for s in ("Verified", "Missing", "Review")},
        "approval_status": {s: approval_counts[s] for s in ("Approved", "Pending", "Rejected", "Review")},
        "photo_verification_rate_pct": round(100 * photo_counts["Verified"] / count, 2) if count else None,
        "exception_rows": len(exceptions),
    }
    return detail, exceptions, summary


def write_csv(path, rows, fields):
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=HERE / "data")
    parser.add_argument("--output-dir", type=Path, default=HERE / "output")
    args = parser.parse_args()
    d = args.data_dir
    expected = read_csv(d / "expected.csv", (*KEY, "area"))
    evidence = read_csv(d / "evidence.csv", (*KEY, "evidence_id", "verification_status"))
    approvals = read_csv(d / "approvals.csv", (*KEY, "approval_status"))
    detail, exceptions, summary = reconcile(expected, evidence, approvals)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    write_csv(args.output_dir / "reconciliation.csv", detail, (*KEY, "area", "photo_status", "approval_status"))
    write_csv(args.output_dir / "exceptions.csv", exceptions, (*KEY, "issue", "record_count"))
    result = json.dumps(summary, indent=2)
    (args.output_dir / "summary.json").write_text(result + "\n", encoding="utf-8")
    print(result)


if __name__ == "__main__":
    main()

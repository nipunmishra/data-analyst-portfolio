import csv
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent

def report(data_dir=HERE / "data"):
    with sqlite3.connect(":memory:") as conn:
        conn.executescript("""
          CREATE TABLE sales(order_id TEXT PRIMARY KEY, order_date TEXT NOT NULL, region TEXT NOT NULL,
            product TEXT NOT NULL, units INTEGER NOT NULL CHECK(units>=0), revenue INTEGER NOT NULL CHECK(revenue>=0));
          CREATE TABLE targets(month TEXT NOT NULL, region TEXT NOT NULL,
            target INTEGER NOT NULL CHECK(target>=0), PRIMARY KEY(month,region));
        """)
        with (data_dir / "sales.csv").open(newline="") as f:
            conn.executemany("INSERT INTO sales VALUES (:order_id,:order_date,:region,:product,:units,:revenue)", csv.DictReader(f))
        with (data_dir / "targets.csv").open(newline="") as f:
            conn.executemany("INSERT INTO targets VALUES (:month,:region,:target)", csv.DictReader(f))
        cur = conn.execute((HERE / "kpis.sql").read_text())
        fields = [col[0] for col in cur.description]
        return fields, cur.fetchall()

def main():
    fields, rows = report()
    output = HERE / "output"
    output.mkdir(exist_ok=True)
    with (output / "monthly_region_kpis.csv").open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(fields)
        writer.writerows(rows)
    print(f"Generated {len(rows)} region-month KPI rows; revenue = {sum(r[2] for r in rows):,}")

if __name__ == "__main__":
    main()

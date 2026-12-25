import csv
from collections import defaultdict, Counter
from decimal import Decimal, InvalidOperation
from pathlib import Path

HERE = Path(__file__).resolve().parent

def load_records(path):
    records = defaultdict(list)
    with path.open(newline="") as f:
        for row in csv.DictReader(f):
            ref = row["reference"].strip()
            amount = Decimal(row["amount"])
            if not ref or not amount.is_finite() or amount != amount.quantize(Decimal(".01")):
                raise ValueError("Invalid reference or amount")
            records[ref].append(amount)
    return records

def reconcile(ledger, bank):
    rows = []
    for ref in sorted(ledger.keys() | bank.keys()):
        l, b = ledger.get(ref, []), bank.get(ref, [])
        la = l[0] if len(l)==1 else None
        ba = b[0] if len(b)==1 else None
        if len(l)>1 or len(b)>1:
            status = "Duplicate reference"
        elif not l:
            status = "Bank only"
        elif not b:
            status = "Ledger only"
        elif la == ba:
            status = "Matched"
        else:
            status = "Amount mismatch"
        rows.append({"reference":ref, "ledger_amount":la, "bank_amount":ba,
                     "difference":la-ba if la is not None and ba is not None else None,
                     "status":status})
    return rows

def main():
    rows = reconcile(load_records(HERE/"data/ledger.csv"), load_records(HERE/"data/bank.csv"))
    out = HERE/"output"
    out.mkdir(exist_ok=True)
    with (out/"reconciliation.csv").open("w", newline="") as f:
        fieldnames = ["reference","ledger_amount","bank_amount","difference","status"]
        writer = csv.DictWriter(f,fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print(dict(Counter(row["status"] for row in rows)))

if __name__=="__main__":
    main()

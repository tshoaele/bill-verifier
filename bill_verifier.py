#!/usr/bin/env python3
"""
Electricity Bill kWh Verification Tool
Usage:
  python bill_verifier.py --start 129843 --end 133050 --billed 3206.38
  python bill_verifier.py --start 983562 --end 999283 --billed 65782 27723.75 63643.25 --ct 10
  python bill_verifier.py --csv bills.csv
"""

import argparse
import csv
import sys

TOLERANCE = 2.0  # kWh

def verify(name, start, end, billed_units, ct_ratio=1.0):
    actual_raw = end - start
    actual = actual_raw * ct_ratio
    billed_total = sum(billed_units)
    diff = actual - billed_total
    passed = abs(diff) <= TOLERANCE
    return {
        "name": name,
        "start": start,
        "end": end,
        "raw_diff": actual_raw,
        "ct": ct_ratio,
        "actual_kwh": actual,
        "billed_kwh": billed_total,
        "diff": diff,
        "verdict": "✅ MATCH" if passed else "❌ NO MATCH",
    }

def print_result(r):
    print(f"\n=== {r['name']} ===")
    print(f"  Start:            {r['start']:,}")
    print(f"  End:              {r['end']:,}")
    print(f"  Raw diff:         {r['raw_diff']:,} kWh")
    if r['ct'] != 1.0:
        print(f"  CT multiplier:    ×{r['ct']}")
    print(f"  Actual kWh:       {r['actual_kwh']:,.2f}")
    print(f"  Billed kWh:       {r['billed_kwh']:,.2f}")
    print(f"  Difference:       {r['diff']:+,.2f} kWh")
    print(f"  Verdict:          {r['verdict']}")

def main():
    p = argparse.ArgumentParser(description="Verify electricity bill kWh vs meter readings")
    p.add_argument("--name", default="Bill", help="Site/bill name")
    p.add_argument("--start", type=float, help="Active Range start reading")
    p.add_argument("--end", type=float, help="Active Range end reading")
    p.add_argument("--billed", type=float, nargs="+",
                   help="Billed kWh unit(s). Multiple values are summed (TOU tariffs).")
    p.add_argument("--ct", type=float, default=1.0,
                   help="CT multiplier (default 1.0). Use 10 for ×10 incomers.")
    p.add_argument("--csv", help="CSV file with columns: name,start,end,billed,ct")
    args = p.parse_args()

    if args.csv:
        with open(args.csv) as f:
            reader = csv.DictReader(f)
            results = []
            for row in reader:
                billed = [float(x) for x in row["billed"].split(";")]
                ct = float(row.get("ct", 1.0))
                r = verify(row["name"], float(row["start"]), float(row["end"]), billed, ct)
                results.append(r)
                print_result(r)
            # summary
            print("\n=== SUMMARY ===")
            passed = sum(1 for r in results if "MATCH" in r["verdict"] and "NO" not in r["verdict"])
            print(f"  {passed}/{len(results)} passed")
    elif args.start is not None and args.end is not None and args.billed:
        r = verify(args.name, args.start, args.end, args.billed, args.ct)
        print_result(r)
    else:
        p.print_help()
        sys.exit(1)

if __name__ == "__main__":
    main()
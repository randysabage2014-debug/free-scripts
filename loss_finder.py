"""Which kind of trade is actually losing your money?

1. Export your trades to a CSV with two columns: type,pnl
   type = anything you like (stocks, options, crypto, scalps, "bored at 2am")
   pnl  = profit or loss in dollars, e.g. 12.50 or -40
2. Run:  python loss_finder.py trades.csv
   (no file? it runs on a made-up example)
Educational only. It reads a file. It never places a trade.
"""
import csv, sys
from collections import defaultdict

EXAMPLE = [("index funds", 4), ("index funds", -1), ("stocks", 12), ("stocks", -9),
           ("stocks", 7), ("stocks", -6), ("stocks", 5), ("stocks", -4),
           ("options", -60), ("options", -47)]

def load(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = [{(k or "").strip().lower(): (v or "").strip() for k, v in r.items() if k} for r in csv.DictReader(f)]
    if not rows or "type" not in rows[0] or "pnl" not in rows[0]:
        sys.exit("The file needs a header row with two columns: type,pnl")
    money = lambda s: -float(s.strip("()$ ").replace(",", "").replace("$", "")) if s.startswith("(") else float(s.replace("$", "").replace(",", ""))
    return [(r["type"].lower(), money(r["pnl"])) for r in rows if r["pnl"]]

def report(trades):
    count, lost, net = defaultdict(int), defaultdict(float), defaultdict(float)
    for kind, pnl in trades:
        count[kind] += 1
        net[kind] += pnl
        lost[kind] += max(0, -pnl)
    total = sum(lost.values())
    print(f"{'type':14}{'% of trades':>12}{'% of losses':>13}{'net $':>10}")
    for k in sorted(count, key=lambda k: -lost[k]):
        share = 100 * lost[k] / total if total else 0
        print(f"{k:14}{100*count[k]/len(trades):>11.0f}%{share:>12.0f}%{net[k]:>10.2f}")
    if total:
        worst = max(lost, key=lost.get)
        print(f"\nBiggest leak: {worst}. {100*count[worst]/len(trades):.0f}% of your trades, "
              f"{100*lost[worst]/total:.0f}% of the money you lost.")
    else:
        print("\nNo losing trades in this file.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("(made-up example trades)\n")
    report(load(sys.argv[1]) if len(sys.argv) > 1 else EXAMPLE)

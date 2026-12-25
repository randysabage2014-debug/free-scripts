"""StopLossBot lie detector: 4 ways a trading bot's results can fool you.

Run the demo (a cheating bot on a coin-flip market):   python lie_detector.py
Check your own bot:                                    python lie_detector.py mybot.csv

Your CSV needs two columns, one row per candle, oldest first:
    price      closing price of that candle
    position   what the bot was holding during that candle: 1 long, 0 nothing, -1 short
No installs needed. Nothing is sent anywhere.
"""
import csv, random, sys

FEE = 0.001        # cost each time you trade: 0.001 = 0.1%. Change it to yours.

def load(path):
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    return [float(r["price"]) for r in rows], [float(r["position"]) for r in rows]

def demo():
    rng, price = random.Random(42), [100.0]
    for _ in range(1000):
        price.append(price[-1] * (1 + rng.choice([-0.01, 0.01])))
    moves = [0] + [b - a for a, b in zip(price, price[1:])]
    return price, [0] + [1 if m > 0 else -1 for m in moves[1:]]   # cheats: knows each move first

def profit(moves, pos):
    return sum(m * p for m, p in zip(moves, pos))

def main():
    price, pos = load(sys.argv[1]) if len(sys.argv) > 1 else demo()
    if len(price) < 50:
        sys.exit("Need at least 50 rows to say anything useful.")
    moves = [0.0] + [b / a - 1 for a, b in zip(price, price[1:])]
    total = profit(moves, pos)
    print(f"{len(price)} candles. Claimed result before fees: {total:+.1%} (returns added up)\n")
    flag = lambda bad: "SUSPICIOUS" if bad else "looks ok  "

    late = profit(moves, [0.0] + pos[:-1])
    print(f"1 PEEKED      {flag(total > 0 and late < total * 0.5)}  one candle later: {late:+.1%}")

    traded = sum(abs(b - a) for a, b in zip([0.0] + pos, pos))
    net = total - traded * FEE
    print(f"2 NO FEES     {flag(total > 0 and net < total * 0.5)}  fees {traded * FEE:.1%}, after fees: {net:+.1%}")

    rng, n = random.Random(1), len(pos)
    shifts = [rng.randrange(1, n) for _ in range(1000)]
    luck = sum(profit(moves, pos[s:] + pos[:s]) >= total for s in shifts) / len(shifts)
    print(f"3 LUCKY       {flag(luck > 0.05)}  {luck:.0%} of random-timing copies did as well")

    cut = int(n * 0.7)
    old, new = profit(moves[:cut], pos[:cut]) / cut, profit(moves[cut:], pos[cut:]) / (n - cut)
    print(f"4 MEMORIZED   {flag(old > 0 and new < old * 0.5)}  per candle, first 70%: {old:+.3%}  last 30%: {new:+.3%}")

    print("\nSUSPICIOUS means look closer, not proof. Fast bots can fail test 1 honestly.")
    print("Test 4 only counts if the bot was tuned on the first 70% and never saw the rest.")
    print("Passing all 4 does not mean a bot will make money. Educational only.")

main()

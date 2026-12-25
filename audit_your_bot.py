# StopLossBot audit: does a high win rate actually make money?
# 1. Replace the numbers below with your own results, one per trade.
#    Wins are positive, losses are negative.
# 2. Run:  python audit_your_bot.py

trades = [10, 10, 10, 10, 10, 10, 10, 10, -60, -60]
fee_per_trade = 0.00   # total fees for one trade, if you know them

wins = [t for t in trades if t > 0]
losses = [t for t in trades if t < 0]
fees = fee_per_trade * len(trades)
net = sum(trades) - fees
money = lambda x: f"{'-' if x < 0 else '+'}${abs(x):,.2f}"

print(f"Trades        {len(trades)}")
print(f"Win rate      {len(wins) / len(trades):.0%}")
if wins:
    print(f"Average win   {money(sum(wins) / len(wins))}")
if losses:
    print(f"Average loss  {money(sum(losses) / len(losses))}")
if wins and losses:
    w, l = sum(wins) / len(wins), -sum(losses) / len(losses)
    print(f"Break-even    needs a {l / (w + l):.0%} win rate (before fees)")
print(f"Fees          ${fees:,.2f}")
print(f"NET           {money(net)}")

# Past or made-up results do not predict future results. Educational only.

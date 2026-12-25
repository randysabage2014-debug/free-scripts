"""One missing line of code can empty a trading bot's account.

The bot checks the market once a second. Its buy signal stays on for 10 minutes.
It is supposed to buy ONCE, for $10. Run it: python one_line_bug.py
"""

def run(has_the_line):
    cash, orders, holding = 1000, 0, False
    for second in range(1, 601):
        signal = True                      # the buy signal is still on
        if has_the_line and holding:       # <- THE LINE: already bought? do nothing
            continue
        if signal and cash >= 10:
            cash -= 10
            orders += 1
            holding = True
            if cash == 0:
                return cash, orders, second
    return cash, orders, second

for name, fixed in (("without the line", False), ("with the line", True)):
    cash, orders, second = run(fixed)
    print(f"{name:17} orders: {orders:3}   cash left: ${cash:,}   stopped at second {second}")

# Check your own bot: does it ask "am I already in this trade?" before every buy?
# Educational only. This sends no real orders.

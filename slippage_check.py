"""Slippage checker: how far did your fill land from the price you wanted?

Change the four numbers, then run:  python slippage_check.py
"""
expected_price = 1.00     # the price you saw when you clicked
filled_price   = 1.08     # the average price you actually got
amount_spent   = 100.00   # how much you put in
side           = "buy"    # "buy" or "sell"

gap = (filled_price - expected_price) / expected_price
if side == "sell":
    gap = -gap                                  # selling lower than expected is the bad direction
units = amount_spent / filled_price
cost = units * abs(filled_price - expected_price)

print(f"Slippage: {gap:+.2%}  ({'worse' if gap > 0 else 'better' if gap < 0 else 'same'} than expected)")
print(f"That {'cost' if gap > 0 else 'saved'} you about ${cost:,.2f} on ${amount_spent:,.2f}")
if gap > 0 and side == "buy":
    print(f"Price must move {gap:.2%} your way just to undo it (before fees)")
print("Smaller orders, limit orders and busier markets usually mean less slippage. Educational only.")

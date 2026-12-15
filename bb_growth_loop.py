# bb_growth_loop.py: lists, loops and functions (BillBuddy Base case)
# The 24 revenue figures come from your workbook: IS!C4 to IS!Z4 (rounded to 2 decimals).

revenue = [
    2904.00, 3387.84, 3852.33, 4298.23, 4726.30, 5137.25,
    5531.76, 5910.49, 6274.07, 6623.11, 6958.18, 7279.86,
    7588.66, 7885.12, 8169.71, 8442.92, 8705.21, 8957.00,
    9198.72, 9430.77, 9653.54, 9867.40, 10072.70, 10269.79,
]

# ---------- Functions: write once, use many times ----------
def pct_change(start, end):
    """Percentage change from start to end, as a decimal (0.25 means 25%)."""
    return end / start - 1

def monthly_growth_rate(start, end, steps):
    """Compound growth rate per step."""
    return (end / start) ** (1 / steps) - 1

def money(amount):
    """Format a number as money with commas and 2 decimals."""
    return f"{amount:,.2f}"

# ---------- Loop: growth from each month to the next ----------
growth = []                               # an empty list we will fill
for i in range(1, len(revenue)):          # i = 1, 2, ... 23
    growth.append(pct_change(revenue[i - 1], revenue[i]))

print(f"Number of revenue months: {len(revenue)}")
print(f"Total revenue, 24 months: {money(sum(revenue))}")
print(f"Year 1: {money(sum(revenue[:12]))}   Year 2: {money(sum(revenue[12:]))}")

print(f"\nMonth 2 growth:  {growth[0]:.2%}")      # month 1 to month 2
print(f"Month 12 growth: {growth[10]:.2%}")        # month 11 to month 12
print(f"Month 24 growth: {growth[-1]:.2%}")        # month 23 to month 24
print(f"Average monthly growth: {sum(growth) / len(growth):.2%}")

best = max(growth)
worst = min(growth)
print(f"Fastest growth: {best:.2%} in month {growth.index(best) + 2}")
print(f"Slowest growth: {worst:.2%} in month {growth.index(worst) + 2}")

rate = monthly_growth_rate(revenue[0], revenue[-1], len(revenue) - 1)
print(f"Compound monthly growth: {rate:.2%}")

# ---------- Loop with a running total (cumulative revenue) ----------
running = 0
print("\nMonth  Revenue   Growth   Cumulative")
for month, value in enumerate(revenue, start=1):
    running += value
    if month in (1, 6, 12, 18, 24):
        g = "" if month == 1 else f"{growth[month - 2]:.1%}"
        print(f"{month:>5}  {money(value):>9}  {g:>7}  {money(running):>11}")
above = [v for v in revenue if v > 8000]
print(len(above))
for month, g in enumerate(growth, start=2):
    if g < 0.05:
        print(f"First month below 5%: {month}")
        break
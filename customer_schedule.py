# customer_schedule.py: BillBuddy customer and revenue schedule in Python
# Inputs come from your workbook: Assumptions (B3, B7), Scenario (C6:E8).

import csv

STARTING_CUSTOMERS = 60     # Assumptions!B3
HOSTING_COST = 6            # Assumptions!B7
MONTHS = 24

SCENARIOS = {               # Scenario tab, rows 6 to 8
    "Base":     {"new": 15, "churn": 0.04, "price": 40},
    "Upside":   {"new": 25, "churn": 0.03, "price": 45},
    "Downside": {"new": 10, "churn": 0.06, "price": 35},
}

def build_schedule(new, churn, price, months=MONTHS):
    """Return a list of monthly rows (each row is a dictionary)."""
    schedule = []
    opening = STARTING_CUSTOMERS
    for month in range(1, months + 1):
        churned = opening * churn
        closing = opening + new - churned
        revenue = closing * price
        hosting = closing * HOSTING_COST
        schedule.append({
            "month": month,
            "opening": opening,
            "new": new,
            "churned": churned,
            "closing": closing,
            "revenue": revenue,
            "hosting": hosting,
            "gross_profit": revenue - hosting,
        })
        opening = closing           # this month's closing is next month's opening
    return schedule
def totals(schedule):
    """Add up the columns that make sense to add."""
    return {
        "new": sum(r["new"] for r in schedule),
        "churned": sum(r["churned"] for r in schedule),
        "revenue": sum(r["revenue"] for r in schedule),
        "hosting": sum(r["hosting"] for r in schedule),
        "gross_profit": sum(r["gross_profit"] for r in schedule),
    }

def customer_check(schedule):
    """Starting customers + all new - all churned should equal the final closing."""
    t = totals(schedule)
    return STARTING_CUSTOMERS + t["new"] - t["churned"] - schedule[-1]["closing"]

def print_table(schedule, show=(1, 2, 6, 12, 24)):
    print(f"{'Month':>5} {'Opening':>9} {'New':>5} {'Churned':>8} {'Closing':>9} "
          f"{'Revenue':>10} {'Hosting':>9} {'Gross profit':>13}")
    for r in schedule:
        if r["month"] in show:
            print(f"{r['month']:>5} {r['opening']:>9.2f} {r['new']:>5} {r['churned']:>8.2f} "
                  f"{r['closing']:>9.2f} {r['revenue']:>10,.2f} {r['hosting']:>9,.2f} "
                  f"{r['gross_profit']:>13,.2f}")

def save_csv(schedule, filename):
    """Write the schedule to a CSV file you can open in Excel."""
    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(schedule[0].keys()))
        writer.writeheader()
        for r in schedule:
            writer.writerow({k: (round(v, 2) if isinstance(v, float) else v) for k, v in r.items()})

# ---------- Base case ----------
base = SCENARIOS["Base"]
schedule = build_schedule(base["new"], base["churn"], base["price"])
print("BillBuddy customer schedule (Base)")
print_table(schedule)

t = totals(schedule)
print(f"\n24-month totals: new {t['new']}, churned {t['churned']:,.2f}")
print(f"Revenue {t['revenue']:,.2f} | Hosting {t['hosting']:,.2f} | Gross profit {t['gross_profit']:,.2f}")
print(f"Gross margin: {t['gross_profit'] / t['revenue']:.1%}")
print(f"Customer check (should be 0): {customer_check(schedule):.6f}")

# ---------- All three scenarios ----------
print("\nScenario comparison")
print(f"{'':<12}{'Closing M24':>13}{'24m revenue':>14}{'Gross profit':>14}")
for name, s in SCENARIOS.items():
    rows = build_schedule(s["new"], s["churn"], s["price"])
    tt = totals(rows)
    print(f"{name:<12}{rows[-1]['closing']:>13,.2f}{tt['revenue']:>14,.0f}{tt['gross_profit']:>14,.0f}")

# ---------- Save to CSV ----------
save_csv(schedule, "billbuddy_base_schedule.csv")
print("\nSaved billbuddy_base_schedule.csv")
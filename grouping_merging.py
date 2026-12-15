# grouping_merging.py: combine, group, merge and roll BillBuddy's three scenarios

import pandas as pd

STARTING_CUSTOMERS = 60     # Assumptions!B3
HOSTING_COST = 6            # Assumptions!B7

SCENARIOS = {               # Scenario tab, rows 6 to 8
    "Base":     {"new": 15, "churn": 0.04, "price": 40},
    "Upside":   {"new": 25, "churn": 0.03, "price": 45},
    "Downside": {"new": 10, "churn": 0.06, "price": 35},
}

def build_schedule(new, churn, price, months=24):
    rows = []
    opening = STARTING_CUSTOMERS
    for month in range(1, months + 1):
        churned = opening * churn
        closing = opening + new - churned
        revenue = closing * price
        hosting = closing * HOSTING_COST
        rows.append({"month": month, "closing": closing, "revenue": revenue,
                     "gross_profit": revenue - hosting})
        opening = closing
    return rows

# ---------- 1. Stack three tables into one (concat) ----------
frames = []
for name, s in SCENARIOS.items():
    d = pd.DataFrame(build_schedule(s["new"], s["churn"], s["price"]))
    d["scenario"] = name
    frames.append(d)
all_df = pd.concat(frames, ignore_index=True)
print("Rows and columns:", all_df.shape)
print(all_df.head(3).round(2))
# ---------- 2. Group: totals by scenario ----------
by_scenario = all_df.groupby("scenario")[["revenue", "gross_profit"]].sum().round(0)
print("\n24-month totals by scenario:")
print(by_scenario)

# ---------- 3. Group by two things: scenario and year ----------
all_df["year"] = (all_df["month"] - 1) // 12 + 1
by_year = all_df.groupby(["scenario", "year"])["revenue"].sum().round(2)
print("\nRevenue by scenario and year:")
print(by_year)

# ---------- 4. Group by quarter ----------
all_df["quarter"] = (all_df["month"] - 1) // 3 + 1          # 1 to 8
base_q = all_df[all_df["scenario"] == "Base"].groupby("quarter")["revenue"].sum().round(2)
print("\nBase revenue by quarter:")
print(base_q)

# ---------- 5. Merge: attach each scenario's drivers to its results ----------
drivers = pd.DataFrame(SCENARIOS).T.reset_index().rename(columns={"index": "scenario"})
summary = by_scenario.reset_index().merge(drivers, on="scenario")
print("\nSummary with drivers (merged):")
print(summary)

# ---------- 6. Rolling: trailing twelve months (TTM) revenue ----------
all_df["ttm_revenue"] = (
    all_df.groupby("scenario")["revenue"].rolling(12).sum().reset_index(level=0, drop=True)
)
base = all_df[all_df["scenario"] == "Base"]
print("\nBase TTM revenue, months 11, 12, 13 and 24:")
print(base[base["month"].isin([11, 12, 13, 24])][["month", "ttm_revenue"]].round(2))

# ---------- 7. Cumulative total ----------
all_df["cumulative_revenue"] = all_df.groupby("scenario")["revenue"].cumsum()

# ---------- 8. Pivot: months down the side, scenarios across the top ----------
pivot = all_df.pivot(index="month", columns="scenario", values="closing").round(2)
print("\nClosing customers (pivot), months 1, 12 and 24:")
print(pivot.loc[[1, 12, 24]])

# ---------- 9. Year 2 vs Year 1 growth by scenario ----------
y = all_df.groupby(["scenario", "year"])["revenue"].sum().unstack()
y["growth"] = y[2] / y[1] - 1
print("\nYear 2 vs Year 1 revenue growth:")
print(y["growth"].map("{:.1%}".format))

all_df.round(2).to_csv("billbuddy_all_scenarios.csv", index=False)
print("\nSaved billbuddy_all_scenarios.csv")

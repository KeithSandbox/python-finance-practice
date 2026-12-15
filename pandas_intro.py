# pandas_intro.py: first steps with pandas (BillBuddy Base schedule)
# Needs billbuddy_base_schedule.csv, created by customer_schedule.py (Day 33).

import pandas as pd

df = pd.read_csv("billbuddy_base_schedule.csv")     # load the table into a DataFrame

# ---------- 1. Look at the data ----------
print(df.head(3))                  # first 3 rows
print("\nRows and columns:", df.shape)
print("Columns:", df.columns.tolist())

# ---------- 2. Pick columns and rows ----------
print("\nRevenue, first 3 months:")
print(df["revenue"].head(3))

print("\nMonths 1, 6, 12 and 24:")
print(df[df["month"].isin([1, 6, 12, 24])][["month", "closing", "revenue", "gross_profit"]])

# ---------- 3. Calculations on whole columns ----------
print(f"\nTotal revenue: {df['revenue'].sum():,.2f}")
print(f"Average monthly revenue: {df['revenue'].mean():,.2f}")
print(f"Highest churn in one month: {df['churned'].max():.2f}")

# ---------- 4. New columns (like filling a formula down in Excel) ----------
df["gross_margin"] = df["gross_profit"] / df["revenue"]
df["revenue_growth"] = df["revenue"].pct_change()    # change from the previous month
print("\nGrowth, months 2 and 24:")
print(df.loc[[1, 23], ["month", "revenue_growth"]].round(4))

# ---------- 5. Filter rows ----------
above = df[df["revenue"] > 8000]
print(f"\nMonths with revenue above 8,000: {len(above)}, the first is month {above['month'].iloc[0]}")

# ---------- 6. Group and add up ----------
df["year"] = (df["month"] - 1) // 12 + 1             # months 1-12 -> year 1, 13-24 -> year 2
print("\nRevenue by year:")
print(df.groupby("year")["revenue"].sum().round(2))

# ---------- 7. Save the result ----------
df.round(4).to_csv("billbuddy_schedule_with_growth.csv", index=False)
print("\nSaved billbuddy_schedule_with_growth.csv")

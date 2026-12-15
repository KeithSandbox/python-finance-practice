# clean_data.py: cleaning a messy startup spreadsheet export with pandas

import pandas as pd

# ---------- 1. Load and look at the raw data ----------
raw = pd.read_csv("messy_revenue.csv")
print("RAW DATA")
print(raw)
print("\nColumn names:", raw.columns.tolist())
print("\nData types:")
print(raw.dtypes)
print("\nMissing values per column:")
print(raw.isna().sum())

# ---------- 2. Clean the column names ----------
df = raw.copy()
df.columns = df.columns.str.strip().str.lower()           # remove spaces, make lowercase
df = df.rename(columns={"revenue ($)": "revenue"})
print("\nCleaned column names:", df.columns.tolist())

# ---------- 3. Clean the month labels ----------
df["month"] = df["month"].str.strip().str.title()          # ' feb ' -> 'Feb', 'MAY' -> 'May'

# ---------- 4. Remove duplicate rows ----------
before = len(df)
df = df.drop_duplicates().reset_index(drop=True)
print(f"\nDuplicate rows removed: {before - len(df)}")

# ---------- 5. Turn text into numbers ----------
for col in ["revenue", "costs"]:
    df[col] = (
        df[col].astype(str)
        .str.replace("$", "", regex=False)
        .str.replace(",", "", regex=False)
    )
    df[col] = pd.to_numeric(df[col], errors="coerce")      # 'N/A' and 'nan' become NaN

# ---------- 6. Missing values: flag them, then fill them ----------
df["estimated"] = df[["revenue", "costs", "customers"]].isna().any(axis=1)
print("\nMissing values after conversion:")
print(df[["revenue", "costs", "customers"]].isna().sum())

for col in ["revenue", "costs", "customers"]:
    df[col] = df[col].interpolate()                        # fill from the neighbouring months
df["customers"] = df["customers"].round().astype(int)

# ---------- 7. Calculations on clean data ----------
df["profit"] = df["revenue"] - df["costs"]
df["margin"] = df["profit"] / df["revenue"]

print("\nCLEAN DATA")
print(df.round(3))

print(f"\nTotal revenue: {df['revenue'].sum():,.0f}")
print(f"Total costs:   {df['costs'].sum():,.0f}")
print(f"Total profit:  {df['profit'].sum():,.0f}")
print(f"Estimated rows: {df['estimated'].sum()}")

# ---------- 8. Checks, then save ----------
assert df["month"].is_unique, "Duplicate months found"
assert df[["revenue", "costs", "customers"]].notna().all().all(), "Missing values remain"
assert (df["revenue"] > 0).all(), "Revenue should be positive"
print("\nAll checks passed.")

df.round(3).to_csv("clean_revenue.csv", index=False)
print("Saved clean_revenue.csv")
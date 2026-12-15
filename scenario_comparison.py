# scenario_comparison.py: compare BillBuddy's three scenarios and export a formatted Excel file

import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Alignment, Font, PatternFill

# ---------- Inputs (from your workbook) ----------
STARTING_CUSTOMERS = 60     # Assumptions!B3
HOSTING_COST = 6            # Assumptions!B7
OPEX = 8000 + 2000 + 1000   # salaries + marketing + software (Assumptions!B8 to B10)
MARKETING = 2000            # Assumptions!B9
EQUIPMENT = 12000           # Setup!B5
EQUIPMENT_LIFE = 36         # Assumptions!B12
OPENING_CASH = 150000       # Setup!B4
MONTHS = 24
DEPRECIATION = EQUIPMENT / EQUIPMENT_LIFE

SCENARIOS = {               # Scenario tab, rows 6 to 8
    "Base":     {"new": 15, "churn": 0.04, "price": 40},
    "Upside":   {"new": 25, "churn": 0.03, "price": 45},
    "Downside": {"new": 10, "churn": 0.06, "price": 35},
}

# ---------- 1. The model: one table per scenario ----------
def build_model(new, churn, price):
    rows = []
    customers, cash = STARTING_CUSTOMERS, OPENING_CASH
    for month in range(1, MONTHS + 1):
        churned = customers * churn
        customers = customers + new - churned
        revenue = customers * price
        gross_profit = revenue - customers * HOSTING_COST
        ebitda = gross_profit - OPEX
        net_profit = ebitda - DEPRECIATION
        cash += ebitda                      # net profit + depreciation = EBITDA (no tax or debt)
        rows.append({"month": month, "customers": customers, "revenue": revenue,
                     "net_profit": net_profit, "cash": cash, "burn": -ebitda})
    return pd.DataFrame(rows)

models = {name: build_model(s["new"], s["churn"], s["price"]) for name, s in SCENARIOS.items()}
# ---------- 2. Summary table: one column per scenario ----------
def first_month(df, condition):
    hits = df[condition]
    return int(hits["month"].iloc[0]) if len(hits) else None

summary = {}
for name, s in SCENARIOS.items():
    df = models[name]
    gp_per_customer = s["price"] - HOSTING_COST
    ltv = gp_per_customer / s["churn"]
    cac = MARKETING / s["new"]
    pos = first_month(df, df["burn"] <= 0)
    out = first_month(df, df["cash"] <= 0)
    summary[name] = {
        "New customers per month": s["new"],
        "Monthly churn": s["churn"],
        "Price per month ($)": s["price"],
        "Closing customers, Month 24": df["customers"].iloc[-1],
        "24-month revenue ($)": df["revenue"].sum(),
        "24-month net profit ($)": df["net_profit"].sum(),
        "Closing cash, Month 24 ($)": df["cash"].iloc[-1],
        "Lowest cash balance ($)": df["cash"].min(),
        "LTV:CAC ratio": ltv / cac,
        "CAC payback (months)": cac / gp_per_customer,
        "First cash-flow positive month": "None in 24 months" if pos is None else f"Month {pos}",
        "First month out of cash": "Never" if out is None else f"Month {out}",
    }
summary_df = pd.DataFrame(summary)
summary_df.index.name = "Metric"
print(f"{'Metric':<34}" + "".join(f"{n:>20}" for n in SCENARIOS))
for label, row in summary_df.iterrows():
    cells = [f"{v:,.2f}" if isinstance(v, float) else str(v) for v in row]
    print(f"{label:<34}" + "".join(f"{c:>20}" for c in cells))

# ---------- 3. Monthly tables: months down, scenarios across ----------
def monthly(column):
    table = pd.DataFrame({name: df[column] for name, df in models.items()})
    table.index = range(1, MONTHS + 1)
    table.index.name = "Month"
    return table
# ---------- 4. Export to Excel ----------
FILE = "billbuddy_scenario_comparison.xlsx"
with pd.ExcelWriter(FILE, engine="openpyxl") as writer:
    summary_df.to_excel(writer, sheet_name="Summary")
    monthly("cash").round(2).to_excel(writer, sheet_name="Monthly cash")
    monthly("revenue").round(2).to_excel(writer, sheet_name="Monthly revenue")
    monthly("net_profit").round(2).to_excel(writer, sheet_name="Monthly net profit")

# ---------- 5. Format the file ----------
wb = load_workbook(FILE)
header_fill = PatternFill("solid", fgColor="1F3864")
for ws in wb.worksheets:
    for cell in ws[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal="center")
    ws.freeze_panes = "B2"
    ws.column_dimensions["A"].width = 34 if ws.title == "Summary" else 10
    for col in "BCD":
        ws.column_dimensions[col].width = 20
    ws.sheet_view.showGridLines = False

summary_ws = wb["Summary"]
formats = {"Monthly churn": "0.0%", "LTV:CAC ratio": "0.00", "CAC payback (months)": "0.0",
           "Closing customers, Month 24": "#,##0.00"}
for row in summary_ws.iter_rows(min_row=2):
    label = row[0].value
    for cell in row[1:]:
        if isinstance(cell.value, (int, float)):
            cell.number_format = formats.get(label, "#,##0;[Red](#,##0)")
        cell.alignment = Alignment(horizontal="right")

for name in ["Monthly cash", "Monthly revenue", "Monthly net profit"]:
    for row in wb[name].iter_rows(min_row=2, min_col=2):
        for cell in row:
            cell.number_format = "#,##0;[Red](#,##0)"

wb.save(FILE)
print(f"\nSaved {FILE}")

# ---------- 6. Compare with the results log on your Scenario tab ----------
from pathlib import Path

WORKBOOK = "BillBuddy_saas_model_v1.xlsx"      # change to your file's exact name if different

if not Path(WORKBOOK).exists():
    print(f"\nCheck skipped: {WORKBOOK} not found in {Path.cwd()}")
else:
    src = load_workbook(WORKBOOK, data_only=True)["Scenario"]
    checks = [(13, "Closing customers, Month 24"), (14, "24-month revenue ($)"),
              (15, "24-month net profit ($)"), (16, "Closing cash, Month 24 ($)"),
              (17, "Lowest cash balance ($)"), (18, "LTV:CAC ratio"), (19, "CAC payback (months)")]
    ok = True
    for col, name in zip("BCD", SCENARIOS):
        for row, label in checks:
            if abs(float(src[f"{col}{row}"].value) - summary_df.loc[label, name]) > 0.01:
                ok = False
                print(f"MISMATCH {name} {label}")
    print("All results match your Excel log." if ok else "Some results differ.")
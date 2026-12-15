# billbuddy_model.py
# Rebuilds the BillBuddy model in Python using the inputs stored in
# your own workbook, then checks the answers against your Excel results.

from openpyxl import load_workbook

FILE = "BillBuddy_saas_model_v1.xlsx"   # keep this file in the same folder as this script
MONTHS = 24

# ---------------------------------------------------------------
# 1. Read the inputs from your workbook
# ---------------------------------------------------------------
wb = load_workbook(FILE, data_only=True)    # data_only=True reads values, not formulas
setup = wb["Setup"]
assump = wb["Assumptions"]
scen = wb["Scenario"]

opening_cash = setup["B4"].value            # 150000
equipment_cost = setup["B5"].value          # 12000
share_capital = setup["E4"].value           # 162000
opening_retained = setup["E5"].value        # 0

starting_customers = assump["B3"].value     # 60
hosting_cost = assump["B7"].value           # 6 per customer per month
salaries = assump["B8"].value               # 8000
marketing = assump["B9"].value              # 2000
software = assump["B10"].value              # 1000
equipment_life = assump["B12"].value        # 36 months

opex = salaries + marketing + software      # fixed monthly costs
depreciation = equipment_cost / equipment_life

# Scenario table: names in C5:E5, then new customers, churn and price below
scenarios = {}
for col in ["C", "D", "E"]:
    name = scen[f"{col}5"].value
    scenarios[name] = {
        "new": scen[f"{col}6"].value,
        "churn": scen[f"{col}7"].value,
        "price": scen[f"{col}8"].value,
    }

# ---------------------------------------------------------------
# 2. The model: one function that runs 24 months for one scenario
# ---------------------------------------------------------------
def run_model(new, churn, price):
    customers = starting_customers
    cash = opening_cash
    equipment_net = equipment_cost
    retained = opening_retained
    rows = []

    for month in range(1, MONTHS + 1):
        opening = customers
        churned = opening * churn
        closing = opening + new - churned

        revenue = closing * price
        hosting = closing * hosting_cost
        gross_profit = revenue - hosting
        ebitda = gross_profit - opex
        net_profit = ebitda - depreciation       # no tax or interest in this model

        cash_from_ops = net_profit + depreciation  # add depreciation back
        cash = cash + cash_from_ops
        equipment_net = equipment_net - depreciation
        retained = retained + net_profit

        total_assets = cash + equipment_net
        total_equity = share_capital + retained
        check = total_assets - total_equity        # should be 0

        burn = -cash_from_ops
        runway = cash / burn if burn > 0 and cash > 0 else 0

        rows.append({
            "month": month, "closing_customers": closing, "revenue": revenue,
            "gross_profit": gross_profit, "ebitda": ebitda, "net_profit": net_profit,
            "cash": cash, "burn": burn, "runway": runway, "check": check,
        })
        customers = closing                         # this month's closing is next month's opening

    return rows

def summarise(rows, new, churn, price):
    gp_per_customer = price - hosting_cost
    ltv = gp_per_customer / churn
    cac = marketing / new
    first_positive = next((r["month"] for r in rows if r["burn"] <= 0), None)
    first_out = next((r["month"] for r in rows if r["cash"] <= 0), None)
    return {
        "closing_customers": rows[-1]["closing_customers"],
        "revenue": sum(r["revenue"] for r in rows),
        "net_profit": sum(r["net_profit"] for r in rows),
        "closing_cash": rows[-1]["cash"],
        "lowest_cash": min(r["cash"] for r in rows),
        "ltv_cac": ltv / cac,
        "payback": cac / gp_per_customer,
        "break_even_customers": opex / gp_per_customer,
        "first_positive": "None in 24 months" if first_positive is None else f"Month {first_positive}",
        "first_out": "Never" if first_out is None else f"Month {first_out}",
        "max_check": max(abs(r["check"]) for r in rows),
    }

# ---------------------------------------------------------------
# 3. Run every scenario and print the results
# ---------------------------------------------------------------
results = {}
for name, s in scenarios.items():
    rows = run_model(s["new"], s["churn"], s["price"])
    results[name] = (rows, summarise(rows, s["new"], s["churn"], s["price"]))

print("BillBuddy: month 1 and month 24 (Base)")
base_rows = results["Base"][0]
for m in (1, 24):
    r = base_rows[m - 1]
    print(f"  Month {m:>2}: customers {r['closing_customers']:>7,.2f} | revenue {r['revenue']:>10,.2f} "
          f"| net profit {r['net_profit']:>10,.2f} | cash {r['cash']:>11,.2f}")

print("\nScenario summary")
print(f"{'':<34}" + "".join(f"{n:>20}" for n in results))
lines = [
    ("Closing customers, Month 24", "closing_customers", "{:,.2f}"),
    ("24-month revenue ($)", "revenue", "{:,.0f}"),
    ("24-month net profit ($)", "net_profit", "{:,.0f}"),
    ("Closing cash, Month 24 ($)", "closing_cash", "{:,.0f}"),
    ("Lowest cash balance ($)", "lowest_cash", "{:,.0f}"),
    ("LTV:CAC ratio", "ltv_cac", "{:.2f}"),
    ("CAC payback (months)", "payback", "{:.2f}"),
    ("Break-even customers", "break_even_customers", "{:,.0f}"),
    ("First month cash-flow positive", "first_positive", "{}"),
    ("First month out of cash", "first_out", "{}"),
]
for label, key, fmt in lines:
    print(f"{label:<34}" + "".join(f"{fmt.format(results[n][1][key]):>20}" for n in results))

# ---------------------------------------------------------------
# 4. Compare with the results you typed into the Scenario tab (B13:D21)
# ---------------------------------------------------------------
print("\nChecks against your Excel results log")
log_rows = [
    (13, "closing_customers"), (14, "revenue"), (15, "net_profit"),
    (16, "closing_cash"), (17, "lowest_cash"), (18, "ltv_cac"), (19, "payback"),
    (20, "first_positive"), (21, "first_out"),
]
all_ok = True
for col, name in zip(["B", "C", "D"], results):
    summary = results[name][1]
    for row, key in log_rows:
        excel_value = scen[f"{col}{row}"].value
        mine = summary[key]
        if isinstance(mine, str):
            ok = str(excel_value).strip() == mine
        else:
            ok = abs(float(excel_value) - mine) < 0.01
        if not ok:
            all_ok = False
            print(f"  MISMATCH {name} {scen[f'A{row}'].value}: Excel {excel_value} vs Python {mine}")
    if summary["max_check"] > 0.01:
        all_ok = False
        print(f"  Balance sheet check failed for {name}")
print("  All results match your Excel log." if all_ok else "  Some results differ, see above.")

# growth.py: growth rates for BillBuddy (Base case)
# Numbers copied from your workbook (IS and Revenue tabs), rounded to 2 decimals.

revenue_m1 = 2904.00        # IS!C4
revenue_m12 = 7279.86       # IS!N4
revenue_m24 = 10269.79      # IS!Z4
customers_m1 = 72.60        # Revenue!C8
customers_m24 = 256.74      # Revenue!Z8
year1_revenue = 62883.43    # SUM(IS!C4:N4)
year2_revenue = 108241.54   # SUM(IS!O4:Z4)
opening_cash = 150000       # Setup!B4
closing_cash_m24 = 31456.22 # CF!Z19

# 1. Percentage change = end / start - 1
revenue_change = revenue_m24 / revenue_m1 - 1
customer_change = customers_m24 / customers_m1 - 1
print(f"Revenue, month 1 to 24: {revenue_change:.1%}")
print(f"Customers, month 1 to 24: {customer_change:.1%}")

# 2. Year-on-year growth
yoy = year2_revenue / year1_revenue - 1
print(f"Year 2 vs year 1 revenue: {yoy:.1%}")

# 3. Compound monthly growth rate: (end / start) ** (1 / number of periods) - 1
periods = 24 - 1            # month 1 to month 24 is 23 steps
monthly_rate = (revenue_m24 / revenue_m1) ** (1 / periods) - 1
print(f"Compound monthly growth: {monthly_rate:.2%}")

# 4. Turn a monthly rate into an annual rate
annual_rate = (1 + monthly_rate) ** 12 - 1
print(f"Annualised: {annual_rate:.1%}")

# 5. Change in cash (negative means cash fell)
cash_change = closing_cash_m24 / opening_cash - 1
print(f"Cash, opening to month 24: {cash_change:.1%}")



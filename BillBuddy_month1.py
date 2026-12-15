# BillBuddy: Month 1 (fictional startup)

# Inputs
starting_customers = 60
new_customers = 15
churn = 0.06
price = 40
hosting_cost = 6

# Calculations
churned = starting_customers * churn
closing = starting_customers + new_customers - churned
revenue = closing * price
hosting = closing * hosting_cost
gross_profit = revenue - hosting

# Results
print(f"Churned customers: {churned:,.2f}")
print(f"Closing customers: {closing:,.2f}")
print(f"Revenue: {revenue:,.2f}")
print(f"Gross profit: {gross_profit:,.2f}")

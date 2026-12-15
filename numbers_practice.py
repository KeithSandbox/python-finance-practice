# numbers_practice.py: types and calcuations (Billbuddy Base Case)

customers = 72.6     # float(a number with decimals)
months = 24      # int(a whole number)
company = "BillBuddy"  # string(text

print(type(customers), type(months), type(company))

price = 40.0
hosting_cost = 6.0
profit_per_customer = price - hosting_cost
print("Profit per customer:", profit_per_customer)

#Orders of operations works like Excel: brackets first, then * and /,then + and -
print(10 + 2 * 3)  # 16
print((10 + 2) * 3)  # 36

#Power and division
print(2 ** 3)  # 8 (2 to the power of 3 = 8)
print(7 / 2)   # 3.5 (normal division)
print(7 // 2)  # 3 (whole number division)
print(7 % 2)   # 1 (remainder)

#Power and division
print(2 ** 3)  # 8 (2 to the power of 3 = 8)
print(7 / 2)   # 3.5 (normal division)
print(7 // 2)  # 3 (whole number division)
print(7 % 2)   # 1 (remainder)

#Rounding and formatting 
revenue = 2904.0
print(round(revenue / 7, 2))  # 414.86
print(f"Revenue: {revenue:,.2f}")  #Revenue: $2,904.00
print(f"Margin: {2468.4 / 2904:.1%}")  # Margin: 85.0%

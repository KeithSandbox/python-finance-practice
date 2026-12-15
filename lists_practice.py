# lists_practice.py: lists and loops (BillBuddy Base case)

first_six = [2904.00, 3387.84, 3852.33, 4298.23, 4726.30, 5137.25]

print(len(first_six))        # 6   (how many items)
print(first_six[0])          # 2904.0   (first item: counting starts at 0)
print(first_six[5])          # 5137.25  (sixth item)
print(first_six[-1])         # 5137.25  (last item)
print(first_six[1:4])        # [3387.84, 3852.33, 4298.23]  (items 1, 2, 3)
print(sum(first_six))        # total
print(max(first_six), min(first_six))

# Add an item
first_six.append(5531.76)
print(len(first_six))        # 7

# A loop does the same thing to every item
for value in first_six:
    print(f"Revenue: {value:,.2f}")

# enumerate gives you the position too
for position, value in enumerate(first_six, start=1):
    print(f"Month {position}: {value:,.2f}")
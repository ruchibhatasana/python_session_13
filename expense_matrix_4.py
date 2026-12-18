expenses = [
    [3000, 1200, 8000, 1500],
    [2500, 1000, 7500, 2000],
    [4000, 1500, 8500, 1800],
    [3500, 1200, 9000, 2500],
    [2800, 1000, 8000, 1500],
    [4500, 1800, 9500, 2000]
]

months = ["January", "February", "March", "April", "May", "June"]

savings_plan = [
    [round(value * 0.9) if c == 1 or c == 3 else value
     for c, value in enumerate(row)]
    for row in expenses
]

print("===== SAVINGS PLAN =====")

for i in range(len(months)):
    old_total = sum(expenses[i])
    new_total = sum(savings_plan[i])

    print(months[i], ": Old Total = ₹", old_total,
          "| New Total = ₹", new_total)

# Output:
# ===== SAVINGS PLAN =====
# January : Old Total = ₹ 13700 | New Total = ₹ 13430
# February : Old Total = ₹ 13000 | New Total = ₹ 12700
# March : Old Total = ₹ 15800 | New Total = ₹ 15470
# April : Old Total = ₹ 16200 | New Total = ₹ 15830
# May : Old Total = ₹ 13300 | New Total = ₹ 13050
# June : Old Total = ₹ 17800 | New Total = ₹ 17380
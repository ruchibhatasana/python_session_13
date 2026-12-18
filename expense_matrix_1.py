expenses = [
    [3000, 1200, 8000, 1500],
    [2500, 1000, 7500, 2000],
    [4000, 1500, 8500, 1800],
    [3500, 1200, 9000, 2500],
    [2800, 1000, 8000, 1500],
    [4500, 1800, 9500, 2000]
]

months = ["January", "February", "March",
          "April", "May", "June"]

month_totals = [sum(row) for row in expenses]

print("===== MONTHLY EXPENSE REPORT =====")

for i in range(len(months)):
    print(months[i], ":", "₹", month_totals[i])
expenses = [
    [3000, 1200, 8000, 1500],
    [2500, 1000, 7500, 2000],
    [4000, 1500, 8500, 1800],
    [3500, 1200, 9000, 2500],
    [2800, 1000, 8000, 1500],
    [4500, 1800, 9500, 2000]
]

months = ["January", "February", "March", "April", "May", "June"]

categories = ["Food", "Transport", "Rent Share", "Entertainment"]

big_expenses = [
    (months[r], categories[c], expenses[r][c])
    for r in range(6)
    for c in range(4)
    if expenses[r][c] > 5000
]

print("===== BIG EXPENSES =====")

for item in big_expenses:
    print(item)
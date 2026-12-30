stocks = {"AAPL": 150, "GOOGL": 2800, "TSLA": 700}

print("=== Stock Portfolio Tracker ===")
total = 0

for name, price in stocks.items():
    qty = int(input(f"{name} kiti shares aahet? "))
    value = price * qty
    total += value
    print(name, ":", price, "x", qty, "=", value)

print("Total Portfolio Value:", total)

# Dictionary of stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 145,
    "MSFT": 420
}

portfolio = {}
total_value = 0

print("=" * 45)
print("📈      STOCK PORTFOLIO TRACKER")
print("=" * 45)

while True:
    stock = input("\nEnter stock symbol (or 'DONE' to finish): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("❌ Stock not found! Available stocks:")
        print(", ".join(stock_prices.keys()))
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than 0.")
            continue

        portfolio[stock] = portfolio.get(stock, 0) + quantity

    except ValueError:
        print("Please enter a valid number.")

print("\n" + "=" * 45)
print("YOUR PORTFOLIO")
print("=" * 45)

with open("portfolio.txt", "w") as file:
    file.write("STOCK PORTFOLIO\n")
    file.write("-" * 40 + "\n")

    for stock, quantity in portfolio.items():
        value = stock_prices[stock] * quantity
        total_value += value

        line = f"{stock} | {quantity} shares | ${stock_prices[stock]} | Value = ${value}"
        print(line)
        file.write(line + "\n")

    print("-" * 45)
    print(f"Total Investment Value = ${total_value}")

    file.write("-" * 40 + "\n")
    file.write(f"Total Investment Value = ${total_value}\n")

print("\n✅ Portfolio saved successfully as 'portfolio.txt'")
# Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGLE": 140,
    "AMZN": 130,
    "MSFT": 330
}

total_investment = 0
portfolio = {}

print("📈 Welcome to Stock Portfolio Tracker")
print("Available Stocks:")

# Display stock prices
for stock, price in stock_prices.items():
    print(stock, "=", "$" + str(price))

print("\nEnter 'done' when finished.\n")

# User input loop
while True:

    stock_name = input("Enter stock name: ").upper()

    # Stop condition
    if stock_name == "DONE":
        break

    # Check stock exists
    if stock_name not in stock_prices:
        print("❌ Stock not available.")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("⚠ Quantity must be greater than 0.")
            continue

    except ValueError:
        print("⚠ Please enter a valid number.")
        continue

    # Calculate investment
    investment = stock_prices[stock_name] * quantity

    # Store data
    portfolio[stock_name] = quantity

    # Add to total
    total_investment += investment

    print("✅ Added successfully!")
    print(stock_name, "-", quantity, "shares =", "$" + str(investment))
    print()

# Display portfolio summary
print("\n📊 PORTFOLIO SUMMARY")
print("-" * 30)

for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    investment = price * quantity

    print(stock, ":")
    print("Quantity:", quantity)
    print("Price per share: $" + str(price))
    print("Investment Value: $" + str(investment))
    print()

print("💰 Total Investment Value = $" + str(total_investment))

# Save to text file
file = open("portfolio_summary.txt", "w")

file.write("STOCK PORTFOLIO SUMMARY\n")
file.write("-" * 30 + "\n")

for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    investment = price * quantity

    file.write(f"{stock} - Quantity: {quantity}\n")
    file.write(f"Price per share: ${price}\n")
    file.write(f"Investment Value: ${investment}\n\n")

file.write(f"Total Investment Value = ${total_investment}")

file.close()

print("\n✅ Portfolio saved to 'portfolio_summary.txt'")
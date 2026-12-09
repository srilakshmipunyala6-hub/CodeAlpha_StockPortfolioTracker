
# Stock Portfolio Tracker

# Step 1: Define stock prices
prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140
}

portfolio = {}
total_investment = 0

print("===== STOCK PORTFOLIO TRACKER =====")

# Step 2: Display available stocks
print("\nAvailable Stocks:")
for stock, price in prices.items():
    print(stock, "=", price)

# Step 3: Get user input
while True:
    stock = input("\nEnter stock name (or 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock not in prices:
        print("Stock not available!")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero!")
            continue

    except ValueError:
        print("Please enter a valid number!")
        continue

    # Step 4: Calculate investment
    investment = prices[stock] * quantity

    portfolio[stock] = portfolio.get(stock, 0) + quantity

    total_investment += investment

    print("Investment:", investment)

# Step 5: Display final portfolio
print("\n===== YOUR PORTFOLIO =====")

for stock, quantity in portfolio.items():
    investment = prices[stock] * quantity

    print("Stock:", stock)
    print("Quantity:", quantity)
    print("Price:", prices[stock])
    print("Investment:", investment)
    print("----------------------")

print("Total Investment:", total_investment)

# Step 6: Save result in a text file
with open("portfolio.txt", "w") as file:
    file.write("STOCK PORTFOLIO TRACKER\n")
    file.write("======================\n")

    for stock, quantity in portfolio.items():
        investment = prices[stock] * quantity

        file.write(f"{stock}: Quantity={quantity}, Investment={investment}\n")

    file.write(f"\nTotal Investment: {total_investment}")

print("\nPortfolio saved successfully!")

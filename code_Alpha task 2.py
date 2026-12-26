
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

portfolio = []
total_investment = 0

print("Welcome to Stock Portfolio Tracker!")
print("\nAvailable Stocks:")

for stock, price in stock_prices.items():
    print(stock, "- $", price)

while True:
    stock_name = input("\nEnter stock name (or type done): ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Stock not found. Please try again.")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Please enter a valid quantity.")
            continue

    except ValueError:
        print("Please enter a valid number.")
        continue

    stock_value = stock_prices[stock_name] * quantity
    total_investment += stock_value

    portfolio.append([stock_name, quantity, stock_prices[stock_name], stock_value])

    print("Stock added successfully!")

print("\n----- Your Stock Portfolio -----")

for stock in portfolio:
    print(stock[0], "| Quantity:", stock[1], "| Price: $", stock[2], "| Total: $", stock[3])

print("\nTotal Investment: $", total_investment)

save_result = input("\nDo you want to save your portfolio? (yes/no): ").lower()

if save_result == "yes":
    import csv

    with open("stock_portfolio.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Stock Name", "Quantity", "Price", "Total Value"])
        writer.writerows(portfolio)
        writer.writerow(["", "", "Total Investment", total_investment])

    print("Portfolio saved successfully!")

print("\nThank you for using Stock Portfolio Tracker!")

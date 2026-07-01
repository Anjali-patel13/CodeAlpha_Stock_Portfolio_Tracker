# Stock Portfolio Tracker
print()
print("="*80)
print("          Welcome to Stock Portfolio Tracker           ")
print("="*80)

#Predefined stocks and prices using a dictionary
stock_prices={"APPL":180, "TSLA":250, "AMZN":300, "GOOG":350,"FPKT":220, "MSFT":280}

# Display available stocks
print("\n----Available Stocks----")
for stock,price in stock_prices.items():
    print(f"{stock} : ${price}")

# Tracking input from the user
while True:
   stock_name=input("\nEnter Stock Name : ").upper()

# Check wheather stock exists  
   if stock_name in stock_prices:
     break
   else:
    print("\nInvalid Stock Name:")
    print("Please enter a valid stock name from the available list.")

quantity=int(input("Enter Quantity : "))

# Calculate the total Investment
total_investment=stock_prices[stock_name]*quantity

print("\nStock Details ")
print("_"*40)
print(f"\nStock Name : {stock_name}")
print(f"Stock Price : ${stock_prices[stock_name]}")
print(f"Quantity : {quantity}")
print(f"Total Investiment : {total_investment}")

# save result to a text file
file=open("portfolio_report.txt","w")

file.write("Stock Portfolio Report\n")
file.write("_"*40 + "\n")
file.write(f"Stock Name : {stock_name}\n")
file.write(f"Stock Price : ${stock_prices[stock_name]}\n")
file.write(f"Quantity : {quantity}\n")
file.write(f"Total Investment : {total_investment}\n")

file.close()

print("\nPortfolio report saved successfully!!")
print("File Name : portfolio_report.txt")

print("\nThankyou for using Stock Portfolio Tracker!")
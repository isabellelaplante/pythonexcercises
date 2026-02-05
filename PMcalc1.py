#prompting the user to input revenue and cost values
revenue = float(input("What is the revenue? "))
cost = float(input("What is the cost? "))

#calculating profit
profit = revenue - cost

#calculating margin
if revenue > 0:
    margin = (profit / revenue) * 100
    print(f"Profit: ${profit:,.2f} | Margin: {margin:.2f}%")
else:
    print("Invalid Revenue") 
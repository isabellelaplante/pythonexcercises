def profit(revenue, cost):
    return revenue > cost

    #prompts user to input revenue, cost and category 
def main():
    revenue = float(input("Enter the revenue: "))
    cost = float(input("Enter the cost: "))
    category = input("Enter the product category: ").strip().lower()

    #categories using match
    match category:
        case "electronics" | "gadget" :
            category = "High Margin"
        case _ if category.startswith("tech"):
            category = "High Margin"
        case "clothing" | "apparel":
            category = "Medium Margin"
        case "food" | "grocery":
            category = "Low Margin"
        case _:
            category = "Uncategorized - Review Needed"

   
    #check if its profitable 
    if profit(revenue, cost):
        profitamount = revenue - cost
        print(f"profit: ${profitamount}")
   
        if category == "High Margin":
            print("Reinvest")
        elif category == "Medium Margin":
            print("Evaluate for growth")
        else:
            print("reduce costs")
    else:
        print("not profitable")

    print(f"Product Category: {category}")

main()

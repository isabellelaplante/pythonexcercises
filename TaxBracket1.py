def gettaxbracket(income):
    #income less than 0 is invalid
    if income < 0:
        return "Invalid income", None

    #determine tax bracket
    if income < 50000: 
        bracket = "Low (10%)"
        rate = 0.10
    elif 50000 <= income < 100000:
        bracket = "Medium (20%)"
        rate = 0.20
    else: #income greater than 100000
        bracket = "High (30%)"
        rate = 0.30

    #deduction if even
    bracket = bracket + "(Deduction Eligible)" if int(income) % 2 == 0 else bracket
    return bracket, rate


def main():
    income = float(input("What's your annual income? "))
    bracket, rate = gettaxbracket(income)
  

    #my code would error if I put an income below 0 so I added this 
    if rate is None:
        print(bracket)
        return

    print(f"your bracket: {bracket}. Estimated Tax: {income * rate}")


main()
        
 

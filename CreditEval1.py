#prompt user for credit score
score = int(input("What's your credit score? "))

#score range
if score < 300 or score > 850:
    print("Invalid Score")    
else: #evaluate score if not invalid
    if score >= 750:
        print("Excellent - Loan Approved. Interest Rate: Low")
    elif 700 <= score < 750:
        print("Good - Loan Approved with Review. Interest Rate: Low")
    elif 600 <= score < 700:
        print("Fair - Loan Conditional. Interest Rate: Low")
    else: #for scores less than 600
        print("Poor - Loan Denied. Seek Credit Improvement")
        
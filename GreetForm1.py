def formatgreeting(name, title = "Customer"):
    #removes spaces and capitalizes
    cleaned = name.strip().title() 

    #if name is empty/isnt given
    if cleaned == "": 
        return "Hello, Valued Customer!"
    #gets first name
    split = cleaned.split()
    firstname = split[0]
    return f"Hello, {firstname} ({title})!"

#get name from user and print greeting
def main():
    fullname = input("What's your full name? ")
    print(formatgreeting(fullname))

main()

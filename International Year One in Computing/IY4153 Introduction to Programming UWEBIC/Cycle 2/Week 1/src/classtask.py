itemPrice = float(input("Please enter the price of the item: "))
userPaid = float(input("Please enter the amount paid: "))
change = 0.00

if userPaid < itemPrice:
    print("Not enough money")
else:
    change = userPaid - itemPrice
    print("Your change is: $", change)   
def Task1():
    print("\nTask 1 — Compound conditions")
    # Task 1 — Compound conditions
    # A theme park ride requires riders to be between 120cm and 195cm tall, AND at least 8 years old. Write a program that:
        # 1. Asks for height (cm) and age
        # 2. Uses one if statement to print "You can ride!" or "Sorry, you can't ride."
        # 3. Add : riders under 120cm CAN still ride if an adult (18+) is riding with them. Rewrite your condition.

    print("\n\nWelcome to the theme park ride!")
    print("The theme park ride requires riders to be between 120cm"
        " and 195cm tall, AND at least 8 years old.")

    CustomerHeight = int(input("Please enter your height in cm: "))
    CustomerAge = int(input("Please enter your age: "))
    CustomerRideAlong = input("Is an adult (18+) riding with you? (yes/no): ")
    if (CustomerHeight >= 120 and CustomerHeight <= 195) and (CustomerAge >= 8):
        print("\nYou can ride!")    
    elif (CustomerHeight < 120 and CustomerAge >= 18) and (CustomerRideAlong == "yes"):
        print("\nYou can ride! An adult is riding with you.")    
    else:
        print("\nSorry, you can't ride.\n")

def Task2():
    print("\nTask 2 — Nested if / elif / else")
        # Task 2 — Nested if / elif / else
        # Write a grade calculator using elif (a shortcut for else: if:) for a score out of 100:

            #   Score range	    Grade
            #     90 – 100	      A
            #     80 – 89	      B
            #     70 – 79	      C
            #     60 – 69	      D
            #     Below 60	      F
    
    user_score = int(input("\nPlease enter your score out of 100: "))
    if user_score >= 90 and user_score <= 100:
        print("Your grade is: A")
    elif user_score >= 80 and user_score <= 89:
        print("Your grade is: B")
    elif user_score >= 70 and user_score <= 79:
        print("Your grade is: C")
    elif user_score >= 60 and user_score <= 69:
        print("Your grade is: D")
    elif user_score < 60:
        print("Your grade is: F")
    else:
        print("Invalid score. Please enter a score between 0 and 100.")

    pass

def Task3():
    print("\nTask 3 — A loop that makes its own decision")
        # Task 3 — A loop that makes its own decision
        # This flowchart counts down from 5 to "liftoff". It combines a while loop (n > 0 ?) 
        # with a decision made every time round the loop.
            # Write the pseudocode for this flowchart:
            # Now write the matching Python code: 
    countdown = 5
    while countdown > 0:
        print(countdown)
        countdown = countdown - 1
    
    print("Liftoff!")
    pass

def Task4():
    print("\nTask 4 — Debug the infinite loop")
        # Task 4 — Debug the infinite loop
        # The code below is meant to print "Processing..." five times, then stop. 
        # It doesn't — it runs forever. Find the bug and explain it, then write a corrected version.
            # attempts = 0
            # while attempts < 5:
            # print("Processing...")
        
        # What's wrong with it?
        # Your corrected version:
    attempts = 0
    while attempts < 5:
        print("Processing...")
        attempts += 1   
    pass
def Task5():
    print("\nTask 5 — Design your own flowchart")

    # Task 5 — Design your own flowchart
    # A vending machine accepts a coin amount and an item price. It should:
    # • Print "Dispensing item" and the change owed, if the coin amount is enough
    # • Print "Insert more coins" and how much more is needed, if it isn't enough
    # • The check should repeat (loop) as long as the machine still has stock — use a stock variable that decreases by 1 each time an item is dispensed, and stop the loop when stock reaches 0
    #     1. First, sketch your flowchart . Use the shape reference: oval = start/end, rectangle = process, diamond = decision, parallelogram = input/output.
    #     2. Now write the pseudocode
    #     3. Finally, write the Python code


    stock ={]
        'water': 5,
        'soda':  3,
        'snack': 2
    }
    price ={
        'water': 0.50,
        'soda': 1.20,
        'snack': 1.50
    }
    

    print("\nWelcome to the vending machine!")
    print("\nAvailable stock:")
    print(f"Water 0.5L bottle price: £{price["water"]:.2f}, stock: {stock['water']}")
    print(f"Soda 0.33L bottle price: £{price["soda"]:.2f}, stock: {stock["soda"]}")
    print(f"Snack 160g bag price: £{price["snack"]:.2f}, stock: {stock["snack"]}")

    

    def CheckCoin(itemPrice):
        if stock["water"] + stock["snack"] + stock["soda"] == 0:


            print("\n\nThe vending machine is now out of stock.")
            main()

        total_inserted = 0.0
        while total_inserted < itemPrice:
            coins = float(input(f"Please insert coins (total inserted: £{total_inserted:.2f}): "))
            if coins <= 0:
                print("Please insert a positive amount.")
                continue
            total_inserted += coins
            if total_inserted > itemPrice:
                print(f"Change owed: £{total_inserted - itemPrice:.2f}")
            else:
                print(f"Insert more coins. You need £{itemPrice - total_inserted:.2f} more.")
        

    def CheckStock(item, stock):
        if stock["water"] + stock["snack"] + stock["soda"] == 0:

            print("\n\nThe vending machine is now out of stock.")
            main()
        match item:
            case "water":
                if (stock['water'] <= 0):
                    print("Sorry, water is out of stock.")
                    stock['water'] = 0
                    VendingMachine()
                else:
                    print(f"Current stock {stock['water']}")
                    
            case "snack":
                if (stock['snack'] <= 0):
                    print("Sorry, snack is out of stock.")
                    stock['snack'] = 0
                    VendingMachine()
                else:
                    print(f"Current stock {stock['snack']}")

            case "soda":
                if (stock['soda'] <= 0):
                    print("Sorry, soda is out of stock.")
                    stock['soda'] = 0
                    VendingMachine()
                else:
                    print(f"Current stock {stock['soda']}")
            case _:
                print("Invalid stock.")
                VendingMachine()

                    
    def VendingMachine():
        while stock["water"] + stock["snack"] + stock["soda"] != 0:
            item = input("\nPlease enter the item you want to buy (water/soda/snack) or 'stock' : ").lower()

            match item:
                case "stock":
                    print("\nAvailable stock:")
                    print(f"Water 0.5L bottle price: £{price['water']:.2f}, stock: {stock['water']}")
                    print(f"Soda 0.33L bottle price: £{price['soda']:.2f}, stock: {stock['soda']}")
                    print(f"Snack 160g bag price: £{price['snack']:.2f}, stock: {stock['snack']}")

                case "water":
                    CheckStock(item, stock)
                    itemPrice = price['water']
                    CheckCoin(itemPrice)
                    stock['water'] -= 1

                case "soda":
                    CheckStock(item, stock)
                    itemPrice = price['soda']
                    CheckCoin(itemPrice)
                    stock['soda'] -= 1
                    
                case "snack":
                    CheckStock(item, stock)
                    itemPrice = price['snack']
                    CheckCoin(itemPrice)
                    stock['snack'] -= 1

                case _:
                    print("Invalid item.")
                    VendingMachine()
            print(f"Dispensing {item}.")


    VendingMachine()


def main():
    while True:
        UserInput = input("\nPlease enter the task number you want to run (1-5) or 0 to exit: ")
        match UserInput:
            case 'exit':
                print("Exiting the worksheet program.")
                break
            case 1:
                Task1()
            case 2:
                Task2()
            case 3:
                Task3()
            case 4:
                Task4()
            case 5:
                Task5()
            case _:
                print("Invalid task number.")

main()
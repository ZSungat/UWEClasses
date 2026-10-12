# Exercise 1.1: A single if statement
    # Write a program that:
    #     1.  Asks the user to input their age using input()
    #     2.  Stores it as an integer
    #     3.  Prints "You are a teenager" only if the age is between 13 and 19 (inclusive)
    #     4. Add comments where necessarily 


# Creating a variable named "UserAge" and assigning it to
# the value of the user's input and converted to an integer.
def Exercise1_1():
    UserAge = int(input("Please enter your age: "))

    # Using a single if statement to check if the user is a teenager
    # (between 13 and 19 years old).
    if UserAge >= 13 and UserAge <= 19:
        # If the condition is true, print "You are a teenager".
        print("You are a teenager")

# -----------------------------------------------------------------------------------
# -----------------------------------------------------------------------------------

# Exercise 1.2: if / else
    # A cinema charges £5 for tickets if you are under 12, and £9 otherwise. Write a program that:
        # 5. Asks for the customer's age
        # 6. Prints the correct ticket price 

def Exercise1_2():

    CustomerAge = int(input("Please enter your age: "))
    if CustomerAge < 12:
        print("The ticket price is £5.")
    else:
        print("The ticket price is £9.")

def Exercise1_3():
    # Exercise 1.3:
        # This flowchart checks whether it is raining and decides what to print. Three shapes are 
        # missing — shown as dashed boxes with a "?". For each one, write on the lines below what 
        # shape it should be and what text belongs inside it.
        
            # 1)
                # Shape: Parallelogram (input/output)
                # Text: Input raining

            # 2)
                # Shape: Rectangle (action/process)
                # Text: Print "No umbrella needed"

            # 3)
                # Shape: Oval (terminator)
                # Text: "End"
    print("For Exercise 1.3, Please check the comments in the code")


def Exercise1_4():
        # Exercise 1.4:
            # Write a program using a while loop that prints the numbers 1 to 10 (one per line).
            # Now modify it so it only prints the even numbers between 1 and 10. 
    number = 0
    
    print("\n Printing numbers between 1 and 10:")
    while number < 10:
        number += 1
        print(number)
    
    print("\n\nNow printing even numbers between 1 and 10:")
    number = 0
    while number <= 10:
        number += 1
        if number % 2 == 0:
            print(number)

def main():
    while True:
        UserInput = int(input("\nPlease enter the exercise number you want to run (1-4): "))
        match UserInput:
            case 1:
                Exercise1_1()
            case 2:
                Exercise1_2()
            case 3:
                Exercise1_3()
            case 4:
                Exercise1_4()
            case _:
                print("Invalid exercise number.")
main()
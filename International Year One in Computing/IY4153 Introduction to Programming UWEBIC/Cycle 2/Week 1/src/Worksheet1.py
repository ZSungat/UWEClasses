
def Exercise1_1():
    print("1. Input: Person's height in centimetres. The process: Converting the person's input height in centimetres to meters. The output: ..\n")
    print("2. Input: Takes Three test scores. The process: Calculates the average of the three test scores. The output: The average of the three test scores.\n")
    print("3. Input: takes a user's name. The process: Makes a personalized welcome message. The output: Displaying a personalized welcome message.\n")


def Exercise1_2():
    print("""
          Start
          SET km TO 0
          SET miles TO 1.60934
          INPUT km
          SET converted_miles TO miles * km
          OUTPUT converted_miles
          """)

def Exercise1_3():
    print("")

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
            case _:
                print("Invalid exercise number.")
main()
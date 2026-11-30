
def Exercise1():
    total = 1
    def factorial(number):
        nonlocal total
        if number > 1:
            total *= number
            number = number - 1
            factorial(number)
        else:
            return total
        return total

    print("Factorial of 5 is:", factorial(5))
def Exercise2():
    buh_list = ['asdadas', 'asdaasd', 'ddasdas']
    count = len(buh_list)
    def line_printer(input_list):
        nonlocal count    
        if count >= 0:
            print(input_list)
            count -= 1
            line_printer(input_list)

    line_printer(buh_list)
def Exercise3():
    print("")

def main():
    while True:
        UserInput = int(input("\nPlease enter the exercise number you want to run (1-3): "))
        match UserInput:
            case 1:
                Exercise1()
            case 2:
                Exercise2()
            case 3:
                Exercise3()
            case _:
                print("Invalid exercise number.")
main()
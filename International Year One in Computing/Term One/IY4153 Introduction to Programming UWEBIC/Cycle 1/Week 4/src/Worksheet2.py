def Exercise2_1():
    numbers = [4, 9, 1, 7, 9, 3]
    print(f"Printing inital list {numbers}")
    
    numbers.sort()
    print("\nSorting the list in ascending order")
    print(numbers)

    print(f"\nPrinting Current list {numbers}")
    print("Adding the value 100 at the possition 2, while using the Insert()")
    numbers.insert(1, 100)
    print(numbers)

    print(f"\nPrinting Current list {numbers}")
    print("Now i am using Count() to find out how many times 9 appears in the list")
    print(f"{numbers.count(9)} Times")

    print(f"\nPrinting Current list {numbers}")
    print("Using index() to find the position of the first 9 in the list")
    print(numbers.index(9))


def Exercise2_2():
    prices = [2.50, 4.00, 1.75, 6.20]
    total = 0.0

    for price in prices:
        total += price

    print(f"Total price: {total:.2f}")
    print(f"Average price {total/len(prices)}")

def Exercise2_3():
    names = ["Aisha", "Ben", "Chen", "Divya", "Eli"]
    target = "Chen"
    index = 0

    while index < len(names):
        if names[index] == target:
            print(f"Found {target} at position {index + 1}.")
            break
        index += 1
    else:
        print(f"{target} was not found.")

def Exercise2_4():
    scores = [55, 72, 38, 91, 64, 47]


def main():
    while True:
        UserInput = int(input("\nPlease enter the exercise number you want to run (1-4): "))
        match UserInput:
            case 1:
                Exercise2_1()
            case 2:
                Exercise2_2()
            case 3:
                Exercise2_3()
            case 4:
                Exercise2_4()
            case _:
                print("Invalid exercise number.")
main()
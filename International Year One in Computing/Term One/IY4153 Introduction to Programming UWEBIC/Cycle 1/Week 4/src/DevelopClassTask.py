
def Task1():
    shoppingList1 = "Item1"
    shoppingList2 = "Item2"
    shoppingList3 = "Item3"
    shoppingList4 = "Item4"
    shoppingList5 = "Item5"


def Task2():
    scores =[70, 85, 90]
    for score in scores:
        print(score)


def main():
    while True:
        UserInput = input("\nPlease enter the task number you want to run (1-2) or 0 to exit: ")
        match UserInput:
            case 'exit':
                print("Exiting the worksheet program.")
                break
            case 1:
                Task1()
            case 2:
                Task2()
            case _:
                print("Invalid task number.")

main()
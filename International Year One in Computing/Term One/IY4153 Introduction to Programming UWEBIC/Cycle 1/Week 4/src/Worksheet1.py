
def Exercise1_1():
    favourite_foods = [ "banana", "apple", "mandrin", "kiwi"]

    print(favourite_foods)
    print(len(favourite_foods))


def Exercise1_2():
    favourite_foods = [ "banana", "apple", "mandrin", "kiwi"]

    print(favourite_foods[0])
    print(favourite_foods[-1])
    print(favourite_foods[0:2])

def Exercise1_3():
    favourite_foods = [ "banana", "apple", "mandrin", "kiwi"]
    print (f"Printing existing list {favourite_foods}")

    print("\nNow adding a new food to the end of the list.")
    print(favourite_foods.append("orange"))
    print (favourite_foods)

    print("\nNow removing one food from the list.")
    print(favourite_foods.remove("kiwi"))
    print (favourite_foods)

    print("\nChanging the first item in the list to the different food by" \
    "assigning directly to index 0.")
    favourite_foods[0]= "dragon fruit"
    print(favourite_foods)

def Exercise1_4():
    class_scores=[11, 12, 13, 14, 15]

    for i in class_scores:
        print(f"Score: {i}", end='\n')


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
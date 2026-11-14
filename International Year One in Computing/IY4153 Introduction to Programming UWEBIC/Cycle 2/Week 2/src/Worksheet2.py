
def Exercise1_1():
    participants_age = [15, 22, 17, 30, 16, 45]
    newList = []
    
    print("Current list:", participants_age)

    for age in participants_age:
        if age >= 18:
            newList.append(age)
    print("Participants 18 and over:", newList)

    birth_years = []
    for age in participants_age:
        birth_years.append(2026 - age)
    print("Approximate birth years:", birth_years)


def Exercise1_2():
    participants_age = [15, 22, 17, 30, 16, 45]

def Exercise1_3():
    print("")
def main():
    while True:
        UserInput = int(input("\nPlease enter the exercise number you want to run (1-3): "))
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
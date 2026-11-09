
def Exercise1_1():
    print("\nExercise 1.1: Identifying Inputs, Processes, and Outputs" \
    "      \n1.A program that takes a person's height in centimetres and converts it to metres.")
    print("\n   Input: the person's height in centimetres (cm)." \
    "      \n   Process: divide the height in centimetres by 100." \
    "      \n   Output: the height in metres (m).")

    print("\n2.A program that takes a person's height in centimetres and converts it to metres.")
    print("\n   Input: three test scores." \
    "      \n   Process: add the three scores together, then divide the total by 3." \
    "      \n   Output: the average of the three scores.")

    print("\n3.A program that takes a user's name and displays a personalised welcome message.")
    print("\n   Input: the user's name." \
    "      \n   Process: join the name onto a welcome message, e.g. 'Welcome,' followed by the name." \
    "      \n   Output: the personalised welcome message, displayed on screen.")

def Exercise1_2():
    print("\nExercise 1.2: Writing Pseudocode")
    print("Write pseudocode (not Python) for a program that converts a distance in miles to kilometres, using the formula km = miles * 1.60934.")
    print("\nINPUT miles")
    print("SET km TO miles × 1.60934")
    print("OUTPUT km")


def Exercise1_3():
    print("\nExercise 1.3: Applying MoSCoW")
    print("A tutor wants a simple program that stores students' names and their attendance for one week.")
    print("\n7.Write one requirement that should be a Must have for this program to work at all.")
    print("     program must let the tutor enter each student's name and record their attendance (present or absent) for every day of the week. Without this the program does not do the one thing it exists to do.")
    print("\n8.Write one requirement that should be a Should have — important, but not critical.")
    print("     THe program should check the input and reject/deny anything that is not a valid mark (For exampl :maybe) or an empty name, showing a clear message.")
    print("\n9.Write one requirement that should be a Could have — a nice extra, but easy to leave out.")
    print("     One requirement is it could calculate and display each student's weekly attendance percentage.")
    print("\n10.Write one requirement that should be a Won't have (this time) — explicitly out of scope.")
    print("     It should not automatically email parents when a student is absent. it would move up only if the college asked for a parent-notification service.")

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
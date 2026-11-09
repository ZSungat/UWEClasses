
def Exercise2_1():
    print("\nTask 2.1: MoSCoW and Scope")
    print("Specification: 'Build a program to help a university library track borrowed books, overdue loans, and basic fine information for students.'")
    print("\n1.Write at least two Must have requirements.")
    print("     a)Record each loan: the student's ID, the book, the date borrowed and the due date.")
    print("     b)Record a book's return, so the loan is closed.")

    print("\n2.Write at least two Should have requirements.")
    print("\n   a)Calculate the fine for each overdue loan (days overdue × the daily rate).")
    print("     b)Display a report of each student's overdue books and the total fine they owe.")

    print("\n3.Write at least one Could have and one Won't have (this time) requirement.")
    print("     a)Could have: Allow librarians to search for books by title, author, or ISBN.")
    print("     b)Won't have (this time): Implement a feature to send automated reminders to students about due dates.")

    print("\n4.Explain, in a sentence or two, what could go wrong if this project only had a list of Must haves and nothing else planned.")
    print("     The program would only work on perfect input and the 'happy path': a mistyped ID or date could crash it or silently corrupt the loan records, and the fine information the specification asks for would be missing.")
    print("     With no agreed Should, Could or Won't items, extra features get bolted on late (forcing the data structures to be redesigned) and users may assume features exist that were never planned, which is how scope creep and disappointment start.")

def Exercise2_2():
    print("\n5. Input: household income (£), average grade (%) and attendance (%), entered one at a time.")
    print("     Process: compare the three values with the thresholds, in this order: (1) if income is above £30,000 OR grade is below 60 OR attendance is below 80, the result is Not eligible; (2) otherwise, if income is £25,000 or less AND grade is 70 or more AND attendance is 90 or more, the result is Eligible; (3) otherwise the result is Conditionally eligible.")
    print("     Output: one message showing the outcome: 'Eligible', 'Conditionally eligible' or 'Not eligible'.")


    print("6.START" \
        "       INPUT income" \
        "       INPUT grade" \
        "       INPUT attendance" \
        "       IF income > 30000 OR grade < 60 OR attendance < 80 THEN" \
        "           SET outcome TO 'Not eligible'" \
        "       ELSE IF income <= 25000 AND grade >= 70 AND attendance >= 90 THEN" \
        "           SET outcome TO 'Eligible'" \
        "       ELSE" \
        "           SET outcome TO 'Conditionally eligible'" \
        "       OUTPUT outcome" \
    "       END")
def main():
    while True:
        UserInput = int(input("\nPlease enter the exercise number you want to run (1-2): "))
        match UserInput:
            case 1:
                Exercise2_1()
            case 2:
                Exercise2_2()
            case _:
                print("Invalid exercise number.")
main()
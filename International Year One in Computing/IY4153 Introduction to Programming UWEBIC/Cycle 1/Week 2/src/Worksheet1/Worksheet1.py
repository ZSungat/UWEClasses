print("\nExercise 1.1: Creating Variables")

#Exercise 1.1: Creating Variables
#Create a new file called variable1.py. Create the following variables, using sensible variable names:
#     1. A string containing your first name
#     2. An integer for your age
#     3. A float for your height in metres (estimate is fine!)
#     4. A Boolean for whether you have used Python before
#     5. Print all four variables, then print their types.


myName = "Sungat"
myAge = 20
myHeight = 1.72
myPythonExperience = True

print("Name:", myName)
print("Age:", myAge)
print("Height:", myHeight)
print("Python Experience:", myPythonExperience , "\n")

print("Type of Name:", type(myName))
print("Type of Age:", type(myAge))
print("Type of Height:", type(myHeight))
print("Type of Python Experience:", type(myPythonExperience))


#---
print("\n\nExercise 1.2: Arithmetic Practice")
# Exercise 1.2: Arithmetic Practice
# Create a new file called arithmetic_practice.py. Create three variables representing the prices of three items:
#   item1 = 2.50
#   item2 = 4.00
#   item3 = 1.75
# Add a fourth variable called total that adds all three prices together.
# Add a fifth variable called average that divides total by 3.
# Print total and average, each with a short label (e.g. "Total: " + str(total)).


item1 = 2.50
item2 = 4.00
item3 = 1.75

total = item1 + item2 + item3
average = total / 3

print("Total: " + str(total))
print("Average: " + str(average))


#---
# Exercise 1.3: True or False?
#     Without running any code, predict whether each of the following expressions will evaluate to True or False. Write your answer, then test it in IDLE.
#         5 > 3
#         10 == 10
#         7 != 7
#         4 >= 5
#         "cat" == "cat"
#         2 + 2 == 5
#     Which of your predictions were correct? Which surprised you?  


# Answer: 

# 5 > 3	            True	    5 is greater than 3
# 10 == 10	        True	    Both sides are equal
# 7 != 7	        False	    != means "not equal", but 7 is equal to 7
# 4 >= 5	        False	    4 is neither greater than nor equal to 5
# "cat" == "cat"    True	    The two strings are identical
# 2 + 2 == 5	    False	    2 + 2 is 4, and 4 is not 5

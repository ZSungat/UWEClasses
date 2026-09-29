variable1 = 10
variable2 = 5.5
variable3 = "Hello"
variable4 = True

# Printing the variables and their types
print("\nVariables and their types:")
print (
    "\n", variable1, type(variable1),
    "\n", variable2, type(variable2),
    "\n", variable3, type(variable3),
    "\n", variable4, type(variable4)
    )

SecondNumber = 10.5
input_number = input("\nEnter an integer number: ")

#i tried to do it with isinstance(), but it didn't work properly with input(), cause i'm a bit stupido.
#If it works, it works :)
if "." in input_number:
    input_number = int(float(input_number))
    print("The input number is a float. It has been converted to an integer:", input_number , "\n")
else:
    input_number = int(input_number)

# Taking the input number and doing basic arithmetic operations with the initial number
result1 = input_number + SecondNumber
result2 = input_number - SecondNumber
result3 = input_number * SecondNumber
result4 = input_number / SecondNumber
result5 = input_number % SecondNumber

# Priting all that.
print(
    "Adding", input_number, "to", SecondNumber,". Which is:", result1, "\n"
    "Subtracting", input_number, "from", SecondNumber,". Which is:", result2, "\n"
    "Multiplying", input_number, "by", SecondNumber,". Which is:", result3, "\n"
    "Dividing", input_number, "by", SecondNumber,". Which is:", result4, "\n"
    "The remainder of", input_number, "divided by", SecondNumber,". Which is:", result5 , "\n")


print("Expressions:")

itemPrice = float(input("Enter the price of the item: "))
quantity = int(input("Enter the quantity of the item: "))
discountPercentage = float(input("Enter the discount percentage: "))

result = itemPrice * quantity * (1 - discountPercentage / 100)

print("We are Taking item price", itemPrice, "and multiplying it by quantity", quantity, "and then applying a discount of", discountPercentage, "%.")
print("The total price after discount is:", result , "\n")

print("Comparison:")

print(
    "Is the initial input number greater than the second number?", input_number, ">", SecondNumber, "|", input_number > SecondNumber, "\n"
    "Is the initial input number less than the second number?", input_number, "<", SecondNumber, "|", input_number < SecondNumber, "\n"
    "is the initial input number equal to the second number?", input_number, "==", SecondNumber, "|", input_number == SecondNumber, "\n"
    )

# 1) What is the first piece of information the machine needs?
# The fist piece of information the machine needs is the age of the customer.

# 2) What decision does the machine make about the customer’s age?
# The machine makes a decision about whether the customer is eligible for a child ticket or an adult ticket based on their age. 

#  3) What are the two possible ticket messages?
# The two possible ticket messages are:
    # "You are under 16 and your ticket is a Child ticket."
    # "You are old enough to purchase an adult ticket."

print("Hello, Customer! Would you like to place an order the ticket for the cinema?")
CustomerAge = int(input("Please enter your age: "))
if (CustomerAge < 16):
    print("You are under 16 and your ticket is a Child ticket.")
else:
    print("You are old enough to purchase an adult ticket.")

Popcorn = bool(input("Would you like to purchase popcorn? The cost is £1.50. (True/False): "))
match Popcorn:
    case True:
        print("You have purchased popcorn.")
    case False:
        print("You have not purchased popcorn.")
    case "Yes" | "yes":
        print("You have purchased popcorn.")
    case "No" | "no":
        print("You have not purchased popcorn.")


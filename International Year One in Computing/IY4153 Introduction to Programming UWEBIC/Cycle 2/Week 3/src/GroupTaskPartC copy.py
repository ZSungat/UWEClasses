file_path = "../docs/visit.txt"
count = 0

with open(file_path) as file_object:
    data = file_object.readlines()
# file is already closed here


for line in data:
    if 'Tuesday' in line:
        print(line) 
        count += 1
print("Number of visits on Tuesday:", count)
file_path = "../docs/parsel.csv"

with open(file_path) as ratings_file:
    lines = ratings_file.readlines()

weight= 0
total_weight = 0
havyest_weight = 0
havyest_parcel = ""
for line in lines[1:]:
    name, weight_kg = line.strip().split(",")
    weight = float(weight_kg)
    total_weight += weight
    print("Parcel:", name, "; Weight:", weight_kg, "kg")
    if havyest_weight < weight:
        havyest_weight = weight
        havyest_parcel = name

print("\nTotal weight:", total_weight, "kg")
# print("Haviest parcel:", haviest_parcel, "kg")

with open("report.txt", "w") as report_file:
    report_file.write("Parcel Weights Report\n")
    report_file.write(f"Total Weight: {total_weight} kg\n")
    report_file.write(f"Heaviest Parcel: {havyest_parcel} ({havyest_weight} kg)\n")
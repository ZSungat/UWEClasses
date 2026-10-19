
def calculate_delivery(distance_km):
    total = 0
    delivery_fee = 0.75
    if distance_km <= 5: 
        return total +2.5
    else:
        total = 2.5 + (distance_km - 5) * delivery_fee
        return total

print(calculate_delivery(float(input("Please enter a distance in km: "))))
def calculate_total(price):
    serviceCharge = 0.1 # 10% service charge
    total = price* serviceCharge
    return total

print(f"Order total: ${calculate_total(6.50)}")
print(f"Order total: ${calculate_total(18.50)}")
print(f"Order total: ${calculate_total(12)}")




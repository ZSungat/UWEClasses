def print_receipt_line(item, price, quantity):
    print(f"Item: {item}, Price: {price:.2f}, Total: {price * quantity}")


print_receipt_line("Coffee", 2.50, 2)
print_receipt_line("Muffin", 1.75, 1)
print_receipt_line("Juice", 2.20, 3)
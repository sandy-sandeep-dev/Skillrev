print("===== BILLING SYSTEM =====")

item_name = input("Enter item name: ")
quantity = int(input("Enter quantity: "))
price = float(input("Enter price per item: "))

subtotal = quantity * price

if subtotal >= 1000:
    discount = subtotal * 0.10
else:
    discount = 0

final_amount = subtotal - discount

print("\n===== BILL SUMMARY =====")
print("Item:", item_name)
print("Quantity:", quantity)
print(f"Price per item: Rs. {price:.2f}")
print(f"Subtotal: Rs. {subtotal:.2f}")
print(f"Discount: Rs. {discount:.2f}")
print(f"Final Amount: Rs. {final_amount:.2f}")
print("----Shopping Discount Checker")

purchase_amt = float(input("Enter purchase amount:"))
is_member = input("Are you a member? (yes/no):").lower()
has_coupon = input("Do you have a coupon? (yes/no)").lower()

if purchase_amt >= 1000 and is_member == "yes":
    print("You are eligible for 25 % member discount. ")
elif purchase_amt >= 2000 or has_coupon == "yes":
    print("You are eligible for 15 % discount")
elif not is_member =="yes":
    print("Become a member to access exclusive discounts.")
else:
    print("No discount available.")
    
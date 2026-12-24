import re

email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

mobile_pattern = r'^[6-9][0-9]{9}$'

email = input("Enter your email address: ")
mobile = input("Enter your 10-digit mobile number: ")

if re.match(email_pattern, email):
    print("Valid email address")
else:
    print("Invalid email address")

if re.match(mobile_pattern, mobile):
    print("Valid mobile number")
else:
    print("Invalid mobile number")
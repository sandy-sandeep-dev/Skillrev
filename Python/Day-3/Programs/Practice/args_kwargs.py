# Function using *args
def calculate_sum(*numbers):
    total = 0
    for number in numbers:
        total += number
        return total

print("Sum:", calculate_sum(10, 20))
print("Sum:", calculate_sum(10, 20, 30))
print("Sum:", calculate_sum(5, 10, 15, 20, 25))

# Function using **kwargs

def display_details(**details):
    for key, value in details.items():
        print(f"{key}: {value}")

display_details(name="Sandeep", age=22, course="MCA")
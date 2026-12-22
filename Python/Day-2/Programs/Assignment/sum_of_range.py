print("--- SUM OF NUMBERS IN A RANGE ---")

start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

total = 0

for i in range(start, end + 1):
    total += i

print(f"Sum of numbers from {start} to {end} is: {total}")
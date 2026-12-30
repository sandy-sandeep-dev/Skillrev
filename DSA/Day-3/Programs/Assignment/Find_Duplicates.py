numbers = [10, 20, 30, 10, 40, 20, 50, 30]
seen = set()
duplicates = set()

for number in numbers:

    if number in seen:
        duplicates.add(number)
    else:
        seen.add(number)

print("Original list:", numbers)
print("Unique elements:", seen)
print("Duplicate elements:", duplicates)


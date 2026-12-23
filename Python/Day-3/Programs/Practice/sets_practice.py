numbers = {10, 20, 30, 20, 40, 10}

print("Original Set:", numbers)

numbers.add(50)
print("After Adding:", numbers)

numbers.remove(30)
print("After Removing:", numbers)

if 20 in numbers:
    print("20 is present in the set.")

first_set = {1, 2, 3, 4}
second_set = {3, 4, 5, 6}

print("Union:", first_set.union(second_set))
print("Intersection:", first_set.intersection(second_set))
print("Difference:", first_set.difference(second_set))
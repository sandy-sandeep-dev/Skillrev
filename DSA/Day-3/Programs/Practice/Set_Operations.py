set_a = {10, 20, 30, 40}
set_b = {30, 40, 50, 60}

print("Set A:", set_a)
print("Set B:", set_b)
print("Union:", set_a.union(set_b))
print("Intersection:", set_a.intersection(set_b))
print("Difference:", set_a.difference(set_b))

set_a.add(70)
set_a.remove(10)
print("Updated Set A:", set_a)
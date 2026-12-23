students = ["Sunny", "Rahul", "Amit", "Sumit"]

print("Original List:", students)
print("First Student:", students[0])

students.append("Lalit")
print("After Adding:", students)

students.remove("Amit")
print("After Removing:", students)

students[1] = "Rohan"
print("After Updating:", students)

print("\nStudent Names:")

for student in students:
    print(student)
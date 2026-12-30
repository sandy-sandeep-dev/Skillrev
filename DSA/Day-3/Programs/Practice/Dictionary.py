students = {
    101: "Aman",
    102: "Rahul",
    103: "Priya"
}
print("Student 101:", students[101])

students[104] = "Arjun"

students[102] = "Rahul Kumar"
del students[103]

print("Student records:")

for roll_number, name in students.items():
    print(roll_number, ":", name)

print("Is 101 available?", 101 in students)
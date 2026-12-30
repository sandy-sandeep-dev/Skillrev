students = {
    101: "Sandeep",
    102: "Rahul",
    103: "Priya",
    104: "Arjun"
}
print("===== Student Lookup System =====")

roll_number = int(input("Enter student roll number: "))

if roll_number in students:
    print("Student Found!")
    print("Roll Number:", roll_number)
    print("Student Name:", students[roll_number])
else:
    print("Student not found!")
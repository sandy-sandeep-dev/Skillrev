student = ("Sandeep", 22, "MCA", "Hyderabad")

print("Student Details:", student)

print("Name:", student[0])
print("Age:", student[1])

print("Total Elements:", len(student))

print("\nStudent Details:")

for detail in student:
    print(detail)

if "MCA" in student:
    print("Course found in tuple.")
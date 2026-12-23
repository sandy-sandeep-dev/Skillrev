student = {
    "name": "Sandeep",
    "age": 22,
    "course": "MCA",
    "city": "Hyderabad"
}

print("Student Details:", student)

print("Name:", student["name"])
print("Course:", student.get("course"))

student["grade"] = "A"
print("After Adding:", student)

student["age"] = 23
print("After Updating:", student)

student.pop("city")
print("After Removing:", student)

print("\nStudent Information:")

for key, value in student.items():
    print(f"{key}: {value}")
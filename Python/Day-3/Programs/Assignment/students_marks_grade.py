def calculate_total(marks):
    return sum(marks)

def calculate_average(marks):
    return sum(marks) / len(marks)

def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 75:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "Fail"

name = input("Enter student name: ")
marks = []

for i in range(1, 6):
    mark = float(input(f"Enter marks for subject {i}: "))
    marks.append(mark)

total = calculate_total(marks)
average = calculate_average(marks)
grade = calculate_grade(average)

print("\n===== STUDENT RESULT =====")
print("Name:", name)
print("Total Marks:", total, "/ 500")
print("Average:", average)
print("Grade:", grade)
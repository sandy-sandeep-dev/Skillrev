import numpy as np

marks = np.array([
    [85, 90, 88],
    [78, 82, 80],
    [92, 95, 91],
    [65, 70, 68],
    [88, 85, 90]
])

print("Student Marks:")
print(marks)

total_marks = np.sum(marks, axis=1)
average_marks = np.mean(marks, axis=1)

print("\nTotal Marks:")
print(total_marks)

print("\nAverage Marks:")
print(average_marks)

print("\nSubject-wise Average:")
print(np.mean(marks, axis=0))

print("\nHighest Marks in Each Subject:")
print(np.max(marks, axis=0))

print("\nLowest Marks in Each Subject:")
print(np.min(marks, axis=0))

print("\nOverall Class Average:")
print(np.mean(marks))

print("\nHighest Mark:")
print(np.max(marks))

print("\nLowest Mark:")
print(np.min(marks))

print("\nStudents with Average Above 85:")
print(np.where(average_marks > 85)[0] + 1)

passed_students = np.all(marks >= 40, axis=1)
print("\nStudents Passing All Subjects:")
print(np.where(passed_students)[0] + 1)
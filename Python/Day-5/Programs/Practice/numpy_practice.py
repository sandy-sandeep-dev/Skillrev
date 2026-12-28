import numpy as np

marks = np.array([85, 92, 78, 88, 95])

print("Student Marks:", marks)

print("\nArray Dimensions:", marks.ndim)
print("Array Shape:", marks.shape)
print("Total Elements:", marks.size)

print("\nAverage Marks:", np.mean(marks))
print("Minimum Marks:", np.min(marks))
print("Maximum Marks:", np.max(marks))
print("Total Marks:", np.sum(marks))

print("\nMarks + 5:", marks + 5)
print("Marks * 2:", marks * 2)

print("\nMarks above 85:", marks[marks > 85])

students = np.array([
    [85, 90, 88],
    [78, 82, 80],
    [92, 95, 91]
])

print("\n2D Student Marks:")
print(students)

print("\n2D Array Shape:", students.shape)
print("Student Averages:", np.mean(students, axis=1))
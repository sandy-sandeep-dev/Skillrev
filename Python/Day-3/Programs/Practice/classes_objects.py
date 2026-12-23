class Student:

    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course

    def display_details(self):
        print("Student Name:", self.name)
        print("Age:", self.age)
        print("Course:", self.course)


student1 = Student("Sandeep", 22, "MCA")
student2 = Student("Rahul", 23, "B.Tech")

print("===== STUDENT 1 =====")
student1.display_details()

print("\n===== STUDENT 2 =====")
student2.display_details()
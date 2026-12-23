class Student:
    def __init__(self, name, roll_number, course):
        self.name = name
        self.roll_number = roll_number
        self.course = course

    def display_details(self):
        print("Student Name:", self.name)
        print("Roll Number:", self.roll_number)
        print("Course:", self.course)

student1 = Student("Sandeep Kumar", 101, "MCA AI & ML")
student2 = Student("Rohan", 104, "MBA")
print("Student 1 Details:")
student1.display_details()
print("\nStudent 2 Details:")
student2.display_details()

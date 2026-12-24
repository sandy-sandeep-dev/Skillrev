def add_student():
    name = input("Enter student name: ")
    roll_number = input("Enter roll number: ")
    marks = input("Enter marks: ")

    with open("students.txt", "a") as file:
        file.write(f"{name},{roll_number},{marks}\n")

    print("Student record saved successfully!")


def display_students():
    try:
        with open("students.txt", "r") as file:
            records = file.readlines()

            if not records:
                print("No student records found.")
            else:
                print("\nStudent Records:")

                for record in records:
                    name, roll_number, marks = record.strip().split(",")
                    print(f"Name: {name} | Roll Number: {roll_number} | Marks: {marks}")

    except FileNotFoundError:
        print("No records file found. Add a student first.")


add_student()
display_students()
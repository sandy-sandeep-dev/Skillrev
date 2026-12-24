def calculate_average():
    try:
        total_subjects = int(input("Enter number of subjects: "))

        if total_subjects <= 0:
            raise ValueError("Number of subjects must be greater than zero.")

        total_marks = 0

        for i in range(total_subjects):
            marks = float(input(f"Enter marks for subject {i + 1}: "))

            if marks < 0 or marks > 100:
                raise ValueError("Marks must be between 0 and 100.")

            total_marks += marks

        average = total_marks / total_subjects

        print("Total Marks:", total_marks)
        print("Average Marks:", average)

    except ValueError as error:
        print("Invalid input:", error)

    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")

    finally:
        print("Result calculation completed.")


calculate_average()
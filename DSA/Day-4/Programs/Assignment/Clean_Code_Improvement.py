def calculate_average(marks):
    return sum(marks) / len(marks)

def check_result(average_marks):
    if average_marks >= 40:
        return "Pass"
    return "Fail"

def main():
    marks = []
    for subject_number in range(1, 4):
        subject_marks = float(
            input(f"Enter marks for subject {subject_number}: ")
        )
        marks.append(subject_marks)

    average_marks = calculate_average(marks)
    result = check_result(average_marks)
    print("\nStudent Result")
    print("--------------------")
    print(f"Average Marks: {average_marks:.2f}")
    print(f"Result: {result}")

if __name__ == "__main__":
    main()
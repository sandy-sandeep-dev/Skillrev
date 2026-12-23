class Employee:
    def __init__(self, name, employee_id, salary):
        self.name = name
        self.employee_id = employee_id
        self.salary = salary

    def display_details(self):
        print("Employee Name:", self.name)
        print("Employee ID:", self.employee_id)
        print("Salary:", self.salary)

    def calculate_annual_salary(self):
        return self.salary * 12

employee1 = Employee("Sandeep", 101, 30000)
employee1.display_details()
print("Annual Salary:", employee1.calculate_annual_salary())

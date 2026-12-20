class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.department)
        print("Salary:", self.calculate_salary())


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, salary, hra, da, bonus):
        super().__init__(emp_id, name, department, salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, rate, hours):
        super().__init__(emp_id, name, department, 0)
        self.rate = rate
        self.hours = hours

    def calculate_salary(self):
        return self.rate * self.hours


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance):
        super().__init__(emp_id, name, department, 0)
        self.stipend = stipend
        self.attendance = attendance

    def calculate_salary(self):
        return self.stipend * self.attendance / 100


employees = []

n = int(input("Enter number of employees: "))

for i in range(n):
    print("\n1. Full Time Employee")
    print("2. Part Time Employee")
    print("3. Intern")

    choice = int(input("Enter employee type: "))

    emp_id = input("Enter Employee ID: ")
    name = input("Enter Name: ")
    department = input("Enter Department: ")

    if choice == 1:
        salary = float(input("Enter Base Salary: "))
        hra = float(input("Enter HRA: "))
        da = float(input("Enter DA: "))
        bonus = float(input("Enter Bonus: "))

        emp = FullTimeEmployee(emp_id, name, department,
                               salary, hra, da, bonus)

    elif choice == 2:
        rate = float(input("Enter Hourly Rate: "))
        hours = float(input("Enter Hours Worked: "))

        emp = PartTimeEmployee(emp_id, name, department, rate, hours)

    elif choice == 3:
        stipend = float(input("Enter Stipend: "))
        attendance = float(input("Enter Attendance Percentage: "))

        emp = Intern(emp_id, name, department, stipend, attendance)

    else:
        print("Invalid choice!")
        continue

    employees.append(emp)


print("\n----- MONTHLY PAYROLL REPORT -----")

total = 0

for emp in employees:
    emp.display_info()
    salary = emp.calculate_salary()
    total += salary
    print("-------------------------")

print("Total Payroll Expenditure:", total)
# Employee Payroll System using OOP

# Base Class
class Employee:
    def __init__(self, emp_id, name):
        self.__emp_id = emp_id
        self.__name = name

    # Getter Methods
    def get_emp_id(self):
        return self.__emp_id

    def get_name(self):
        return self.__name

    # Polymorphism (will be overridden)
    def calculate_salary(self):
        pass

    def display(self):
        print("\nEmployee ID :", self.__emp_id)
        print("Employee Name :", self.__name)


# Derived Class - Full Time Employee
class FullTimeEmployee(Employee):

    def __init__(self, emp_id, name, monthly_salary):
        super().__init__(emp_id, name)
        self.monthly_salary = monthly_salary

    def calculate_salary(self):
        return self.monthly_salary

    def display(self):
        super().display()
        print("Employee Type : Full-Time")
        print("Monthly Salary : ₹", self.calculate_salary())


# Derived Class - Part Time Employee
class PartTimeEmployee(Employee):

    def __init__(self, emp_id, name, hours_worked, hourly_rate):
        super().__init__(emp_id, name)
        self.hours_worked = hours_worked
        self.hourly_rate = hourly_rate

    def calculate_salary(self):
        return self.hours_worked * self.hourly_rate

    def display(self):
        super().display()
        print("Employee Type : Part-Time")
        print("Hours Worked :", self.hours_worked)
        print("Hourly Rate : ₹", self.hourly_rate)
        print("Salary : ₹", self.calculate_salary())


# Payroll Management Class
class Payroll:

    def __init__(self):
        self.employees = []

    # Add Employee
    def add_employee(self):

        print("\n1. Full-Time Employee")
        print("2. Part-Time Employee")

        choice = input("Enter Choice: ")

        emp_id = input("Enter Employee ID: ")
        name = input("Enter Employee Name: ")

        if choice == "1":
            salary = float(input("Enter Monthly Salary: "))
            employee = FullTimeEmployee(emp_id, name, salary)

        elif choice == "2":
            hours = float(input("Enter Hours Worked: "))
            rate = float(input("Enter Hourly Rate: "))
            employee = PartTimeEmployee(emp_id, name, hours, rate)

        else:
            print("Invalid Choice.")
            return

        self.employees.append(employee)
        print("Employee Added Successfully.")

    # View Employees
    def view_employees(self):

        if len(self.employees) == 0:
            print("No Employees Found.")
            return

        print("\n===== Employee Details =====")

        for emp in self.employees:
            emp.display()

    # Search Employee
    def search_employee(self):

        emp_id = input("Enter Employee ID: ")

        for emp in self.employees:
            if emp.get_emp_id() == emp_id:
                emp.display()
                return

        print("Employee Not Found.")

    # Calculate Salary
    def calculate_salary(self):

        emp_id = input("Enter Employee ID: ")

        for emp in self.employees:
            if emp.get_emp_id() == emp_id:
                print("\nEmployee :", emp.get_name())
                print("Salary : ₹", emp.calculate_salary())
                return

        print("Employee Not Found.")

    # Delete Employee
    def delete_employee(self):

        emp_id = input("Enter Employee ID: ")

        for emp in self.employees:
            if emp.get_emp_id() == emp_id:
                self.employees.remove(emp)
                print("Employee Deleted Successfully.")
                return

        print("Employee Not Found.")


# Main Program

payroll = Payroll()

while True:

    print("\n========== EMPLOYEE PAYROLL SYSTEM ==========")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Search Employee")
    print("4. Calculate Salary")
    print("5. Delete Employee")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        payroll.add_employee()

    elif choice == "2":
        payroll.view_employees()

    elif choice == "3":
        payroll.search_employee()

    elif choice == "4":
        payroll.calculate_salary()

    elif choice == "5":
        payroll.delete_employee()

    elif choice == "6":
        print("Thank You!")
        break

    else:
        print("Invalid Choice.")
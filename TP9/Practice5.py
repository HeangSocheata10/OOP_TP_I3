class Employee:

    def __init__(self, employee_id, name, salary):
        self.employee_id = employee_id
        self.name = name
        self.salary = salary


class Department:

    def __init__(self, department_name):
        self.department_name = department_name
        self.employees = []

    def add_employee(self, employee):
        self.employees.append(employee)

    def remove_employee(self, employee_id):
        employee = self.find_employee(employee_id)

        if employee is not None:
            self.employees.remove(employee)
            print(employee.name, "removed successfully!")
        else:
            print("Employee not found!")

    def calculate_total_salary(self):
        total = 0

        for employee in self.employees:
            total += employee.salary

        return total

    def find_employee(self, employee_id):
        for employee in self.employees:
            if employee.employee_id == employee_id:
                return employee

        return None

    def show_employees(self):
        print("\nDepartment:", self.department_name)

        for employee in self.employees:
            print(
                employee.employee_id,
                employee.name,
                "$", employee.salary
            )

        print("Total Salary: $", self.calculate_total_salary())


class Company:

    def __init__(self, name):
        self.name = name
        self.departments = []

    def add_department(self, department):
        self.departments.append(department)

    def show_departments(self):
        print("Company:", self.name)

        for department in self.departments:
            department.show_employees()


# Create employees
e1 = Employee("E001", "Sytaa", 800)
e2 = Employee("E002", "Nich", 600)
e3 = Employee("E003", "Nou Nou", 500)

# Create department
it = Department("IT Department")

it.add_employee(e1)
it.add_employee(e2)
it.add_employee(e3)

# Create company
company = Company("ABC Company")

company.add_department(it)
company.show_departments()

# Find employee
employee = it.find_employee("E002")

if employee is not None:
    print("\nEmployee Found:", employee.name)
else:
    print("Employee not found!")

# Remove employee
it.remove_employee("E002")

it.show_employees()
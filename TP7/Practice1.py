class Employee:
    def __init__(self, name , salary):
        self.name = name
        self.salary = salary

    def display_info(self):
        print("Name: ", self.name)
        print("Salary: ", self.salary)
class Manager(Employee):
    def __init__(self, name , salary , department):
        super(). __init__ (name, salary)
        self.department = department

    def display_info(self):
        super().display_info()
        print("Department: ", self.department)

class Developer(Employee):
    def __init__ (self, name , salary  , programming_language):
        super().__init__(name , salary)
        self.programming_language = programming_language

    def display_info(self):
         super().display_info()
         print("Programming Langugae: ", self.programming_language)

manager=Manager("ASYTAA",1250,"Data Science")
developer= Developer("VISAL",700,"Python")

manager.display_info()
developer.display_info()




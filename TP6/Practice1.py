class Employee:
    def __init__(self,name,position,salary):
        self.__name=name
        self.__position=position
        self.__salary=salary
        self.set_salary(salary)
        
    """Getter"""
    def get_name(self):
        return self.__name
    def get_position(self):
        return self.__position
    def get_salary(self):
        return self.__salary
    def set_salary(self,salary):
        if salary<0:
            print("Error Salary cannot be Negative.")
        else:
            self.__salary
    def display_info(self):
        print("Employee Name : ",self.__name)
        print("Position : ",self.__position)
        print("Salary : ",self.__salary)
        
    def __str__(self):
        return  ("Employee Name : ",self.__name,
                "Position : ",self.__position,
                "Salary : ",self.__salary)
        
emp1=Employee("Visal","Lecturer ",800)
emp2=Employee("Dara","Developer",1000)
emp3=Employee("Cheata","Designer",700)

emp1.display_info()
   
emp2.display_info()

emp3.display_info()     

emp1.set_salary(-200)
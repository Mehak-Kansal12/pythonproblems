class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    def YearSalary(self):
        return self.salary*12
e1=Employee("Parth Jain",150)
e2=Employee("Mehak Kansal",1500000)
print(e1.name,"Yearly Salary is",e1.YearSalary())
print(e2.name,"Yearly Salary is",e2.YearSalary())
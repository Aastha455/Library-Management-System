import math
class  Employee:
    def __init__(self, salray):
        self.salary = salray
    
    def __add__(self, o):
        return Employee(self.salary+o.salary)


e1= Employee(10000)
e2 = Employee(20000)
# totalSalary = e1+e2
# e3 = e1.__add__(e2)                         
e3 = e1 + e2
e4 = e1+e2+e3                                       #(e1.__add__(e2)).__add__(e3)
print("Total salary is", e3.salary)

# print(e1)

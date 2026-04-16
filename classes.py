
# object

# car
#     color
#     name
#     speed
#     ...

#     start()
#     stop()
#     incSpeed()
#     ...

# student
#     name, fname, mname,add....

# Employee


class Student:
    def __init__(self):
        self.name = input('enter student name: ') 
        self.marks= input('enter student marks')
    def display(self):
        print("Student name is", self.name)
        print("Student marks are",self.marks)
s= Student()
s.display()

class car:
    def __init__(self):
        self.model = input('enter model: ')
        self.color = input('enter color: ')
    def show(self):
        print('car model is: ',self.model)
        print('color of car is: ',self.color)
c= car()
c.show()


class Employee:
    def __init__(self):
        self.name = input('enter employee name: ')
        self.id = input('enter id: ')
        self.salary = float(input('Enter salary: '))
    def display(self):
        print('name of employee is: ',self.name)
        print('employee id is: ',self.id)
        print('salary of employee is: ',self.salary)
    def incSalary(self):
        self.incsalary= float(input('enter amount to be increased: '))
        self.incsalary += self.salary
    def view(self):
        print('name of employee is: ',self.name)
        print('employee id is: ',self.id)
        print('increased salary of employee is: ',self.incsalary)
e=Employee()
e.display()
e.incSalary()
e.view()


import math
class circle:
    def __init__(self,radius=1):
        self.radius = radius

    def getparameter(self):
        return 2 *self.radius * math.pi
    
    def getarea(self):
        return math.pi * self.radius * self.radius
    
    def setradius(self,radius):
        self.radius = radius
c=circle(5)
print(c.radius)
print(c.getparameter())
print(c.getarea())


class Account:
    def __init__(self):
        self.name=input('enter name: ')
        self.acno = input('enter your account number: ')
        self.balance = int(input('enter balance: '))
    def deposit(self):
        damount = int(input('\nenter amount to be deposited: '))
        self.afdbal= self.balance + damount
        print('\nbalance after deposit: ',self.afdbal)
    def withdraw(self):
        wamount = int(input('\nenter amount to be withdraw: '))
        if self.afdbal >= wamount:
            afwbal= self.afdbal - wamount
        else: 
            print('\ninsufficient balance') 
        print('balance after withdrawl: ',afwbal)
    def display(self):
        print('\nname of account owner is: ',self.name)
        print('account number is: ',self.acno)                
a=Account()
a.deposit()
a.withdraw()
a.display()



    
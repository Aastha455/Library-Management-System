class BasicInformation:
    def __init__(self,name,rollno):
        self.name = name
        self.rollno = rollno
    def displayInformation(self):
        print('name is', self.name)
        print('roll no is', self.rollno)

class Marks(BasicInformation):
    def __init__(self, name, rollno,m1,m2):
        BasicInformation.__init__(self,name,rollno)
        self.m1 = m1
        self.m2 = m2
    def displayMarks(self):
        print('marks are',self.m1,self.m2)

class Student(Marks):
    def __init__(self,name,rollno,m1,m2):
        Marks.__init__(self,name,rollno,m1,m2)
        self.total = self.getTotal()
    def getTotal(self):
        return self.m1 + self.m2
    def displayStudent(self):
        self.displayInformation()
        self.displayMarks()
        print('total is',self.total)
        
if __name__=='__main__':
    student = Student("abc",111,'6','78')
    student.displayStudent()
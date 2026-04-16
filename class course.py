class course:
    def __init__(self,coursename):
        self.coursename=coursename
        self.students=[]
        self.number_of_students=0

    def add_student(self, student):
        if self.number_of_students<10:
           self.students.append(student)
           self.number_of_students+=1
           return ("student added")
        else:
           print("batch is full")
    def show_students (self):
        return('students are: ',self.students)
        
    def is_available(self):
        check_name=input('enter student name to check:')
        if check_name in self.students:
            return('student name is available')
        else:
            return('student is unavailable')     

    # def __getitem__(self,i):
    #     return self.students[i]
    
    # def __setitem__(self,k,v):
    #     self.students[k]= v

    # def __contain__(self,check_name):
    #     return check_name in self.students

    def menu(self):
        print('select 1 to add student')
        print('select 2 to show students')
        print('select 3 to check if a selected student is available in the list')
        print('Press 4 to exit')
        ch=int(input('now enter your choice '))
        loopStatus=True
        match ch:
            case 1:
                c.add_student("a")
                c.add_student("b")
                c.add_student("c")
                c.add_student("d")
                c.add_student("e")
                c.add_student("f")
                c.add_student("g")
            case 2:         
               print(c.show_students())
            case 3:         
                print(c.is_available())
            case 4:
                loopStatus = False
            case _:
                print("Invalid choice, try any other option")    
c=course("Java")
#print(c.menu())
c.add_student("ABC")
#c.add_student("XUZ")
c.is_available()
print(c.show_students())
#print(c[1])
#c[1]="xyz"
print("is available ?", ABC in c)
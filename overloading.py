
# s1='washington\t'
# s2='california\t'      
# print('the first character in s1 is',s1[0])
# print(s1[3])
# print('s1 + s2 is',s1 + s2)
# print('s1 < s2 ?',s1 < s2)
# print('s2 < s1 ?',s2 > s1)
# print('is w in s1?','w' in s1)
# print('is w in s1?',s1.__contains__('w'))
# print('the length of s1 is',len(s1))
print('after multiplying the two',s1.__mul__(3))

class student:
    def __init__(self):
        self.s1='washington'
        self.s2='california'
    def display(self):
        print('the first character in s1 is',self.s1.__getitem__(0))
        print(self.s1.__getitem__(3))
        print('s1 + s2 is',self.s1.__add__(self.s2))
        print('s1 < s2 ?',self.s1.__lt__(self.s2))
        print('s2 < s1 ?',self.s2.__gt__(self.s1))
        print('Is w in s1?',self.s1.__contains__('w'))
        print('the length of s1 is',(self.s1).__len__())
        print('the length of s1 is',(self.s2).__len__())
        print(self.s1.__cmp__(self.s2)) >=0
        print('after multiplying the two',self.s1.__mul__(3))
s=student()
s.display()

# i=3
# j=4
# i.__add__(j)
# i+j

# print(x.__str__())
# print(str(x))

# a=1;b=2;c=3;d=4
# print(a,b,c,d.__cmp__(a,b,c,d))



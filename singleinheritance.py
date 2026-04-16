class shape:
    def __init__(self):
        self.length=float(input('enter length: '))
        self.breadth=float(input('enter breadth: '))
    def display(self):
        print('length',self.length)
        print('breadth',self.breadth)

class rectangle(shape):
    def __init__(self):
        shape.__init__(self)
        self.area=0
    def computeArea(self):
        self.area =self.length * self.breadth
        print('area of rectangle: ',self.area)

if __name__=='__main__':
    r1=rectangle()
    r1.display()
    r1.computeArea()

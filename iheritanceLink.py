import shape from singleinheritance
class square(shape):
    def __init__(self):
        shape.__init__(self)
        self.area=0
    def computeArea(self):
        self.area = self.length ** 4
        print('area of square: ',self.area)

if __name__=='__main__':
    r1=square()
    r1.display()
    r1.computeArea()
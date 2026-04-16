# either    try except finally  sequence            will execute 
# or        try else finally    if no exception     will execute
'''
def main():
    try:
        num1,num2 = eval(input('enter two numbers,seperated by a comma:'))
        result = num1 / num2
        print('result is', result)
    
    except ZeroDivisionError:
        print('division by zero')
    except SyntaxError:
        print('a comma may be missing')
    except:
        print('something wrong in input')
    else:
        print('no exeption')
    finally:
        print('the finally clause is executed')
main()

class abcd:
    def __init__(self):
        raise ExceptionClass

ex=RuntimeError

def Area(radius):
    if radius < 0:
        raise RuntimeError ('nagative vlue not allowed')
    else:
        return (22.7/7.0)*radius*radius
radius = eval(input('enter rdius'))
try:
    print('area is', Area(radius))
except RuntimeError:
    print('invalid radius')
'''


class InvalidRadiusException(RuntimeError): 
    def __init__(self,radius):
        super().__init__()
        self.radius = radius
    def __str__(self):
        return "radius" + str(self,radius) + "not allowed"
def Area(radius):
    if radius < 0:
        raise InvalidRadiusException(radius)
    else:
        return(22.0/7.0)*radius*radius
radius = eval(input('enter radius'))
try:
    print('area is',Area(radius))
except InvalidRadiusException as ex:
    print(ex)

''' 
try:
    list = 10*[0]
    x=list[10]
    print('done')
except IndexError:
    print('index out of bound')
else:
    print('nothing is wrong')
finally:
    print('finally we are here')
print('continue')


def main():
    try:
        f()
        print('after the funcion call')
    except ZeroDivisionError:
        print('divided by zero')
    except:
        print('exception')
def f():
    print(1/4)
main()


def main():
    try:
        f()
        print('after the funcion call')
    except IndexError:
        print('index out of bound')
    except:
        print('exception in main')
def f():
    try:
        s='abc'
        print(s[3])
    except ZeroDivisionError:
        print('divided by zero')
main()
'''
'''
def mydecor(func):
    def wrapperfunction():
        print('decor called')
        func()
    return wrapperfunction
@mydecor
def function():
    print('function called')
if __name__=='__main__':
    print('main called')
    function()
'''
def myDecor(func):
    def wrapperfunction(a,b):
        print('decor called')
        try:
            quotient = func(a,b)
            return quotient
        except:
            return('cannot divided by zero')
    return wrapperfunction
@myDecor
def Divide(a,b):
    return a/b
if __name__=='__main__':
    print ('main called')
    print(Divide(76,10))
    print(Divide(76,0))
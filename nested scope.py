a=7                         #global
def my_fun():
    a+=1
    print(a)                #local

def resetGlobal():
    global a, b
    b=99
    a=7
    print("In function", a)

a+=1
a+=1
print(a)
resetGlobal()
print(b)
print(a)
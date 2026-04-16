x=5
def fun1():
    x=4
    def fun2():
        nonlocal x
        x=8
        print('fun2',x)
    print('bef fun1',x)
    fun2()
    print('af fun1',x)
fun1()
print('main',x)
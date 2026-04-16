def function_one():
    a=5
    def function_two():
        b=3
        print('b=',b)
        print('a=',a)
    function_two()
    print(a)
function_one()
def fact(n):
    f=1
    while(n>0):
        f=f*n
        n-=1
    return f
def even_odd(n):
    if(n%2==0):
        print('even number')
    else:
        print('odd number')

# print(__name__)
if __name__ == '__main__':
    print(fact(5))
    even_odd(9)

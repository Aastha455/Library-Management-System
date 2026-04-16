# wap to find all mersenne prime and displays the output as: 2**p-1
def isprime(num):
    d=2
    while d<=num//2:
        if num %d == 0:
            return False
        d+=1
    else:
        return True
n=int(input("enter a number: "))
for i in range (1,n+1):
    if isprime(i) and isprime(2**i-1):
        print(i, '\t' ,2**i+1)
def isprime(num):
    d=2
    while d<=num//2:
        if num %d == 0:
            return False
        d+=1
    else:
        return True
n=1000
for i in range (1,n+1):
    if isprime(i) and isprime(i+2):
        print(i, '\t' ,i+2)

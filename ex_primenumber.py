def isprime(num):
    d=2
    while d<=num//2:
        if num %d == 0:
            return False
        d+=1
    else:
        return True
if __name__=='__main__':
    num=int(input('enter range: '))
    for n in range(1,num+1):
        if isprime(n):
            print(n, end=' ')



    
        


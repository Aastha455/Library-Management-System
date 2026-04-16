def prime_number(n):
    d=2
    while d<=n//2:
        if n%2==0:
            print('not prime')
            break
        d+=1 
    else:
        print('prime number')
        
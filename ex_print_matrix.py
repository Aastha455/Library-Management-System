import random        
def printmatrix(n):
    list1=[]
    for i in range(n):
        e=[]
        for j in range(n):
            el=int(random.uniform(0,2))
            e.append(el)
        list1.append(e)
    return list1
n=int(input('enter number:'))
l=printmatrix(n)
for r in l:
    for c in r:  
        print(c,end='  ')
    print()
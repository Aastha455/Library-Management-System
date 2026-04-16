def addition(*num):
    s=0
    for n in num:
        s=s+n
    return s
print('addition is', addition(4,2,6,9,8,7))
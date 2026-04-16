def sum_list(L):  
    print(L)
    if not L:
        return 0
    else:
        return L[0] + sum_list(L[1:])
print(sum_list([1,2,3,4,5]))                                  
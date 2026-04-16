'''counters=[1,2,3,4]
updated=[]
for x in counters:
    updated.append (x+10)
print(updated)


def inc(x):
    return x+10
counters=[2,3,4,5]
print(list(map(inc,counters)))

counters=[2,3,4,5]
print(list(map((lambda x: x+3), counters)))
'''

pow(3,4)
print(list(map(pow,[1,2,3],[2,3,4])))

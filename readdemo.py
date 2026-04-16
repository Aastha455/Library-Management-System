print('using read() function')
with open('data.py','r') as op:
    print(op.read())
    op.close

print('/n using read(size) function')
with open('data.py','r') as op:
    print(op.read(10))
    op.close

print('/n using read(size) function')
with open('data.py','r') as op:
    print(op.readline())
    print(op.readline())
    op.close

print('/n using read(size) function')
with open('data.py','r') as op:
    print(op.readlines())
    op.close

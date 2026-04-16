import json
numbers=[2,3,4,6,8,6]
filename='numbers.json'
with open(filename,'w') as wp:
    json.dump(numbers,wp)
    wp.close()
filename='numbers.json'
with open(filename) as op:
    numbers=json.load(op)
    op.close()
print(numbers)
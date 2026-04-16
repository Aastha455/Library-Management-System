with open('data.py','w') as fp:
    fp.write('this is first line\n')
    fp.write('this is second line\n')
    fp.write('this is third line')
    fp.close()
print('data saved successfully')
import os.path
if os.path.isfile('data.py'):
    print('data.py exists')

# with open('doc_string.py','r') as fp:
#     fp.close()
# print('file opened successfully')  
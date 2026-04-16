import re
line='this is a line'
x=re.search("is a",line)
if x:
    print('yes')
else:
    print('no')

\b
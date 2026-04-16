import os.path
import sys
f1=input('enter a source file:').strip()
f2=input('enter a target file:').strip()
if os.path.isfile(f2):
    print(f2 + "already exist")
    sys.exit()
infile = open(f1, "r")
outfile = open(f2,"w")
countline= countchar=0
for line in infile:
    countline +=1
    countchar += len(line)
    outfile.write(line)
print(countline,'lines and', countchar,' chars copied')
infile.close()
outfile.close()
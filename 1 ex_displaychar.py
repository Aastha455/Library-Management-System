def printChar(ch1,ch2,numberperline):
    count=1
    for c in range(ord(ch1),ord(ch2)+1):
        if count==numberperline:
            print(chr(c))
            count=1
        else:
            print(chr(c), end='  ')
            count+=1   
ch1='1'
ch2='Z'
numberperline=10
printChar(ch1,ch2,numberperline)
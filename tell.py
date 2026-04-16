with open('data.txt','r') as fp:
    print('cursor location is:',fp.tell())
    print(fp.readline(),end=' ')
    print('now cursor location is:',fp.tell())
    print(fp.readline(),end=' ')
    print('now cursor location is:',fp.tell())
    print(fp.readline(),end=' ')
    print('\nnow cursor location is:',fp.tell())
    fp.close()
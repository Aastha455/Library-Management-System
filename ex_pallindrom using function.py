def reverse(number):
    return int(str(number)[::-1])
def is_palindrom(number):
    return number == reverse(number)
        
number=int(input('enter number:'))
if is_palindrom(number):
    print ('is palindrom')
else:
    print('not pallindrom')                                                                                                               
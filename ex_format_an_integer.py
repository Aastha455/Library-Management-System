def format_number(number,width): 
    while True:
        if (len(str(number))<width): 
            number= '0' + str(number)
        else:
            break
    return number
number=input('enter a number: ')
width=int(input('enter width of number: '))
print(format_number(number,width))
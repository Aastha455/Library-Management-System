import json
d={}
an = 101
loopStatus = True
def menu():
    print('select 1 to open account')
    print('select 2 to show balance')
    print('select 3 to deposit amount')
    print('select 4 to withdrow amount')
    print('select 5 to show all account')
    print('Press 6 to exit')

def write_to_file():
    filename='data.json'
    with open(filename,'w') as fp:
        json.dump(d,fp)
        fp.close()
def read_to_file():
    global d
    filename='data.json'
    with open(filename,'r')as fp:
        d= json.load(fp)
        fp.close()

read_to_file()
an = int(max(d.keys()))+1

while loopStatus:
    menu()
    ch=input('now enter your choice ')
    match ch:
        case '1':
            name=input('enter name: ')
            amount=int(input('enter amount: '))
            d[an] = {'name': name, 'balance': amount}
            write_to_file()
            print('Your account has been opened and your account number is ', an)
            an+=1
            print(d)
        case '2':
            accno=int(input('enter account numer: '))
            read_to_file()
            if accno in d:
                print('balance is',d[accno]['balance'])
            else:
                print('Invalid account number, account number does not exists')
        case '3':
            accno=int(input('enter account number: '))
            if accno in d:
                amount=int(input('enter amount'))
                d[accno]['balance']+=amount
                print('balance is',d[accno]['balance'])
                write_to_file()
            else:
                print('Invalid account number, account number does not exists')
        case '4':
            accno=int(input('enter account number: '))
            if accno in d:
                amount=int(input('enter amount'))
                if amount<=(d[accno]['balance']):
                    d[accno]['balance']-=amount
                    print('balance is',d[accno]['balance'])
                    write_to_file()
                else:
                    print('Insufficient amount')
            else: 
                print('Invalid account number, account number does not exists')
        case '5':
            i=1
            if d == {}:
                print("No record found")
            else:
                read_to_file()
                for a in d:
                    print(f'Account {i} is: ')
                    print('Name is', d[a]['name'])
                    print('Balance is', d[a]['balance'])
                    print()
                    i+=1
        case '6':
            loopStatus = False
        case _:
            print("Invalid choice, try any following option")
import pickle
outfile=open('number.dat','wb')
data=eval(input('enter an integer (the input ends if it is 0): '))
while data!=0:
    pickle.dump(data,outfile)
    data=eval(input('enter an integer (the input ends if it is 0): '))
outfile.close()
infile=open('number.dat',"rb")
end_of_file=False
while not end_of_file:
    try:
        print(pickle.load(infile), end=' ')
    except EOFError:
        end_of_file=True
infile.close()
print('\nAll objects are read')
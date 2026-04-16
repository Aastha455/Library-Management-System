from tkinter import *
window = Tk()
label = Label(window, text = 'welcome to python')
button = Button(window, text='click me')
label.pack()
button.pack()
window.mainloop()

from tkinter import *
def processOK():
    s=0
    for r in range(1,6):
        for n in range(s):
            print(end='  ')
        s+=1
        for c in range(r,6):
            print(c,end=' ')
        print() 
def processCancel():
    d=5;e=6
    f=d-e
    print(f)
window = Tk()
btOK= Button(window, text='OK',fg='red',command=processOK)
btCancel= Button(window, text='Cancel',bg='yellow',command=processCancel)
btOK.pack()
btCancel.pack()
window.mainloop()

from tkinter import *
class ProcessEvent:
    def __init__(self):
        window = Tk()
        btOK= Button(window, text='OK',fg='red',command=self.processOK)
        btCancel= Button(window, text='Cancel',bg='yellow',command=self.processCancel)
        btOK.pack()
        btCancel.pack()
        window.mainloop()
    def processOK(self):
        print('ok is clicked')
    def processCancel(self):
        print('cancel is clicked')
ProcessEvent()


from tkinter import*
class WidgetDemo:
    def __init__(self):
        window=Tk()
        window.title('widgets demo')
        frame1 = Frame(window)
        frame1.pack()
        self.v1 = IntVar()
        cbtBold = Checkbutton(frame1,text='Bold',variable=self.v1,command=self.processCheckbutton)
        self.v2 = IntVar()
        rbRed = Radiobutton(frame1,text='Red',variable=self.v2,value=1,command=self.processRadiobutton)
        rbYellow = Radiobutton(frame1,text='Yellow',variable=self.v2,value=2,command=self.processRadiobutton)
        cbtBold.grid(row=1,column=1)
        rbRed.grid(row=1,column=2)
        rbYellow.grid(row=1,column=3)
        
        frame2=Frame(window)
        frame2.pack()
        label = Label(frame2, text = 'enter your name')
        self.name=StringVar()
        entryName = Entry(frame2,textvariable=self.name)
        btGetName=Button(frame2,text='GetName',command=self.processButton)
        message=Message(frame2,text='it is a wdgets demo')
        label.grid(row=1,column=1)
        entryName.grid(row=1,column=2)
        btGetName.grid(row=1,column=3)
        message.grid(row=1,column=4)
        
        text=Text(window)
        text.pack()
        text.insert(END,'Tip\nthe best way to learn tkinter is to read')
        text.insert(END,'these carefully designed examples and use them')
        text.insert(END,'to create your applications')
        window.mainloop()
    def processCheckbutton(self):
        print('check button is'+('checked'if self.v1.get() == 1 else'unchecked'))
    def processRadiobutton(self):
        print(('Red'if self.v2.get() == 1 else 'yellow') + 'is selected')
    def processButton(self):
        print('your name is'+ self.name.get())
obj = WidgetDemo()


from tkinter import*
class ChangeLabel:
    def __init__(self):
        self.window = Tk()
        self.window.title('home')
        self.window.geometry('300*300+0+0')
        self.e1=Entry(self.window)
        self.e1.pack()
        self.btn=Button(self.window,text='ChangeLabel',command=self.clickToChange)
        self.btn.pack()
        self.lbl = Label(self.window,text='Greeting')
        self.lbl.pack()
        self.window.mainloop()
    def clickToChange(self):
        self.lbl['text']=self.e1.get()
if __name__=='__main__':
    obj=ChangeLabel()

from tkinter import *
class GridManagerDemo:
    window=Tk()
    window.title('Grid Manager Demo')
    message= Message(window,text = 'enter your first and last name in the space provided')
    message.grid(row=1,column=1,rowspan=4,columnspan=2)
    Label(window,text='first name:').grid(row=1,column=3)
    Entry(window).grid(row=1,column=4,padx=5,pady=5)
    Label(window,text='last name: ').grid(row=2,column=3)
    Entry(window).grid(row=2,column=4)
    Button(window,text='Get Name').grid(row=3,padx=5,pady=5,column=4,sticky=E)
    window.mainloop()
GridManagerDemo()
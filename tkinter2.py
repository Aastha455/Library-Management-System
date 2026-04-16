'''
# pack manager
from tkinter import *
class PackManagerDemo:
    def __init__(self):
        window = Tk()
        window.title('pack manager demo')
        Label(window, text='Blue',bg= 'blue').pack(side=LEFT)
        Label(window, text='Red',bg= 'red').pack(fill=BOTH,expand=1,side=LEFT)
        Label(window, text='Green',bg= 'green').pack(fill=BOTH,side=LEFT)
        window.mainloop()
PackManagerDemo()

# Place Manager
from tkinter import *
class PlaceManagerDemo:
    def __init__(self):
        window = Tk()
        window.title('place manager demo')
        Label(window, text='Blue',bg= 'blue').place(x=20,y=20)
        Label(window, text='Red',bg= 'red').place(x=50,y=50)
        Label(window, text='Green',bg= 'green').place(x=80,y=80)
        window.mainloop()
PlaceManagerDemo()

# Menus
from tkinter import *
class MenuDemo:
    def __init__(self):
        window = Tk()
        window.title('menu demo')
        menubar = Menu(window)
        window.config(menu=menubar)
        operationMenu= Menu(menubar)
        menubar.add_cascade(label = 'operation',menu=operationMenu)
        operationMenu.add_command(label = 'Add',command = self.add)
        operationMenu.add_command(label = 'Subtract',command= self.subtract)
        operationMenu.add_separator()
        operationMenu.add_command(label = 'Multipy',command=self.multiply)
        operationMenu.add_command(label = 'divide',command=self.divide)
        
        exitmenu= Menu(menubar)
        menubar.add_cascade(label='Exit',menu = exitmenu)
        exitmenu.add_command(label='Quit',command= window.quit)

        frame1= Frame(window)
        frame1.grid(row=0,column=0,pady=10)
        Label(frame1,text='Number1: ').pack(side=LEFT)
        self.v1=StringVar()
        Entry(frame1,width=5,textvariable= self.v1,justify=RIGHT).pack(side=LEFT)

        Label(frame1,text='Number2: ').pack(side=LEFT)
        self.v2=StringVar()
        Entry(frame1,width=5,textvariable= self.v2,justify=RIGHT).pack(side=LEFT)
        Label(frame1,text='Result: ').pack(side=LEFT)
        self.v3=StringVar()
        Entry(frame1,width=5,textvariable= self.v3,justify=RIGHT).pack(side=LEFT)
        window.mainloop()

    def add(self):
        self.v3.set(eval(self.v1.get())+ eval(self.v2.get()))
    def subtract(self):
        self.v3.set(eval(self.v1.get())- eval(self.v2.get()))
    def multiply(self):
        self.v3.set(eval(self.v1.get())* eval(self.v2.get()))
    def divide(self):
        self.v3.set(eval(self.v1.get())/ eval(self.v2.get()))
MenuDemo()
'''
from tkinter import *
class PopMenuDemo:
    def __init__(self):
        window = Tk()
        window.title('popup menu demo')
        self.menu=Menu(window, tearoff = 0)
        self.menu.add_command(label = 'draw a line')
        self.menu.add_command(label = 'draw an oval')
        self.menu.add_command(label = 'draw an rectangle')
        self.menu.add_command(label = 'clear')
        window.bind('<Button-3>',self.popup)
        window.mainloop()
    def popup(self,event):
        self.menu.post(event.x_root,event.y_root)
PopMenuDemo()

from tkinter import *
class MouseKeyEventDemo:
    def __init__(self):
        window = Tk()
        window.title('EVENT DEMO')
        canvas = Canvas(window,bg = 'white',width=200,height=100)
        canvas.pack()
        canvas.bind('<Button-1>',self.processMouseEvent)
        canvas.bind('<Key>',self.processKeyEvent)
        canvas.focus_set()
        window.mainloop()
    def processMouseEvent(self,event):
        print('clicked at',event.x,event.y)
        print('position in screen', event.x_root,event.y_root)
        print('which button is clicked?',event.num)
    def processKeyEvent(self,event):
        print('Keysym?',event.keysym)
        print('char?', event.char)
        print('Keycode?',event.keycode)
MouseKeyEventDemo()
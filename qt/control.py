from PyQt5 import QtCore, QtGui, QtWidgets
import sys
import window as ui
import HandleDatabase as db
from PyQt5.QtWidgets import QMessageBox
from PyQt5.QtWidgets import * 
from datetime import date, datetime, timedelta

class Control:
    def __init__(self):
        app = QtWidgets.QApplication(sys.argv)
        MainWindow = QtWidgets.QMainWindow()
        self.ui = ui.Ui_MainWindow()
        self.ui.setupUi(MainWindow)
        MainWindow.show()

        self.datab = db.Mydb()
        self.db = db.library()
        self.updatecombobox()
        self.ui.pushButton_4.clicked.connect(self.showSignup)
        self.ui.pushButton_6.clicked.connect(self.showLogin)
        self.ui.pushButton_3.clicked.connect(self.forgetpassword)
        self.ui.pushButton_5.clicked.connect(self.showLoginAgain)
        self.ui.pushButton_7.clicked.connect(self.updatepassword)
        self.ui.pushButton_2.clicked.connect(self.handleSignup)
        self.ui.pushButton.clicked.connect(self.loginpage)
        self.ui.pushButton_24.clicked.connect(self.dashboard)
        self.ui.pushButton_22.clicked.connect(self.books)
        self.ui.pushButton_23.clicked.connect(self.users)
        self.ui.pushButton_13.clicked.connect(self.addacategory)
        self.ui.pushButton_29.clicked.connect(self.addabook)
        self.ui.pushButton_28.clicked.connect(self.updateabook)
        self.ui.pushButton_33.clicked.connect(self.updatebutton)
        self.ui.pushButton_27.clicked.connect(self.deleteabook)
        self.ui.pushButton_35.clicked.connect(self.deletebookbutton)
        self.ui.pushButton_21.clicked.connect(self.stockavailable)
        self.ui.pushButton_37.clicked.connect(self.stock)
        self.ui.pushButton_32.clicked.connect(self.addcategorybutton)
        self.ui.pushButton_30.clicked.connect(self.addbookbutton)
        self.ui.pushButton_11.clicked.connect(self.alloweduserbutton)
        self.ui.pushButton_14.clicked.connect(self.addnewuser)
        self.ui.pushButton_15.clicked.connect(self.adduserbutton)
        self.ui.pushButton_12.clicked.connect(self.deleteauser)
        self.ui.pushButton_18.clicked.connect(self.deleteuserbutton)
        self.ui.pushButton_16.clicked.connect(self.showbookwindow)
        self.ui.pushButton_25.clicked.connect(self.issuewindow)
        self.ui.pushButton_20.clicked.connect(self.borrowbutton)
        self.ui.pushButton_26.clicked.connect(self.duenotification)
        self.ui.pushButton_42.clicked.connect(self.notifybutton)
        self.ui.pushButton_38.clicked.connect(self.buybook)
        self.ui.pushButton_48.clicked.connect(self.gobutton)  
        self.ui.pushButton_44.clicked.connect(self.returnbook)  
        self.ui.pushButton_50.clicked.connect(self.returnbutton)  
        self.ui.pushButton_51.clicked.connect(self.totalbooks)  
        self.ui.pushButton_52.clicked.connect(self.totalregsterdusers)  
        self.ui.pushButton_17.clicked.connect(self.totalbooksissued)  
        self.ui.pushButton_46.clicked.connect(self.overduebooks)  
        self.ui.pushButton_49.clicked.connect(self.issuedvsreturned)  
        self.ui.pushButton_53.clicked.connect(self.backtodashboard)  
        self.ui.pushButton_41.clicked.connect(self.userlogout)   
        self.ui.pushButton_45.clicked.connect(self.adminlogout)   
        
              
        sys.exit(app.exec_())

    def showSignup(self):
        self.ui.stackedWidget_2.setCurrentWidget(self.ui.page)
    def showLogin(self):
        self.ui.stackedWidget_2.setCurrentWidget(self.ui.stackedWidget_2Page1)
    def forgetpassword(self):
        self.ui.stackedWidget_2.setCurrentWidget(self.ui.page_2)
    def showLoginAgain(self):
        self.ui.stackedWidget_2.setCurrentWidget(self.ui.stackedWidget_2Page1)
    def updatepassword(self):
        username= self.ui.lineEdit_3.text()
        mobileno= self.ui.lineEdit_4.text()
        password= self.ui.lineEdit_9.text()
        repassword= self.ui.lineEdit_10.text()
        if username!="" and mobileno!="" and password!=""and repassword!="":
            if len(mobileno) == 10:
                if password==repassword:
                    status= self.datab.forgetpass(username=username, mobileno=mobileno, password=password )
                    if status == 1:
                        QMessageBox.information(None, "Success","password updated")
                    else:
                        QMessageBox.information(None, "Success","Something went wrong")
                else:
                    QMessageBox.information(None, "Info","password does not match with repassword")
            else:
                QMessageBox.information(None, "Info","Mobile no. must be a 10 digit number")    
        else:
            QMessageBox.information(None, "Info","Incomplete information")
      
    def handleSignup(self):
        username = self.ui.lineEdit_5.text()
        usertype = self.ui.comboBox_2.currentText()
        email = self.ui.lineEdit_6.text()
        mobileno = self.ui.lineEdit_11.text()
        password = self.ui.lineEdit_7.text()
        repassword = self.ui.lineEdit_8.text()
        if username!="" and mobileno!="" and password!="" and repassword!=""and usertype!=""and email!="" and usertype!="Select User Type":
            if len(mobileno) == 10:
                if password == repassword:
                    status = self.datab.addUser(username=username,usertype=usertype ,email=email, mobileno = mobileno, password=password )
                    if status == 1:
                        QMessageBox.information(None, "Success","User Created")
                        print('User created')
                        self.ui.lineEdit_5.setText("")
                    else:
                        QMessageBox.information(None, "Success","User already exist")
                        print("user already exist")
                else:
                    QMessageBox.information(None,"Success","Password dose not match, re-enter password")
            else:
                QMessageBox.information(None, "Info","Mobile no. must be a 10 digit number")    
        else:
            QMessageBox.information(None, "Info","Incomplete information")
            
    def loginpage(self):
        global username
        usertype = self.ui.comboBox.currentText()
        username = self.ui.lineEdit.text()
        password = self.ui.lineEdit_2.text()
        if username!="" and usertype!="" and password!=""and usertype!="Select User Type":
            status = self.datab.validateUser(usertype=usertype, username=username, password=password)
            self.username = username
            if status == 1:
                QMessageBox.information(None,"Success","Login successful")
                if usertype == 'User':
                    self.ui.stackedWidget_4.setCurrentWidget (self.ui.page_6)
                elif usertype == 'Admin':
                    self.ui.stackedWidget_4.setCurrentWidget (self.ui.page_5)
            else:
                QMessageBox.information(None,"Success","User doesot exist")
        else:
            QMessageBox.information(None, "Info","Incomplete information")

    def dashboard(self):
        self.ui.stackedWidget.setCurrentWidget(self.ui.page_11)
    def users(self):
        self.ui.stackedWidget.setCurrentWidget(self.ui.page_12)
    def books(self):
        self.ui.stackedWidget.setCurrentWidget(self.ui.stackedWidgetPage1_2)
    def addacategory(self):
        self.ui.stackedWidget_3.setCurrentWidget(self.ui.page_14)
    def addabook(self):
        self.ui.stackedWidget_3.setCurrentWidget(self.ui.page_13)
        self.updatecombobox()
    def updatecombobox(self):
        status= self.db.categorylist()
        self.ui.comboBox_3.clear()
        self.ui.comboBox_3.addItems(status)
        print(status)
    def addbookbutton(self):
        cname= self.ui.comboBox_3.currentText()
        bname= self.ui.lineEdit_24.text()
        author= self.ui.lineEdit_25.text()
        instock= self.ui.lineEdit_39.text()
        amount= self.ui.lineEdit_26.text()
        if cname!="" and bname!="" and author!=""and instock!="" and amount!="":
            status= self.db.addbook(cname=cname, bname=bname, author=author, instock=instock, amount=amount)
            if status== 1:
                QMessageBox.information(None,"Success","Book added")
            else:
                QMessageBox.information(None,"Info","Book already exist")
            self.updatecombobox()
        else:
            QMessageBox.information(None, "Info","Incomplete information")
            
    def updateabook(self):
        self.ui.stackedWidget_3.setCurrentWidget(self.ui.page_7)
    def updatebutton(self):
        bname= self.ui.lineEdit_29.text()
        instock= self.ui.lineEdit_30.text()
        amount= self.ui.lineEdit_16.text()
        if bname!="" and instock!="" and amount!="":
            status= self.db.updatebook(bname=bname, instock=instock,amount=amount)
            if status==1:
                QMessageBox.information(None,"Success","Book updated")
            else:
                QMessageBox.information(None,"Info","No update")
        else:
            QMessageBox.information(None, "Info","Incomplete information")
    
    def deleteabook(self):
        self.ui.stackedWidget_3.setCurrentWidget(self.ui.page_8)
    def deletebookbutton(self):
        bname= self.ui.lineEdit_32.text()
        author= self.ui.lineEdit_31.text()
        if bname!="" and author!="":
            status= self.db.deletebook(bname=bname, author=author)
            if status==1:
                QMessageBox.information(None,"Success","Book deleted")
            else:
                QMessageBox.information(None,"Info","No deletion")
        else:
            QMessageBox.information(None, "Info","Incomplete information")

    def stockavailable(self):
        self.ui.stackedWidget_3.setCurrentWidget(self.ui.page_9)
    def stock(self):
        bname= self.ui.lineEdit_34.text()
        author= self.ui.lineEdit_33.text()
        if bname!="" and author!="":
            result= self.db.stockleft(bname=bname, author=author)
            "result is"
            print(result)
            QMessageBox.information(None,"Success",f"Available stock is = {result}")
        else:
            QMessageBox.information(None, "Info","Incomplete information")    
        
    def addcategorybutton(self):
        cname = self.ui.lineEdit_27.text()
        if cname!="":
            status= self.db.addcategory(cname=cname)
            if status==1:
                QMessageBox.information(None,"Success","Category added")
            else:
                QMessageBox.information(None,"Info","Category already exist")
        else:
            QMessageBox.information(None, "Info","Incomplete information")    
        
    def addnewuser(self):
        self.ui.stackedWidget_5.setCurrentWidget(self.ui.page_15)
    def adduserbutton(self):
        username= self.ui.lineEdit_13.text()
        email= self.ui.lineEdit_14.text()
        mobileno= self.ui.lineEdit_15.text()
        password= self.ui.lineEdit_12.text()
        usertype= self.ui.comboBox_4.currentText()
        if username!="" and email!="" and mobileno!="" and password!="" and usertype!=""and usertype!="Select User Type":
            if len(mobileno)== 10:
                status= self.db.addnewuser(username=username, email=email,mobileno=mobileno, password=password,usertype=usertype)
                if status==1:
                    QMessageBox.information(None,"Success","user added")
                else:
                    QMessageBox.information(None,"Info","No data")
            else:
                QMessageBox.information(None, "Info","Mobile no. must be a 10 digit number")    
        else:
            QMessageBox.information(None, "Info","Incomplete information")    

    def alloweduserbutton(self):
        self.ui.stackedWidget_5.setCurrentWidget(self.ui.page_16)
        self.populate_user_table()
    def populate_user_table(self):
        users= self.db.showalluser()
        num_col= 5
        self.ui.tableWidget_2.setRowCount(len(users))
        self.ui.tableWidget_2.setColumnCount(num_col)
        self.ui.tableWidget_2.setHorizontalHeaderLabels(["Username","User type","E-Mail","Mobileno","Password"])
        row=0
        col=0
        for user in users:
            col=0
            for data in user:
                self.ui.tableWidget_2.setItem(row,col,QTableWidgetItem(str(data)))  
                col+=1
            row+=1
            
    def deleteauser(self):
        self.ui.stackedWidget_5.setCurrentWidget(self.ui.page_17)
    def deleteuserbutton(self):
        username= self.ui.lineEdit_18.text()
        if username!="":
            print(f"Deletng user: {username}")
            status= self.db.deleteuser(username=username)
            print(f"Delete status: {status}")
            if status==1:
                QMessageBox.information(None,"Success","user deleted")
            else:
                QMessageBox.information(None,"Info","No data")
        else:
            QMessageBox.information(None, "Info","Incomplete information")    

    def showbookwindow(self):
        self.ui.stackedWidget_6.setCurrentWidget(self.ui.page_21)
        self.populate_books_table()
    def populate_books_table(self):
        books= self.db.showallbooks()
        num_col= 6
        self.ui.tableWidget.setRowCount(len(books))
        self.ui.tableWidget.setColumnCount(num_col)
        self.ui.tableWidget.setHorizontalHeaderLabels(["Boooks id", "Book Name"," Category Name", "Author","Instock","Amount"])
        row=0
        col=0
        for book in books:
            col=0
            for data in book:
                self.ui.tableWidget.setItem(row,col,QTableWidgetItem(str(data)))  
                col+=1
            row+=1

    def issuewindow(self):
        self.ui.stackedWidget_6.setCurrentWidget(self.ui.page_18)
    def borrowbutton(self):
        bname= self.ui.lineEdit_19.text()
        author= self.ui.lineEdit_20.text()
        issuedate= date.today()
        days=str(self.ui.comboBox_6.currentText())
        print(f"DEBUG:The ComoboBox value is '{days}'")
        try:
            num_days= int(days.split()[0])
            issuetill= issuedate + timedelta(days=num_days)
        except ValueError:
            QMessageBox.information(None,"Error","Incomplete Information")
            return
        if bname!="" and author!="" and days!="":
            status= self.db.checkbook(bname=bname,author=author)                                  
            if status==1:
                print("status 1")
                uname= self.username 
                status= self.db.borrowabook(uname=uname, bname=bname, author=author,issuedate=issuedate,issuetill=issuetill)
                if status==1:
                    QMessageBox.information(None,"Success","Book borrowed")
                else:
                    QMessageBox.information(None,"Info","Error")
            else:
                QMessageBox.information(None, "Info","Book not available in the Library")
        else:
            QMessageBox.information(None, "Info","Incomplete information")
           
    def duenotification(self):
        self.ui.stackedWidget_6.setCurrentWidget(self.ui.page_20)
    def notifybutton(self):
        bname= self.ui.lineEdit_37.text()
        author= self.ui.lineEdit_28.text()
        if author!="" and bname!="":
            result= self.db.duedateinfo(bname=bname, author=author)
            if result is not None:
                date = result[0].strftime("%d:%m:%Y")
                QMessageBox.information(None,"Success",f"Issue Till = {date}")
            else:
                QMessageBox.information(None,"Result","No record found")
        else:
            QMessageBox.information(None, "Info","Incomplete information")
                
    def buybook(self):
        self.ui.stackedWidget_6.setCurrentWidget(self.ui.page_19)
    def gobutton(self):
        bname= self.ui.lineEdit_38.text()
        author= self.ui.lineEdit_36.text()
        buydate= date.today()
        uname= self.username
        amount= self.db.getamount(bname=bname,author=author)
        trancdate= date.today()
        tranctype= self.ui.comboBox_5.currentText()
        trancid=None
        if tranctype=="Cash":
            self.trancid=None
            if bname!="" and author!="":
                status= self.db.checkbook(bname=bname,author=author)   
                if status==1:
                    if author!="" and bname!="" and buydate!="" and uname!="" and amount!="" and trancdate!="" and trancid!="":
                        status= self.db.savebookdetail(uname=uname,bname=bname, author=author,trancdate=trancdate,tranctype=tranctype,buydate=buydate,trancid=trancid,amount=amount)
                        if status==1:
                            print("details saved")
                            QMessageBox.information(None,"Success","Process Completed")
                        else:   
                            QMessageBox.information(None,"Info","Wrong Info")
                    else:
                        QMessageBox.information(None, "Info","Incomplete information")
                else:
                    QMessageBox.information(None, "Info","Book not available")
            else:
                QMessageBox.information(None, "Info","Incomplete information")        
        else:
            trancid= self.ui.lineEdit_43.text()
            if trancid!="":
                if bname!="" and author!="":
                    status= self.db.checkbook(bname=bname,author=author)   
                    if status==1:
                        print("book available")
                        if author!="" and bname!="" and buydate!="" and uname!="" and amount!="" and trancdate!="" and tranctype!="Select Transaction Type":
                            status= self.db.savebookdetail(uname=uname,bname=bname, author=author,trancdate=trancdate,tranctype=tranctype,buydate=buydate,trancid=trancid,amount=amount)
                            if status==1:
                                print("details saved")
                                QMessageBox.information(None,"Success","Process Completed")
                            else:   
                                QMessageBox.information(None,"Info","Wrong Info")
                        else:
                            QMessageBox.information(None, "Info","Incomplete information")
                    else:
                        QMessageBox.information(None, "Info","Book not available")
                else:
                    QMessageBox.information(None, "Info","Incomplete information")
            else:
                QMessageBox.information(None,"Info","enter transaction id")

    # def on_comboBox_changed(self,tranctype):
    #     print("function called")
    #     if tranctype=="Cash":
    #         self.trancid="Null"
    #     else:
    #         self.trancid= self.ui.lineEdit_43.text()
       
    def userlogout(self):
        self.ui.stackedWidget_4.setCurrentWidget(self.ui.stackedWidgetPage1)
    def adminlogout(self):
        self.ui.stackedWidget_4.setCurrentWidget(self.ui.stackedWidgetPage1)
        
    def returnbook(self):
        self.ui.stackedWidget_6.setCurrentWidget(self.ui.page_26)
    def returnbutton(self):
        bname= self.ui.lineEdit_22.text()
        author= self.ui.lineEdit_23.text()
        uname= self.username
        returnbook= "RETURNED"
        if author!="" and bname!="" and uname!="":
            status= self.db.returnb(uname=uname,bname=bname, author=author,returnbook=returnbook)
            returnbook= "RETURNED"
            if status==1:
                returnbook= "RETURNED"
                QMessageBox.information(None,"Success","Book Returned")
            else:
                QMessageBox.information(None,"Info","Wrong Info")
        else:
            QMessageBox.information(None, "Info","Incomplete information")

    def backtodashboard(self):
        self.ui.stackedWidget_7.setCurrentWidget(self.ui.page_22)   

    def totalbooks(self):
        self.ui.stackedWidget_7.setCurrentWidget(self.ui.page_23)   
        self.count_book_table() 
    def count_book_table(self):
        books= self.db.countbooks()
        num_col= 2
        self.ui.tableWidget_3.setRowCount(len(books))
        self.ui.tableWidget_3.setColumnCount(num_col)
        self.ui.tableWidget_3.setHorizontalHeaderLabels(["Boooks id", "Book Name"])
        row=0
        col=0
        for book in books:
            col=0
            for data in book:
                self.ui.tableWidget_3.setItem(row,col,QTableWidgetItem(str(data)))  
                col+=1
            row+=1
        
    def totalregsterdusers(self):
        self.ui.stackedWidget_7.setCurrentWidget(self.ui.page_23)   
        self.count_user_table() 
    def count_user_table(self):
        users= self.db.countusers()
        num_col= 2
        self.ui.tableWidget_3.setRowCount(len(users))
        self.ui.tableWidget_3.setColumnCount(num_col)
        self.ui.tableWidget_3.setHorizontalHeaderLabels(["User id", "User Name"])
        row=0
        col=0
        for user in users:
            col=0
            for data in user:
                self.ui.tableWidget_3.setItem(row,col,QTableWidgetItem(str(data)))  
                col+=1
            row+=1 

    def totalbooksissued(self):
        self.ui.stackedWidget_7.setCurrentWidget(self.ui.page_23)  
        self.count_borrow_table() 
    def count_borrow_table(self):
        borrowed= self.db.countborrowed()
        num_col= 4
        self.ui.tableWidget_3.setRowCount(len(borrowed))
        self.ui.tableWidget_3.setColumnCount(num_col)
        self.ui.tableWidget_3.setHorizontalHeaderLabels(["Inventory Id","Book Name","Issue Date","Issue Till"])
        row=0
        col=0
        for borrow in borrowed:
            col=0
            for data in borrow:
                self.ui.tableWidget_3.setItem(row,col,QTableWidgetItem(str(data)))  
                col+=1
            row+=1  
    
    def overduebooks(self):
        self.ui.stackedWidget_7.setCurrentWidget(self.ui.page_23)  
        self.count_due_books() 
    def count_due_books(self):
        global date
        books= self.db.getdue()
        num_col= 4
        self.ui.tableWidget_3.setRowCount(len(books))
        self.ui.tableWidget_3.setColumnCount(num_col)
        self.ui.tableWidget_3.setHorizontalHeaderLabels(["Book Name","Issue Date", "Issue Till","Due days"])
        row=0
        col=0
        for book in books:
            col=0
            for data in book:
                self.ui.tableWidget_3.setItem(row,col,QTableWidgetItem(str(data)))  
                col+=1
            issuetill=book[2]
            if issuetill is not None:
                duedate= issuetill - date.today()
                self.ui.tableWidget_3.setItem(row,3,QTableWidgetItem(str(duedate.days))) 
            else:
                self.ui.tableWidget_3.setItem(row,3,QTableWidgetItem("N/A")) 
            row+=1    

    def issuedvsreturned(self): 
        self.ui.stackedWidget_7.setCurrentWidget(self.ui.page_23)    
        self.count_ivr_table() 
    def count_ivr_table(self):
        borrowed= self.db.getprogress()
        num_col= 3
        self.ui.tableWidget_3.setRowCount(len(borrowed))
        self.ui.tableWidget_3.setColumnCount(num_col)
        self.ui.tableWidget_3.setHorizontalHeaderLabels(["Book Name","Issue Date","Return Status"])
        row=0
        col=0
        for borrow in borrowed:
            col=0
            for data in borrow:
                self.ui.tableWidget_3.setItem(row,col,QTableWidgetItem(str(data)))  
                col+=1
            row+=1  

Control()

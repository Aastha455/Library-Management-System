import mysql.connector
from datetime import date, datetime

class Mydb:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host='localhost',
            username='root',
            password='1234'
        )
        print('Connected') if self.conn.is_connected() else print('Not connected')
        
        try:
            self.cursor=self.conn.cursor()
            self.cursor.execute("""create database if not exists library""")
            self.cursor.execute("use library")
            self.cursor.execute("""
                    CREATE TABLE if not exists users(
                        userid integer(20) primary key auto_increment,
                        username varchar (20) not null,
                        usertype varchar(20) default 'User',
                        email varchar (50) not null,
                        mobileno varchar(11) not null,
                        password varchar (10) not null 
                    )
                    """)
            print('table created')
        except mysql.connector.errors.DatabaseError as ex:  
            print('Error in mydb constructor ', ex)

    def addUser(self, username,usertype, email, mobileno,password):
        try:
            self.cursor.execute("INSERT INTO users(username,usertype, email, mobileno,password) values (%s,%s,%s,%s,%s)", (username,usertype, email, mobileno,password))
            self.conn.commit()
            if self.cursor.rowcount:
                return 1
        except mysql.connector.errors.IntegrityError:
            return 2
        except:
            return 3
    
    def validateUser(self, usertype, username, password):
        try:
            self.cursor.execute("SELECT COUNT(*), username FROM users WHERE username=%s and usertype=%s and password=%s",(username,usertype,password))
            r = self.cursor.fetchone()
            if r and r[0] == 1:
                return 1
            else:
                return 0
        except mysql.connector.errors.DatabaseError:
            print ('error in database')
        except Exception as e: 
            return 2
          
    def forgetpass(self, username, mobileno, password):
        try:
            self.cursor.execute("select count(*) from users where username=%s and mobileno=%s", (username, mobileno))
            r=self.cursor.fetchone()[0]
            print(r)
            if r==1:
                self.cursor.execute("UPDATE users SET password=%s where username=%s and mobileno=%s",(password,username, mobileno))
                self.conn.commit()
                print("password updated")
                return 1
            else:
                print('username and mobileno does not exist')
        except mysql.connector.errors.DatabaseError:
            print ('error in database')
    
if __name__ == '__main__':
    obj = Mydb()
    status = obj.addUser(username="ABC",usertype="Admin",email="abc@gmail.com", mobileno="7845129632",password="1234")
    print(status)
    status = obj.validateUser(usertype='User',username='ABC',password='1234')
    print(status)
    status = obj.forgetpass(username='ABC', mobileno= '7845129632',password= '5432')
    print(status)

from datetime import date, datetime
class library:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host='localhost',
            username='root',
            password='1234'
        )
        print('Connected') if self.conn.is_connected() else print('Not connected')
        try:
            self.cursor=self.conn.cursor()
            self.cursor.execute("use library")

            self.cursor.execute("""
                CREATE TABLE if not exists category(
                    cname varchar(20) primary key
                    )
                    """)
            print('table created')
            self.cursor.execute("""
                CREATE TABLE if not exists books(
                    booksid integer(20) primary key auto_increment,
                    bname varchar(20) not null,
                    cname varchar(20) not null,
                    author varchar(20) not null,
                    instock integer not null,
                    amount integer not null,
                    FOREIGN KEY (cname) REFERENCES category(cname)
                    )
                    """)
            print('table created')
            
            self.cursor.execute("""
                CREATE TABLE if not exists inventory(
                        inventoryid integer auto_increment primary key,
                        uname varchar(20) not null,
                        bname varchar(20) not null,
                        author varchar(20) not null,
                        issuedate date,
                        issuetill date,
                        returnbook varchar(20),
                        trancid integer,
                        trancdate date,
                        tranctype varchar(20),
                        buydate date,
                        amount integer
                    )
                    """)
            print('table created')

        except mysql.connector.errors.DatabaseError as ex:
            print('Error in mydb constructor ', ex)
    def addbook(self,cname,bname,author,instock,amount):
        booksid=0
        try:
            self.cursor.execute("INSERT INTO books(cname,bname,author,instock,amount) values (%s,%s,%s,%s,%s)", (cname,bname,author,instock,amount))
            self.conn.commit()
            if self.cursor.rowcount >0:
                booksid+=1
            return 1
        except mysql.connector.errors.IntegrityError:
            return 2
          
    def updatebook(self,bname,instock,amount):
        try:
            self.cursor.execute("Select count(*) from books where bname=%s" ,(bname,))
            r = self.cursor.fetchone()[0]
            if r==1:
               self.cursor.execute("UPDATE books SET instock=%s where bname=%s",(instock,bname))
               print("stock updated")
               self.cursor.execute("UPDATE books SET amount=%s where bname=%s",(amount,bname))
               print("amount updated")
               self.conn.commit()
               return 1
            else:
                return 0
        except mysql.connector.Error as e:
            return 2
        
    def deletebook(self,bname,author):
        try:
            self.cursor.execute("DELETE from books where bname=%s and author=%s",(bname,author))
            self.conn.commit()
            if self.cursor.rowcount >= 1:
                return 1
            else:
                return 0
        except Exception as e:
            return e
        
    def addcategory(self,cname):
        try:
            self.cursor.execute("INSERT INTO category(cname) values (%s)",(cname,))
            self.conn.commit()
            if self.cursor.rowcount:
                # cid+=1
                return 1
            else:
                return 2
        except mysql.connector.errors.IntegrityError:
            return 3
        
    def categorylist(self):
        try:
            self.cursor.execute("Select cname from category")
            rows = self.cursor.fetchall()
            result = [item[0] for item in rows]
            return result
        except Exception as e:
            return e
        
    def stockleft(self,bname,author):
        self.cursor.execute("Select instock from books where bname=%s and author=%s",(bname,author))
        r = self.cursor.fetchone()
        print('r is', r)
        if r != None:
            return r[0]
        else:
            return 0
     
    def addnewuser(self, username,email, mobileno,password,usertype):
        try:
            self.cursor.execute("INSERT INTO users(username,email, mobileno,password,usertype) values (%s,%s,%s,%s,%s)", (username,email, mobileno,password,usertype))
            self.conn.commit()
            if self.cursor.rowcount:
                return 1
        except mysql.connector.errors.IntegrityError:
            return 2
        except:
            return 3
    def deleteuser(self,username):
        try:
            self.cursor.execute("DELETE from users where username=%s ",(username,))
            r = self.cursor.fetchone()
            if self.cursor.rowcount:
                self.conn.commit()
                return 1
            else:
                return 2
        except Exception as e:
            return 2
        
    def showalluser(self):
        try:
            self.cursor.execute("Select * from users")
            rows = self.cursor.fetchall()
            return rows
        except Exception as e:
            return e
    
    def showallbooks(self):
        try:
            self.cursor.execute("Select * from books")
            rows = self.cursor.fetchall()
            return rows
        except Exception as e:
            return e
        
    def checkbook(self,bname,author):
        try:
            self.cursor.execute("Select bname and author from books where bname=%s and author=%s",(bname,author))
            r= self.cursor.fetchone()
            if r != None:
                print("r")
                return 1
        except Exception as e:
            return e
        
    def borrowabook(self,uname,bname, author,issuedate,issuetill):
        try:
            self.cursor.execute("INSERT INTO inventory(uname,bname, author,issuedate,issuetill) values (%s,%s,%s,%s,%s)", (uname,bname, author,issuedate,issuetill))
            self.conn.commit()
            if self.cursor.rowcount:
                return 1
        except mysql.connector.errors.IntegrityError:
            return 2
    def duedateinfo(self,bname,author):
        try:
            self.cursor.execute("Select issuetill from inventory where bname=%s and author=%s",(bname,author))
            rows = self.cursor.fetchone()
            return rows
        except Exception as e:
            return 2
    def savebookdetail (self,uname,bname,author,trancdate,tranctype,buydate,trancid,amount):
        try:
            self.cursor.execute("INSERT INTO inventory(uname,bname,author,trancdate,tranctype,buydate,trancid,amount) values (%s,%s,%s,%s,%s,%s,%s,%s)", (uname,bname,author,trancdate,tranctype,buydate,trancid,amount))    
            row= self.conn.commit()
            if self.cursor.rowcount:
                print(type(uname),type(bname),type(author),type(trancdate),type(tranctype),type(buydate),type(trancid),type(amount))
                print("book detals saved")
                return 1
        except mysql.connector.errors.IntegrityError:
            return 2
                
    def getamount(self,bname,author):
        try:
            self.cursor.execute("Select amount from books where bname=%s and author=%s",(bname,author))
            rows = self.cursor.fetchone()
            print(bname,author)
            return rows[0]
        except Exception as e:
            return e
    
    def returnb (self,uname,bname,author,returnbook):
        try:
            self.cursor.execute("UPDATE inventory set returnbook=%s where uname=%s and bname=%s and author=%s",(returnbook,uname,bname,author))
            print("book returned")
            self.conn.commit()
            return 1
        except Exception as e:
            return e
        
    def countbooks(self):
        try:
            self.cursor.execute("Select booksid,bname from books")
            rows = self.cursor.fetchall()
            return rows
        except Exception as e:
            return e
        
    def countusers(self):
        try:
            self.cursor.execute("Select userid,username from users")
            rows = self.cursor.fetchall()
            return rows
        except Exception as e:
            return e
    
    def countborrowed(self):
        try:
            self.cursor.execute("Select inventoryid,bname,issuedate,issuetill from inventory")
            rows = self.cursor.fetchall()
            return rows
        except Exception as e:
            return e
    
    def getdue(self):
        try:
            self.cursor.execute("Select bname,issuedate,issuetill from inventory")
            row= self.cursor.fetchall()
            return row        
        except Exception as e:
            return e
        
    def getprogress(self):
        try:
            self.cursor.execute("Select bname,issuedate,returnbook from inventory")
            rows = self.cursor.fetchall()
            return rows
        except Exception as e:
            return e

if __name__ == '__main__':
    obj = library()
    status=obj.addbook(cname="Comic",bname="Times of India",author="K.P.Sharma",instock=56, amount=250)
    print(status)
    status=obj.updatebook(bname="Times of India",instock=72,amount=234)
    print(status)
    status=obj.deletebook(bname="Times of India",author="K.P.Sharma")
    print(status)
    status=obj.addcategory(cname="Horror")
    print(status)
    status=obj.stockleft(bname="Times Of India",author="K.P.Sharma")
    print(status)
    status= obj.addnewuser(username="Anu",email="anu@email.com", mobileno=3256897415,password="as233",usertype="Admin")
    print(status)
    status= obj.deleteuser(username="Anu")
    print(status)
    status= obj.showalluser()
    print(status)
    status= obj.categorylist()
    print(status)
    status= obj.showallbooks()
    print(status)
    status=obj.checkbook(bname="abcdef",author="ghij")
    print(status)
    status= obj.borrowabook(uname="aas",bname="asd",author="sa",issuedate="issuedate",issuetill="issuetill")
    print(status)
    status= obj.duedateinfo(bname="asd",author="sad")
    print(status)
    status= obj.savebookdetail(uname="aastha",bname="asd",author="sa",trancdate="trancdate",tranctype="Cash",trancid="",buydate="buydate",amount=123)
    print(status)
    status= obj.getamount(bname="abcdef",author="ghij")
    print(status)
    status= obj.returnb (uname="aas",bname="asd",author="sa",returnbook="Returned")
    print(status)
    staus= obj.countusers()
    print(status)
    status= obj.countbooks()
    print(status)
    status= obj.countborrowed()
    print(status)
    status= obj.getdue()
    print(status)
    status= obj.getprogress()
    print(status)    
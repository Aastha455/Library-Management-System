import mysql.connector

class MyDB:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            username = 'root',
            password = '1234'
        )
        print("connected") if self.conn.is_connected() else print('Not connected')
        self.cursor = self.conn.cursor()
        self.cursor.execute('create database if not exists customer1')
        print('Database created')
        self.cursor.execute("use customer1")
        self.cursor.execute("""
            CREATE TABLE if not exists Persons (
            PersonID int primary key,
            FirstName varchar(255) not null,
            LastName varchar(255) not null,
            Address varchar(255) not null,
            City varchar(255) not null );
        """)
        self.conn.commit()

    def addData(self,PersonID,FirstName,LastName,Address,City):
        self.cursor.execute("INSERT INTO Persons (PersonID,FirstName,LastName,Address,City) values (%s,%s,%s,%s,%s)", (PersonID,FirstName,LastName,Address,City))
        self.conn.commit()
        
    def update(self, address, personid):
        self.cursor.execute("UPDATE Persons set Address=%s WHERE PersonID = %s", (address, personid))
        self.conn.commit()

    def delete(self, personid):
        self.cursor.execute("delete FROM Persons WHERE PersonID = %s", (personid,))
        self.conn.commit()

    def showOne(self):
        self.cursor.execute("Select * from Persons")
        result1 = self.cursor.fetchone()[3]
        print(result1)
        
    def showAll(self):
        self.cursor.execute("Select * from persons")
        result = self.cursor.fetchall()
        print(result)
        
if __name__ == '__main__':
    obj = MyDB()
    # obj.addData(2,'Abc','Gaur','Mayur Vihar','Delhi')
    # obj.addData(3,'Def','Rastogi','Parvesh Vihar','Meerut')
    # obj.addData(4,'Ghi','Gaur','Mayur Vihar','Mumbai')
    # obj.update('Shastri Nagar','3')
    # obj.delete(4)
    # obj.delete(5)
    obj.showOne()
    # obj.showAll()

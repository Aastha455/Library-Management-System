import mysql.connector
class mydb:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host='localhost',
            user='root',
            password='1234'
            )
        print('connected') if self.conn.is_connected() else print ('not connected')
        self.cursor=self.conn.cursor()
        self.cursor.execute("CREATE DATABASE if not exists Student")
        print('database created')
        self.cursor.execute('use Student')
        self.cursor.execute("""
                CREATE TABLE if not exists information(
                rollno integer primary key,
                name varchar(20),
                course varchar(10))
                            """)
        self.conn.commit()
        self.cursor.execute("""
                CREATE TABLE if not exists record(
                rollno varchar(10),
                marks varchar(20),
                attendence varchar(10),
                enrollno integer primary key)
                            """)
        self.conn.commit()
    
    # def insert_info(self,rollno,name,course):                      
    #     try:
    #         self.cursor.execute("insert into information(rollno,name,course) values (%s,%s,%s)",(rollno,name,course))
    #         self.conn.commit()
    #         print('data saved')
    #     except mysql.connector.errors.DatabaseError as ex:
    #         if ex.errno == 1062:
    #             print("Rollno already exists")
    #         else:
    #             print("Error in insert info method", ex)

    # def addddata(self,rollno,marks,attendence,enrollno):
    #     self.cursor.execute("insert into record(rollno,marks,attendence,enrollno) values (%s,%s,%s,%s)",(rollno,marks,attendence,enrollno))
    #     self.conn.commit()
    #     print('data saved')

    #     def fetch_info(self):
    #     self.cursor.exeute('select * from informationn')
    #     result=self.cursor.fetchall()
    #     print(result)

    def join_table(self):
        try:
            self.cursor.execute('select enrollno,information.rollno,name,course,marks,attendence from information inner join record on information.rollno = record.rollno')
            r=self.cursor.fetchall()
            print(r)
            
        except mysql.connector.errors.InternalError as ex:
            print("Error in join table method", ex)
    
if __name__=='__main__':
    obj=mydb()
    # obj.insert_info(1,'Abc','Python')
    # obj.insert_info(3,'Def','Advance')
    # obj.insert_info(4,'Ghi','designing')
    # obj.addddata(1,'33','mumbai','456')
    # obj.addddata(3,'44','delhi','1236')
    # obj.addddata(4,'77','meerut','987')
    # obj.fetch_info()
    obj.join_table()

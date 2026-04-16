# set global log_bin_trust_function_creators = 1;
import mysql.connector
conn = mysql.connector.connect(
    host="localhost",
    username = 'root',
    password = '1234',
    database = 'student'
    )
print("connected") if conn.is_connected() else print('Not connected')
cursor = conn.cursor()
cursor.execute('select studentFound(%s,%s)',('Abc','Python'))
answer = cursor.fetchone()[0]
print(answer)
cursor.close()
conn.close()
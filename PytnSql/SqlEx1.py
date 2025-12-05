#SqlExl.py
import pymysql
try:
    con = pymysql.connect(
        host="localhost",
        user="DEVU",
        password="Devika$143",
        database="PythonSqlDatabase"
    )
    print("Type of connection: ", type(con))
    print("Connected Successfully")
    cur=con.cursor()
    print("Type of cursor: ", type(cur))
    print("Connected Successfully")
except pymysql.Error as e:
    print("Database connection failed",e)
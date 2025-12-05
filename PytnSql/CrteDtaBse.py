#CrteDtaBse.py Using Creating Data Base
import pymysql
def CreateDatabase():
    try:
        con = pymysql.connect(
            host="localhost",
            user="DEVU",
            password="Devika$143"
        )
        cur = con.cursor()
        input_name=input("Enter the name of the database: ")
        cur.execute(f"CREATE DATABASE {input_name}")
        print("Database Created Successfully")
    except pymysql.Error as e:
        print("Database connection failed", e)



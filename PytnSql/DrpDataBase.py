import pymysql
def DropdataBase():
    try:
        con = pymysql.connect(
            host="localhost",
            user="DEVU",
            password="Devika$143",
            database="pythonsqldatabase"
         )
        print("Connected Successfully")
        cur = con.cursor()


        table_name = input("Please enter the table name:")
        cur.execute(f"DROP TABLE IF EXISTS {table_name}")
        print("Type of cursor: ", type(cur))
        print("Table Removed  Successfully")
    except pymysql.Error as e:
        print("Database connection failed", e)

DropdataBase()
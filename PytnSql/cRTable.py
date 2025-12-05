import pymysql
def Creatable():
    try:
        con = pymysql.connect(
            host="localhost",
            user="DEVU",
            password="Devika$143",
            db="pythonsqldatabase",
         )
        print("Data Base Connected Successfully")
        cur = con.cursor()

        table_name=input("Enter The Name of the Table you want to create:")
        columns=[]
        try:
            n=int(input("Enter no of columns you want to create:"))
            for i in range (1,n+1):
                col=input("Enter column:{} Name:".format(i))
                data_type=input("Enter type of column:{}:".format(col))
                columns.append(f"{col} {data_type}")
            # Creating Dynamic Table
            cur.execute(f"CREATE TABLE {table_name} ({', '.join(columns)})")
        except ValueError:
              print("Don't Enter String , Complex , Alpha , Etc..")
        print(f"Table '{table_name}' created successfully with columns: {', '.join(columns)}")
    except pymysql.Error as e:
        print("Database connection failed", e)


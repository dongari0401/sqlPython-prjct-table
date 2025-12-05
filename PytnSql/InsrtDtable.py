import pymysql
def Insertdata():
    try:
        con = pymysql.connect(
            host="localhost",
            user="DEVU",
            password="Devika$143",
            db="pythonsqldatabase",
         )
        cur = con.cursor()
        #Creating Input Table Name
        table_name=input("Enter The Name of the Table you want to Insert Data into: :")

        # gET cOLUMN NAME FORM CREATE TABLE
        cur.execute(f"SHOW COLUMNS FROM {table_name}")
        col_names=[row[0] for row in cur.fetchall()]
        print(f"Columns in {table_name}: {', '.join(col_names)}")

        no_rows=int(input("Enter How Many Rows YOu Want Insert On It:"))
        while(True):
            for row in range(no_rows+1):
                values = []
                print(f"\nRow {row+1}")
                for col in col_names:
                    val = input(f"Enter value for {col}: ")
                    values.append(val)

                placeholders = ", ".join(["%s"] * len(values))
                sql = f"INSERT INTO {table_name} ({', '.join(col_names)}) VALUES ({placeholders})"
                cur.execute(sql, values)
                con.commit()
                print(f"Row {row + 1} inserted successfully into {table_name}")
            print("All The Rows Inserted Successfully")

            ch=input("Do you want to continue?(y/n):")
            if ch.lower()=="n":
                print("Thnx For Choosing This programm")
                break
    except pymysql.Error as e:
        print("Database connection failed", e)
    except ValueError:
        print("Please Enter Correct DataType Value Integer Not Strings , Complex , Etc..")


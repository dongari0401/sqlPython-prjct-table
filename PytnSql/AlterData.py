import pymysql
def AlterTble():
    try:
        con = pymysql.connect(
            host="localhost",
            user="DEVU",
            password="Devika$143",
            db="pythonsqldatabase",
         )
        cur = con.cursor()

        table_name=input("Enter The Table Name:")
        new_col=input("Enter The New Column Name For  {}:".format(table_name))
        data_type=input("Enter the Data Type For {}:".format(new_col))

        # Alter Operations
        cur.execute(f"ALTER TABLE  {table_name} ADD COLUMN {new_col} {data_type}")
        print(f"In '{table_name}' column '{new_col}' of type '{data_type}' added successfully")

        con.commit()
        ch=input("Do you want to continue?(y/n):")
        if ch.lower()=="n":
            print("Thanks For Choosing This program")

    except pymysql.Error as e:
        print("Database connection failed", e)
    except ValueError:
        print("Please Enter Correct DataType Value Integer Not Strings , Complex , Etc..")


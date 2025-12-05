import pymysql

def DelTbleData():
    try:
        con = pymysql.connect(
            host="localhost",
            user="DEVU",
            password="Devika$143",
            db="pythonsqldatabase",
        )
        print("Connected Successfully")
        cur = con.cursor()

        table_name = input("ENTER TABLE NAME: ")

        # ✅ Show all data before deletion
        cur.execute(f"SELECT * FROM {table_name}")
        rows = cur.fetchall()
        col_names = [desc[0] for desc in cur.description]

        print("\n📊 Current Data in Table:")
        print(" | ".join(col_names))
        print("-" * 50)
        for row in rows:
            print(" | ".join(str(val) for val in row))
        print("-" * 50)

        col1 = input("\nEnter Primary Column Name (for WHERE condition): ")

        while True:
            val1 = input(f"Enter the {col1} of {table_name} to delete: ")

            # Perform deletion
            sql = f"DELETE FROM {table_name} WHERE {col1} = %s"
            cur.execute(sql, (val1,))
            con.commit()

            print(f"\n✅ Row deleted successfully from '{table_name}' where {col1} = {val1}")

            # Show updated table after deletion
            cur.execute(f"SELECT * FROM {table_name}")
            rows = cur.fetchall()
            print("\n📊 Updated Data in Table:")
            print(" | ".join(col_names))
            print("-" * 50)
            for row in rows:
                print(" | ".join(str(val) for val in row))
            print("-" * 50)

            ch = input("\nDo you want to continue deleting? (y/n): ")
            if ch.lower() == "n":
                print("Thanks for choosing this program")
                break

    except pymysql.Error as e:
        print("Database connection failed:", e)
    except ValueError:
        print("Please enter correct datatype values")


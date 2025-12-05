import pymysql

def Updateble():
    try:
        con = pymysql.connect(
            host="localhost",
            user="DEVU",
            password="Devika$143",
            db="pythonsqldatabase",
        )
        print("Connected Successfully")
        cur = con.cursor()

        table_name = input("ENTER TABLE NAME YOU WANT TO UPDATE : ")

        # ✅ Show available columns first
        cur.execute(f"SHOW COLUMNS FROM {table_name}")
        col_names = [row[0] for row in cur.fetchall()]
        print(f"Available columns in {table_name}: {', '.join(col_names)}")

        col1 = input("Enter Primary Column Name (for WHERE condition): ")

        while True:
            val1 = input(f"Enter the {col1} of {table_name}: ")
            num_cols = int(input("How many columns do you want to update? "))
            updates = []
            values = []

            for i in range(num_cols):
                col = input(f"Enter column {i+1} name (choose from {col_names}): ")
                val = input(f"Enter new value for {col}: ")
                updates.append(f"{col} = %s")
                values.append(val)

            values.append(val1)

            sql = f"UPDATE {table_name} SET {', '.join(updates)} WHERE {col1} = %s"
            cur.execute(sql, values)
            con.commit()

            print(f"\n✅ Updated '{table_name}' successfully: {', '.join(updates)} where {col1} = {val1}")

            # Show updated row
            cur.execute(f"SELECT * FROM {table_name} WHERE {col1} = %s", (val1,))
            row = cur.fetchone()
            if row:
                col_names = [desc[0] for desc in cur.description]
                print("\n📊 Updated Row:")
                print(" | ".join(col_names))
                print("-" * 50)
                print(" | ".join(str(val) for val in row))
                print("-" * 50)

            ch = input("\nDo you want to continue? (y/n): ")
            if ch.lower() == "n":
                print("Thanks for choosing this program")
                break

    except pymysql.Error as e:
        print("Database connection failed:", e)



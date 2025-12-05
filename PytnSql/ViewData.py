import pymysql

def ViewbleData():
    try:
        # 🔹 Connect dynamically
        con = pymysql.connect(
            host="localhost",
            user="DEVU",
            password="Devika$143",
            db="pythonsqldatabase",
        )
        print("Connected Successfully")
        cur = con.cursor()

        # 🔹 Ask for table name
        table_name = input("ENTER TABLE NAME: ")

        # 🔹 Fetch all rows
        cur.execute(f"SELECT * FROM {table_name}")
        rows = cur.fetchall()
        col_names = [desc[0] for desc in cur.description]

        if not rows:
            print(f"⚠️ Table '{table_name}' is empty.")
            return

        # 🔹 Print table header
        print("\n📊 Data in Table:", table_name)
        print("=" * 80)
        print(" | ".join(f"{col:<15}" for col in col_names))  # aligned headers
        print("-" * 80)

        # 🔹 Print each row neatly
        for row in rows:
            print(" | ".join(f"{str(val):<15}" for val in row))
        print("=" * 80)

        print(f"✅ Table '{table_name}' data viewed successfully")

        # 🔹 Ask if user wants to continue
        ch = input("\nDo you want to continue? (y/n): ")
        if ch.lower() == "n":
            print("Thanks for choosing this program")

    except pymysql.Error as e:
        print("⚠️ Database connection failed:", e)
    except ValueError:
        print("⚠️ Please enter correct datatype values")
    except Exception as e:
        print("⚠️ Unexpected error occurred:", e)
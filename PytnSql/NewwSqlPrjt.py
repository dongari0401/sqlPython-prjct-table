import sys
from CrteDtaBse import CreateDatabase
from cRTable import Creatable
from InsrtDtable import Insertdata
from Updtable import Updateble
from DelTbledta import DelTbleData
from DrpDataBase import DropdataBase
from AlterData import AlterTble
from ViewData import ViewbleData

def menu():
    print("Simple MySql Operations Performance")
    print("="*30)
    print("\t1. CREATE DATABASE")
    print("\t2. CREATE TABLE")
    print("\t3. INSERT DATA TO TABLE")
    print("\t4. UPDATE DATA IN TABLE")
    print("\t5. DELETE DATA FROM TABLE")
    print("\t6. DROP TABLE OR DATABASES")
    print("\t7. VIEW DATA IN TABLES")
    print("\t8. ALTER DATA IN TABLES")
    print("\t9. EXIT")
    print("="*30)

while True:
    menu()
    try:
        mb = int(input("Enter Choice Among Above One's: "))
        match mb:
            case 1:
                CreateDatabase()
            case 2:
                Creatable()
            case 3:
                Insertdata()
            case 4:
                Updateble()
            case 5:
                DelTbleData()
            case 6:
                DropdataBase()
            case 7:
                ViewbleData()
            case 8:
                AlterTble()
            case 9:
                print("Program Exiting Successfully")
                sys.exit(0)
            case _:
                print("Invalid choice. Please choose a correct option.")
    except ValueError:
        print("Don't enter strings, complex numbers, etc...")

    print("="*30)
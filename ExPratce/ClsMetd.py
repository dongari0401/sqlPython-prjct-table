class student:
    def stu_data(self,stuinfo):
        print("Enter {} Information About Student".format(stuinfo))
        self.id=int(input("\tEnter Student ID:"))
        self.sname=input("\tEnter Student Name:")
        self.sage=float(input("\tEnter Student Age:"))

    def Read_data(self, stui):
        print("Enter {} Information About Student".format(stui))
        print("\tEnter Student  Id:{}".format(self.id))
        print("\tEnter The Student Name:{}".format(self.sname))
        print("\tEnter The Age Of Student:{}".format(self.sage))




#main program
s1=student()
s2=student()
s1.stu_data("first")
print("*"*30)
s2.stu_data("second")
print("-"*50)
print(" Id Of The First Student:",id(s1))
print("content Of S1",s1.__dict__)
print("Id Of THe Second Student:",id(s2))
print("content Of S1",s2.__dict__)
print("*"*30)
s1.Read_data("First")
print("-"*50)
s2.Read_data("Second")
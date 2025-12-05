class Student:
    @classmethod
    def get_course(cls):
        cls.course="Python"
        Student.cc="Sql"






#main program
Student.get_course()
print(Student.course)
print(Student.cc)

s1=Student()
s1.get_course()
print(s1.course)

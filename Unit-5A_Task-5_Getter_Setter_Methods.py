class Student:
    def __init__(self):
        self.__name = ""
    def set_name(self, name):
        self.__name = name
    def get_name(self):
        return self.__name
s = Student()
name = input("Enter student name: ")
s.set_name(name)
print("Student Name:", s.get_name())
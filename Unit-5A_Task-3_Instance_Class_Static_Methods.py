class Student:
    college = "ABC College"
    def __init__(self, name):
        self.name = name
    def display(self):
        print("Student Name:", self.name)
    @classmethod
    def college_name(cls):
        print("College Name:", cls.college)
    @staticmethod
    def message():
        print("Welcome to Python Programming")
name = input("Enter student name: ")
s = Student(name)
s.display()
Student.college_name()
Student.message()
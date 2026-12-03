class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def display(self):
        print("Student Name:", self.name)
        print("Student Age:", self.age)
name = input("Enter student name: ")
age = int(input("Enter student age: "))
s = Student(name, age)
print("Accessing Attributes:")
print("Name:", s.name)
print("Age:", s.age)
print("Accessing Method:")
s.display()
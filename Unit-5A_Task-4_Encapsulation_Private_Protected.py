class Student:
    def __init__(self, name, age, marks):
        self.name = name
        self._age = age
        self.__marks = marks
    def display(self):
        print("Name:", self.name)
        print("Age:", self._age)
        print("Marks:", self.__marks)
s = Student("Ravi", 20, 90)
s.display()
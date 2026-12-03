from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
class Rectangle(Shape):
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth
    def area(self):
        return self.length * self.breadth
length = int(input("Enter length: "))
breadth = int(input("Enter breadth: "))
r = Rectangle(length, breadth)
print("Area of Rectangle:", r.area())
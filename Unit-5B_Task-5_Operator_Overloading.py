class Addition:
    def __init__(self, a):
        self.a = a
    def __add__(self, other):
        return self.a + other.a
x = int(input("Enter first number: "))
y = int(input("Enter second number: "))
obj1 = Addition(x)
obj2 = Addition(y)
print("Sum:", obj1 + obj2)
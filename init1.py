class Car :
    def __init__(self, brand , color = "white"):
        self.brand = brand 
        self.color = color 
        self.speed = 0 
a = Car("Toyota")
b = Car("Honda ", "red ")
print(a.color)
print(b.color)
print(a.speed)

class student :
    def __init__(self):
        self.name 

        
class student1 :
    def __init__(self):
        self.name = "SOKHENG "
    def __str__(self):
        return self.name

s = student1 
print(s)
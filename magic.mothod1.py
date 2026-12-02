class student :
    def __init__ (self,x):
        self.x = x 
    def __add__(self,other):
        return self.x +other

s = student()
print(s)
print(len(s))
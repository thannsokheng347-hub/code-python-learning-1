       
class student :
    def __init__(self):
        self.name = "SOKHENG "
    def __str__(self):
        return self.name
    def __len__(self):
        return len(self.name)
    def __add__(self,other):
        return 10+ other 

s = student()
print(s)
print(len(s))
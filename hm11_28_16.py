import numpy as np
def is_adult(age):
    return age >= 18 
print(is_adult(20))

def average(num):
    y = np.average(num)
    return print(y)

num1 = [1,2,3,4]
print(average(num1))

class student:
    def name(nm,scr):
        print(nm)
        print(scr)
        if scr < 50 :
            print("fall")
        elif scr >= 50 :
            print("Pass") 
print(student.name("thann",53))
    
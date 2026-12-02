class person:
    name_val = ""
    age_val = 0
    def set_name(name):
        person.name_val = name
        print(name)

    def set_age(age):
        person.age_val = age
        print(age)

    def intro():
        print("name :", person.name_val)
        print("age :", person.age_val)
person.set_name("thann")
person.set_age(18)
person.intro()


class rectangle:
    def area(width,heigh):
        area_val = width * heigh
        print("area ", area_val,"unit")

rectangle.area(12,3)

class counter:
    start = 0
    def increase(inc):
       counter.start = counter.start + inc
       print(counter.start)
    def decrease(dec):
        counter.start = counter.start - dec 
        print(counter.start)
    def reset():
        start = 0
        print(start)    
counter.increase(9) 
counter.decrease(3)
counter.reset()   

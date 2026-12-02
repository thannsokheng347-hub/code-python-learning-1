try :
    x = int(input("enter any number"))
    y = 100/x
    print(y)
except ValueError :
    print("put the number ")
except ZeroDivisionError :
    print("u cant divide zero stupid")
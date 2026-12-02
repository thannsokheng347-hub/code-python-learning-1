try :
    age = int(input("Enter your age :"))
    print("next year",age + 1)
except ValueError:
    print("pls type a number ")
except ZeroDivisionError:
    print("u cannot divide it")
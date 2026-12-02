a = 0
while True:
    print("A student")
    print("B score")
    print("C Exist")
a = input("enter option")
match a:
    case 'A':
        print("A student")

    case 'B':
        print("B score")
        
    case 'C':
        print("C exist")
        break
    case _:
        print("input A B C")
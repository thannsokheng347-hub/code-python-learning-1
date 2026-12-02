x = 2
while x <= 40:
    print(x)
    x = x +1
symbol = input("Enter symbol")
a = input("First number")
b = input("Secend number")
match symbol:
    case '+':
        print(a + b)
    case '-':
        print(a - b)
    case '/':
        print(a / b)
    case '*':
        print(a * b)

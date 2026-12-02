#exercise 1
a = input("Enter symbol")
x=3
y=5
match a:
    case '+':
        print(x+y)
    case '-':
        print(x-y)
    case '/':
        print(x/y)
    case '*':
        print(x*y)
#exercise 2
#sum of 1+2+3+...+n
print("sum ot 1+2+3+...+n")
n  = int(input("enter n "))
t = n+1
s = n*t/2
print("sum is ",s)
#while looop
i=0
sum_2 =0
while i < n:
    i=i+1
    sum_2 = i + sum_2
print(sum_2)
#exercise 3
#remove in inddex2  from array
print("delete element by index")
d = input("index delete")
arr_1=[5,2,5,8,3,2,8,9]
for d in arr_1:
    arr_1[d]=arr_1[d+1]
print(arr_1)


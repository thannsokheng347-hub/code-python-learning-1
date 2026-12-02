#exercise 7
#large number
num = [1,2,3,4,5,6,7,9,0,0,15,22,3,18,5,67,8]
ma = num[0]
for i in range(0,len(num)):
    if ma < num[i]:
        ma = num[i]
print(ma)
#exercuse 5
x = max(num)

print(x)




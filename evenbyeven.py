num = [1,2,3,4,5,6,7,8,9,10,112,23]
even = []
oll = []
i =0 
for i in range(i,len(num)):
    if num[i]%2 == 0 :
        print("even",num[i])
        even.append(num[i])

    else :
        print("oll",num[i])
        oll.append(num[i])
print(even)
print(oll)

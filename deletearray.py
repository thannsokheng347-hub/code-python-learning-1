#exercise 3
#remove in inddex2  from array
print("delete element by index")
d = int(input("index delete"))
arr_1=[5,2,5,8,3,2,8,9]
s = len(arr_1)
t = s - 1
for i in range(d, t):
    arr_1[i] = arr_1[i+1]
print(arr_1)
#using function remove
arr_2 = [1,2,3,4,5,6,76,8]
arr_2.remove(76)
arr_2.pop(1)
print(arr_2) 
import numpy as np 
import matplotlib.pyplot as plt 
x=np.array([1,2,3,4,5,6,7]) 

Q1 = np.percentile(x,25)
Q2 =  np.percentile(x,50)
Q3 = np.percentile(x,75)

IQR = Q3-Q1

upper = Q3 + 1.5*IQR
lower = Q1 - 1.5*IQR

elower = Q1 - 3* IQR
eupper = Q3 + 3*IQR

mile = x[(x>upper)|(x<lower)]
extreme = x[(x<elower)|(x>eupper)]

ma=max(x)
mi=min(x)

print(Q1)
print(Q2)
print(Q3)

print("iqr=",IQR)

print("Maximun",ma)
print("Minimun",mi)

print("mile",mile)
print("extreme",extreme)
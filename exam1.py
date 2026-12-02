import numpy as np 
import matplotlib.pyplot as plt

x = np.array([0,0,5,6,6,9,9,10,10,10,10,11,11,13,14,17,18,19])

mi = np.min(x)
Q1 = np.percentile(x,25)
median = np.percentile(x,50)
Q3 = np.percentile(x,75)
ma = np.max(x)

IQR = Q3 - Q1
print("Anwer A")
print("Median",median)
print("lower quartile",Q1)
print("upper quartile ",Q3)
print("interquartile range ",IQR)

lower = Q1 - 1.5*IQR
upper = Q3 + 1.5*IQR

elower = Q1 - 3* IQR
eupper = Q3 + 3 * IQR

mild = x[(x<lower) | (x>upper) ]
extreme = x[(x<elower) |(x>eupper)]

print("anwer B")
print("mild" ,mild)
print("extreme",extreme)
print("វាមិនមាន oulier ទេ")
import numpy as np
import matplotlib.pyplot as plt

y = np.array([11,6,14,13,0,18,9,10,19,6,10,17,10,10,0,9,5,11])

x = np.array([0,0,5,6,6,9,9,10,10,10,10,11,11,13,14,17,18,19])

median = np.percentile(x,50)

Q3 = np.percentile(x,75)
Q1 = np.percentile(x,25)

IQR = Q3 - Q1

lower =  Q1-1.5*IQR
upper = Q3+1.5*IQR

lowerextreme = Q1 - 3*IQR
upperextreme = Q3 + 3*IQR

mild = x[(x<lower) | (x>upper)]
extreme = x[(x<lowerextreme) | (x>upperextreme)]

print("Median",median)
print("Upper quartile ",Q3)
print("Lower quartile ",Q1)
print("IQR",IQR)

print("Outlier ",mild)
print("Extreme ",extreme )

plt.boxplot(x, vert=False)
plt.xlabel("Width / Length")
plt.title("Modified Boxplot")
plt.show()
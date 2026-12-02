import numpy as np
import matplotlib.pyplot as plt

x = np.array([25.7,26.7,27.2,28.1,28.3,28.8,30.3,30.3,31.4,
              31.4,31.5,31.9,31.9,32.0,32.4,33.9,34.4,34.4,
              35.0,35.5,35.5,36.0,36.0,37.0,37.5,37.5,37.5,
              38.6,39.0,39.1,39.4,40.0,41.0,41.1,42.2,44.6,
              45.8,48.6,51.9,52.9,55.0,62.2,62.7,63.3,64.0,
              ])
print("answer A")
plt.figure(figsize=(8, 5))
plt.hist(x, bins='auto', edgecolor='black', color='skyblue')
plt.title('Histogram of Provided Dataset', fontsize=14)
plt.xlabel('Values', fontsize=12)
plt.ylabel('Frequency', fontsize=12)
plt.grid(axis='y', alpha=0.75)
plt.show()
print("answer B")

me = np.mean(x)
mi = np.min(x)
ma = np.max(x)
ra = ma - mi
va = np.var(x)
std = np.std(x)

print("mean",me)
print("min",mi)
print("max",ma)
print("range",ra)
print("variance",va)
print("standard deviation",std)

print("Answer c ")
median = np.percentile(x,50)
print("median",median)
print("by mean > median so this data is a (positively skewed)s ")
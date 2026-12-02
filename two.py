import matplotlib.pyplot as plt
import numpy as np
import scipy.stats as stats

x = np.array([
    30.3, 39.0, 33.9, 38.6, 44.6, 31.4, 26.7, 51.9, 31.9,
    27.2, 52.9, 45.8, 63.3, 36.0, 64.0, 31.4, 42.2, 41.1,
    37.0, 34.4, 35.5, 62.2, 30.3, 40.0, 36.0, 39.4, 34.4,
    28.3, 39.1, 55.0, 35.0, 28.8, 25.7, 62.7, 32.4, 31.9,
    37.5, 31.5, 32.0, 35.5, 37.5, 41.0, 37.5, 48.6, 28.1
])

mean_val = np.mean(x)
min_val = np.min(x)
max_val = np.max(x)
data_range = max_val - min_val
variance_val = np.var(x, ddof=1)  
std_dev_val = np.std(x, ddof=1)  

print("Answer B")
print(f"Mean             : {mean_val:.2f}")
print(f"Min           : {min_val:.1f}")
print(f"Max           : {max_val:.1f}")
print(f"Range           : {data_range:.1f}")
print(f"Variance           : {variance_val:.2f}")
print(f"Standard Deviation: {std_dev_val:.2f}\n")

skewness = stats.skew(x)

plt.figure(figsize=(8, 5))

bins = np.arange(25, 70, 5) 
plt.hist(x, bins=bins, edgecolor='black', color='skyblue', alpha=0.8)

plt.title('Histogram')
plt.ylabel('Frequency')
plt.show()

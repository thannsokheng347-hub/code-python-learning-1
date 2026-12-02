import numpy as np
import matplotlib.pyplot as plt

x = np.array([
    25.7, 26.7, 27.2, 28.1, 28.3, 28.8, 30.3, 30.3, 31.4, 31.4, 
    31.5, 31.9, 31.9, 32.0, 32.4, 33.9, 34.4, 34.4, 35.0, 35.5, 
    35.5, 36.0, 36.0, 37.0, 37.5, 37.5, 37.5, 38.6, 39.0, 39.1, 
    39.4, 40.0, 41.0, 41.1, 42.2, 44.6, 45.8, 48.6, 51.9, 52.9, 
    55.0, 62.2, 62.7, 63.3, 64.0
])

mi = np.min(x)
ma = np.max(x)
mean = np.mean(x)
data_range = ma - mi
variance = np.var(x)
std_deviation = np.std(x)

print("minimum:", mi)
print("maximum:", ma)
print("mean:", mean)
print("range:", data_range)
print("variance:", variance)
print("standard deviation:", std_deviation)


plt.title('Histogram')
plt.ylabel('Frequency')


plt.show()

import numpy as np
import matplotlib.pyplot as plt

x = np.array([25.7,26.7,27.2,28.1,28.3,28.8,30.3,
              30.3,31.4,31.4,31.5,31.9,31.9,32,32.4,33.9,34.4,34.4,35,
              35.5,35.5,36,36,37,37.5,37.5,37.5,38.6,
              39,39.1,39.4,40,41,41.1,42.2,44.6,45.8,48.6,51.9,52.9,
              55.0,62.2,62.7,63.3,64])

mi = np.min(x)
ma = np.max(x)

me = np.mean(x)

ra = ma - mi

va = np.var(x)

st = np.std(x)
print("minimun",mi)
print("maximun",ma)
print("mean",me)
print("range",ra)
print("variance",va)
print("standard deviation",st)


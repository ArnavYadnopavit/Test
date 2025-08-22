import numpy as np
import matplotlib.pyplot as plt
for i in range(50):
    x=np.random.normal(0,1,10)
    n=np.arange(0,10)
    plt.scatter(n,x)
plt.xlabel("n")
plt.ylabel("$X_n$")
plt.show()
import numpy as np
import matplotlib.pyplot as plt

for i in range(5):
    theta=np.random.uniform(0,2*np.pi)
    n=np.linspace(1,50,50)
    x=np.cos(2*np.pi*0.1*n+theta)
    plt.plot(n,x,label=f"theta={theta:.2f}")

plt.xlabel("n")
plt.ylabel("$X_n$")
plt.legend()
plt.show()



import numpy as np
import matplotlib.pyplot as plt

n=np.arange(1,366)
P=np.array([[0.7, 0.2 ,0.1],[0.3, 0.4 ,0.3],[0.2, 0.3 ,0.5]])
Pi=np.array([1,0,0])
Weather=np.zeros(365)
Weather[0]=1
for i in range(1,365):
    p=np.random.uniform(0,1)
    j=int(Weather[i-1])
    if(P[j][0]>p):
        Weather[i]=0
    elif P[j][1]+P[j][0]>p:
        Weather[i]=1
    else:
        Weather[i]=2

Weather-=1
plt.plot(n,Weather,marker='o')
plt.xlabel("Day")
plt.ylabel("Weather State")
plt.title("Sample Weather Path over 365 Days")
plt.show()
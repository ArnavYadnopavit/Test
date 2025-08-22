import numpy as np
import matplotlib.pyplot as plt

n=np.arange(1,366)
P=np.array([[0.7, 0.2 ,0.1],[0.3, 0.4 ,0.3],[0.2, 0.3 ,0.5]])
Pi=np.array([1,0,0])
M=10000
Weather=np.zeros((M,25))
Sunny=0
Cloudy=0
Rainy=0
Weather[:,0]=0
for k in range(M):
    for i in range(1,25):
        p=np.random.uniform(0,1)
        j=int(Weather[k,i-1])
        if(P[j][0]>p):
            Weather[k,i]=0
        elif P[j][1]+P[j][0]>p:
            Weather[k,i]=1
        else:
            Weather[k,i]=2

for i in range(M):
    if Weather[i,24]==0:
        Sunny+=1
    elif Weather[i,24]==1:
        Cloudy+=1
    else:
        Rainy+=1



print("Sunny: ",Sunny/M,"\nCloudy: ",Cloudy/M,"\nRainy:",Rainy/M)
"""
plt.plot(n,Weather,marker='o')
plt.xlabel("Day")
plt.ylabel("Weather State")
plt.title("Sample Weather Path over 365 Days")
plt.show()"""
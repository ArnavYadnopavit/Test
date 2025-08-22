import numpy as np
import matplotlib.pyplot as plt

P=np.array([[0.5 ,0.5 ,0 ,0],[0.2 ,0.5 ,0.3, 0],[0 ,0.3 ,0.4 ,0.3],[0.1 ,0 ,0.4 ,0.5]])

M=10000
T=0

for i in range(M):
    s=0
    Samples=np.zeros(M)
    Samples[0]=s
    j=1
    while(s!=3 and j<1000):
        prev=int(Samples[j-1])
        s=np.random.choice([0,1,2,3], p=P[prev])
        Samples[j]=s
        j+=1
    T+=j

print(T/M)
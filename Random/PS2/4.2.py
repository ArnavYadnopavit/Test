import numpy as np
import matplotlib.pyplot as plt

P=np.array([[0 ,0.5 ,0.5 ,0 ,0 ,0],
            [0.2 ,0 ,0.8 ,0 ,0 ,0],
            [0 ,0 ,0 ,0.5 ,0.5 ,0],
            [0 ,0 ,0 ,0 ,0.4 ,0.6],
            [0 ,0 ,0 ,0.5 ,0 ,0.5],
            [0 ,0 ,0 ,0.3 ,0.7 ,0]])

N=500
T=100
prev=0
D=np.zeros((6,N))
for i in range(6):
    for k in range(N):
        prev=i
        for l in range(T):
            prev=np.random.choice([0,1,2,3,4,5],p=P[prev])
            if prev==i:
                D[i,k]=1
                break

f=np.sum(D,axis=1)/N

print(f)
            





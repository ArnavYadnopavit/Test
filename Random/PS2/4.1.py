import numpy as np
import matplotlib.pyplot as plt

P=np.array([[0 ,0.5 ,0.5 ,0 ,0 ,0],
            [0.2 ,0 ,0.8 ,0 ,0 ,0],
            [0 ,0 ,0 ,0.5 ,0.5 ,0],
            [0 ,0 ,0 ,0 ,0.4 ,0.6],
            [0 ,0 ,0 ,0.5 ,0 ,0.5],
            [0 ,0 ,0 ,0.3 ,0.7 ,0]])

N=500
T=10
R=np.zeros((6,6))
prev=0
for i in range(6):
    for j in range(6):
        for k in range(N):
            prev=i
            for l in range(10):
                prev=np.random.choice([0,1,2,3,4,5],p=P[prev])
                if prev==j:
                    R[i,j]=1
                    break
            if R[i,j]==1:
                break


print(R)
Com=((R+R.T)/2).astype(int)
print(Com)




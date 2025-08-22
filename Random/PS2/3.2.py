import numpy as np
import matplotlib.pyplot as plt

P=np.array([[0.5 ,0.5 ,0 ,0],[0.2 ,0.5 ,0.3, 0],[0 ,0.3 ,0.4 ,0.3],[0.1 ,0 ,0.4 ,0.5]])

M=1000000
K=[0]
s=1
Samples=np.zeros(M)
Samples[0]=1
j=1
for j in range(M):
    prev=int(Samples[j-1])
    Samples[j]=np.random.choice([0,1,2,3], p=P[prev])
    if(Samples[j]==1):
        K.append(j)
tot=0
for i in range(1,len(K)):
    tot+=K[i]-K[i-1]
m2=tot/len(K)

print(m2)


eigval,eigvec=np.linalg.eig(P.T)
id=np.argmin(np.abs(eigval-1))
pi=np.real(eigvec[:,id])
pi=pi/np.sum(pi)
#print(pi)


print(1/pi[1])
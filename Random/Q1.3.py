import numpy as np
import matplotlib.pyplot as plt
M=10000
y=np.zeros((M,10))
N=5

x=np.random.normal(0,1,(M,10+N-1))
n=np.arange(0,10)
for i in range(10):
    for j in range(N):
        y[:,i]+=x[:,i+int(N/2)-j+1]
    y[:,i]/=N

uY=np.sum(y,axis=0)/M

temp=np.zeros(M)
for i in range (10):
    for j in range(i,10):
        temp[:]+=y[:,i]*y[:,j]

C=np.sum(temp)/M

print(C)



plt.scatter(n,uY)
plt.xlabel("n")
plt.ylabel("$X_n$")
plt.show()
import numpy as np
import matplotlib.pyplot as plt

x=np.arange(1,10001)
def Monte(k=40,n=60,p=0.5,N=5):
    Paths=np.zeros((N,10000))
    Result=np.zeros(N)
    Paths[:,0]=k
    for i in range(N):
        last=9999
        for j in range(1,10000):
            P=(np.random.uniform(0,1)<p)
            if P:
                Paths[i,j]=Paths[i,j-1]+1
                if(Paths[i,j]>n):
                    Result[i]=1
                    last=j
                    plt.scatter(i,j,color="green")
                    break
            else:
                Paths[i,j]=Paths[i,j-1]-1
                if(Paths[i,j]==0):
                    last=j
                    plt.scatter(i,j,color="red")
                    break
        #plt.plot(x[:last],Paths[i,:last],label=f"Path{i}")
    a=np.sum(Result)/N
    print(a)

Monte(N=1000)
plt.show()


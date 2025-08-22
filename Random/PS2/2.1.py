import numpy as np
import matplotlib.pyplot as plt

def lnorm(pi,piprev):
    h=np.sum(pi-piprev)
    return h

def conv(G):
    pi=np.ones(6)/6
    piprev=np.zeros(6)
    iter=0
    while(iter<10000 or lnorm(pi,piprev)>1e-10):
        piprev=pi
        pi=pi@G
        iter+=1
    return pi

P=np.array([[0,0.5,0.5,0,0,0],[0,0,0.5,0.5,0,0],[0.5,0,0,0,0.5,0],[0,0.5,0,0,0,0.5],[0,0,0.5,0,0,0.5],[0.5,0,0,0.5,0,0]])

print(P)
alpha=0.85
J=np.ones((6,6))
G=alpha*P+((1-alpha)/6)*J

print(G)

print(conv(G))
eigvals, eigvecs = np.linalg.eig(G.T)   # transpose -> left eigenvectors

# Find eigenvector for eigenvalue 1
idx = np.argmin(np.abs(eigvals - 1))
stationary = eigvecs[:, idx].real

# Normalize so that entries sum to 1
stationary = stationary / np.sum(stationary)
print(stationary)
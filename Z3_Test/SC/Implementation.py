import numpy as np
from scipy.spatial.distance import cdist
from scipy.linalg import eigh
import matplotlib.pyplot as plt

np.random.seed(0)
X = np.array([[1,2], [2,3],[5,5],[6,7]])

def rbf_kernel(X, gamma=1.0):
    pairwise_dists = cdist(X, X, 'sqeuclidean')
    W = np.exp(-gamma * pairwise_dists)
    return W

def compute_laplacian(W):
    D = np.diag(np.sum(W, axis=1))
    L = D - W
    return L

def spectral_clustering(X, k=2, gamma=1.0):
    W = rbf_kernel(X, gamma=gamma)
    L = compute_laplacian(W)
    eigenvalues, eigenvectors = eigh(L, subset_by_index=[0, k-1])
    print("eigenvalues")
    print(eigenvalues)
    print("eigenvectors")
    print(eigenvectors)
    return eigenvectors[:, :k]

def simple_k_means(E, k):
    centroids = E[np.random.choice(E.shape[0], k, replace=False)]
    
    def assign_clusters(E, centroids):
        distances = cdist(E, centroids, 'euclidean')
        return np.argmin(distances, axis=1)

    for _ in range(10):
        labels = assign_clusters(E, centroids)
        centroids = np.array([E[labels == i].mean(axis=0) for i in range(k)])
    
    return labels

E = spectral_clustering(X, k=2)
labels = simple_k_means(E, 2)

print(labels)

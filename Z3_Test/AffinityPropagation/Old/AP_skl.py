import numpy as np
from sklearn.metrics.pairwise import euclidean_distances

def affinity_propagation(X, max_iter=200, convergence_iter=15, damping=0.5, preference=None):
    n_samples = X.shape[0]
    S = -euclidean_distances(X, squared=True)
    
    if preference is None:
        preference = np.median(S)
    np.fill_diagonal(S, preference)

    A = np.zeros((n_samples, n_samples))
    R = np.zeros((n_samples, n_samples))
    
    for iteration in range(max_iter):
        R_old = R.copy()
        AS = A + S
        for i in range(n_samples):
            for k in range(n_samples):
                R[i, k] = S[i, k] - np.max(AS[i, np.arange(n_samples) != k])
        
        R = damping * R_old + (1 - damping) * R
        
        A_old = A.copy()
        Rp = np.maximum(R, 0)
        for i in range(n_samples):
            for k in range(n_samples):
                if i != k:
                    A[i, k] = np.minimum(0, R[k, k] + np.sum(Rp[np.arange(n_samples) != i, k]))
                else:
                    A[i, k] = np.sum(Rp[np.arange(n_samples) != i, k])
        
        A = damping * A_old + (1 - damping) * A
        
        E = (np.diag(A + R) > 0).astype(int)
        if np.sum(E) == np.sum(np.diag(A + R) > 0):
            if np.sum(E) == n_samples:
                break
    
    exemplars = np.where(np.diag(A + R) > 0)[0]
    labels = np.argmax(S[:, exemplars], axis=1)
    
    return exemplars, labels

# Example usage
X = np.array([[1, 2], [1, 4], [1, 0], [10, 2], [10, 4], [10, 0]])
exemplars, labels = affinity_propagation(X)
print("Exemplars:", exemplars)
print("Labels:", labels)

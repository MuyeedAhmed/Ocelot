import numpy as np

def initialize_parameters(X, k):
    n, d = X.shape
    weights = np.ones(k) / k
    means = X[np.random.choice(n, k, False)]
    covariances = np.array([np.eye(d)] * k)
    return weights, means, covariances

def multivariate_gaussian(X, mean, cov):
    d = X.shape[1]
    cov += np.eye(d) * 1e-6  # Regularization term
    cov_det = np.linalg.det(cov)
    cov_inv = np.linalg.inv(cov)
    norm_const = 1.0 / (np.power((2 * np.pi), float(d) / 2) * np.sqrt(cov_det))
    X_centered = X - mean
    result = np.exp(-0.5 * np.einsum('ij,ij->i', np.dot(X_centered, cov_inv), X_centered))
    return norm_const * result

def expectation_step(X, weights, means, covariances):
    n, k = X.shape[0], weights.shape[0]
    responsibilities = np.zeros((n, k))

    for i in range(k):
        responsibilities[:, i] = weights[i] * multivariate_gaussian(X, means[i], covariances[i])
    
    responsibilities /= responsibilities.sum(1, keepdims=True)
    return responsibilities

def maximization_step(X, responsibilities):
    n, d = X.shape
    k = responsibilities.shape[1]
    N_k = responsibilities.sum(axis=0)

    weights = N_k / n
    means = np.dot(responsibilities.T, X) / N_k[:, np.newaxis]
    covariances = np.zeros((k, d, d))

    for i in range(k):
        X_centered = X - means[i]
        covariances[i] = np.dot(responsibilities[:, i] * X_centered.T, X_centered) / N_k[i]
    
    return weights, means, covariances

def log_likelihood(X, weights, means, covariances):
    n, k = X.shape[0], weights.shape[0]
    likelihood = np.zeros((n, k))

    for i in range(k):
        likelihood[:, i] = weights[i] * multivariate_gaussian(X, means[i], covariances[i])
    
    return np.log(likelihood.sum(axis=1)).sum()

def gmm(X, k, max_iter=100, tol=1e-4):
    weights, means, covariances = initialize_parameters(X, k)
    log_likelihoods = []

    for i in range(max_iter):
        responsibilities = expectation_step(X, weights, means, covariances)
        weights, means, covariances = maximization_step(X, responsibilities)
        log_likelihoods.append(log_likelihood(X, weights, means, covariances))

        if i > 0 and abs(log_likelihoods[-1] - log_likelihoods[-2]) < tol:
            break
    
    return weights, means, covariances, responsibilities

def get_cluster_labels(X, k):
    _, _, _, responsibilities = gmm(X, k)
    labels = np.argmax(responsibilities, axis=1)
    return labels

# Example usage
X = np.array([[11,5], [9,9], [0,9], [4,9], [1,8], [5,2], [2,5], [1,5]])

# Number of clusters
k = 2

# Get clustering labels
labels = get_cluster_labels(X, k)
print(labels)

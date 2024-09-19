import numpy as np
import pandas as pd
from scipy.stats import multivariate_normal

def fit_gaussian_mixture_model(dataset, k, tol=0.001, max_iter=2):
    # Initialization
    data = pd.DataFrame(dataset)
    rows, columns = data.shape
    # np.seterr(divide='ignore')

    pi = np.ones(k) / k
    mu = []
    for i in range(k):
        mu.append(np.array([0.0, 0.0]))

    # Random initialization of means
    for i in range(k):
        mu[i] = data.sample().values[0]
    print(mu)
    # mu[0] = [9,9]
    # mu[1] = [11,5]
    
    sigma = []
    for i in range(k):
        sigma.append(np.cov(dataset, rowvar=False) + np.eye(columns) * 1e-6)
    
    gamma = np.zeros((rows, k))
    conditional_distribution = np.zeros((rows, k))

    # Initial loglikelihood
    # cond_dist = conditional_distribution * pi
    # var1 = np.sum(cond_dist, axis=1)

    # lnvar1 = np.log(var1)
    # loglikelihood = np.sum(lnvar1)

    # Fit model
    difference = 1000
    iterations = 0
    while iterations < max_iter:
        # e-step
        for j in range(k):
            gaussian_distribution = multivariate_normal(mu[j], sigma[j], allow_singular=True)
            conditional_distribution[:, j] = gaussian_distribution.pdf(dataset)
        numerator = pi * conditional_distribution
        denominator = np.sum(numerator, axis=1)[:, np.newaxis]
        gamma = numerator / denominator

        # m-step        
        Nk = np.sum(gamma, axis=0)
        pi = Nk / rows

        for j in range(k):
            mu[j] = np.sum(dataset * gamma[:, j][:, np.newaxis], axis=0) / Nk[j]

        for j in range(k):
            diff = dataset - mu[j]
            sigma[j] = np.dot((gamma[:, j][:, np.newaxis] * diff).T, diff) / Nk[j]
            sigma[j] += np.eye(columns) * 1e-6
        
        # loglikelihood
        
        # cond_dist = conditional_distribution * pi
        # var1 = np.sum(cond_dist, axis=1)
        # lnvar1 = np.log(var1)
        # new_loglikelihood = np.sum(lnvar1)
        
        # difference = new_loglikelihood - loglikelihood
        # loglikelihood = new_loglikelihood
        iterations += 1

    # print('Fit in', iterations, 'iterations.')
    print(gamma)
    # print(gamma)
    predictions = np.argmax(gamma, axis=1)

    return mu, sigma, pi, predictions

# Example usage
# dataset = np.array([[11,5], [9,9], [0,9], [4,9]])
dataset = np.array([[5/2, 1],[9/2, 1],[11/2, 1]])
# dataset = np.array([[8,1], [8,1], [2,1]])
k = 2
mu, sigma, pi, predictions = fit_gaussian_mixture_model(dataset, k)
# print("Means:", mu)
# print("Covariances:", sigma)
# print("Mixing coefficients:", pi)
print("Predictions:", predictions)

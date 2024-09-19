import numpy as np
import math

def exp_approx(x, terms=5):
    return sum([x**i / math.factorial(i) for i in range(terms)])

def RunGmm(dataset, rows, columns, k, run, max_iter=1):
    mu1 = np.array([dataset[i+run] for i in range(k)], dtype=float)
    
    pi1 = np.array([0.5, 0.5])
    
    gamma_og1 = np.zeros((rows, k))

    for itr in range(max_iter):
        gamma1 = np.zeros((rows, k))
        conditional_distribution1 = np.zeros((rows, k))

        for j in range(k):
            for i in range(rows):
                distance_squared1 = np.sum((dataset[i] - mu1[j]) ** 2)
                conditional_distribution1[i][j] = 1 if distance_squared1 == 0 else exp_approx(-distance_squared1 / 2)

        numerators1 = conditional_distribution1 * pi1
        denominators1 = np.sum(numerators1, axis=1)

        for i in range(rows):
            for j in range(k):
                gamma1[i][j] = numerators1[i][j] / denominators1[i]

        Nk1 = np.sum(gamma1, axis=0)
        pi1 = Nk1 / rows

        mu_new1 = np.zeros((k, columns))
        for j in range(k):
            for d in range(columns):
                if Nk1[j] == 0:
                    mu_new1[j][d] = 0
                else:
                    mu_new1[j][d] = np.sum(dataset[:, d] * gamma1[:, j]) / Nk1[j]
        mu1 = mu_new1
        gamma_og1 = gamma1

    predictions1 = np.zeros(rows, dtype=int)
    for i in range(rows):
        predictions1[i] = 0 if gamma_og1[i][0] > gamma_og1[i][1] else 1
    print(gamma1)

    return predictions1
dataset = np.array([[5/2, 1],[9/2, 1],[11/2, 1]])
rows, columns, k = dataset.shape[0], dataset.shape[1], 2

predictions = RunGmm(dataset, rows, columns, k, run=1, max_iter=2)

print("Predictions:", predictions)

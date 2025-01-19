from z3 import *
import numpy as np

def funct(n_samples, dimension):
    s = Solver()

    X = [[Real(f'x_{i}_{j}') for j in range(dimension)] for i in range(n_samples)]
    S = [[Real(f'S_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    for i in range(n_samples):
        for j in range(n_samples):
            s.add(S[i][j] == sum([(X[i][k] - X[j][k])**2 for k in range(dimension)]))
    noise = [[Real(f'noise_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    for i in range(n_samples):
        for j in range(n_samples):
            s.add(noise[i][j] >= -0.01)
            s.add(noise[i][j] <= 0.01)
            s.add(S[i][j] == S[i][j] + noise[i][j])
    total_S = Sum([S[i][j] for i in range(n_samples) for j in range(n_samples)])
    s.add(total_S == 0)

    if s.check() == sat:
        print("Sat: true")
        m = s.model()
        result_X = np.array([[m.evaluate(X[i][j]).as_decimal(5) for j in range(dimension)] for i in range(n_samples)])
        print(result_X)
    else:
        print("Sat: False")

funct(3, 2)




# from z3 import *
# import numpy as np
# from sklearn.metrics.pairwise import euclidean_distances


# rng = np.random.default_rng()

# def func(X):
#     n_samples = X.shape[0]

#     S = -euclidean_distances(X, squared=True)
#     noise = (np.finfo(S.dtype).eps * S + np.finfo(S.dtype).tiny * 100) * rng.standard_normal(size=(n_samples, n_samples))

#     S += noise

#     Sum_S = np.sum(S)
    
#     if Sum_S==0:
#         return True
#     else:
#         return False

# X = np.array([[1, 2], [1, 4], [1, 0], [10, 2], [10, 4], [10, 0]])
# z = func(X)

# print("O?:", z)











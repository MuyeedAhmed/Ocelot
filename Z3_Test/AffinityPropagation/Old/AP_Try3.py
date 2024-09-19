from z3 import *
import numpy as np

def calculate_distance(s, X, S, noise, i, j, dimension):
    distance = sum([(X[i][k] - X[j][k])**2 for k in range(dimension)])
    s.add(S[i][j] == distance + noise[i][j])
    s.add(noise[i][j] >= -0.0000000000000001)
    s.add(noise[i][j] <= 0.0000000000000001)

def funct(n_samples, dimension):
    s = Solver()

    X = [[Real(f'x_{i}_{j}') for j in range(dimension)] for i in range(n_samples)]
    S1 = [[Real(f'S1_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    S2 = [[Real(f'S2_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    
    S1_int = [[Int(f'S1_int_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    S2_int = [[Int(f'S2_int_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]

    noise1 = [[Real(f'noise1_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    noise2 = [[Real(f'noise2_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]

    for i in range(n_samples):
        for j in range(n_samples):
            calculate_distance(s, X, S1, noise1, i, j, dimension)
            calculate_distance(s, X, S2, noise2, i, j, dimension)

    for i in range(n_samples):
        for j in range(n_samples):
            s.add(S1_int[i][j] == ToInt(S1[i][j]))
            s.add(S2_int[i][j] == ToInt(S2[i][j]))
            
    s.add(Or([S1_int[i][j] != S2_int[i][j] for i in range(n_samples) for j in range(n_samples)]))

    if s.check() == sat:
        print("Sat: True")
        m = s.model()
        result_X = np.array([[m.evaluate(X[i][j]).as_decimal(5) for j in range(dimension)] for i in range(n_samples)])
        result_S1_int = np.array([[m.evaluate(S1_int[i][j]) for j in range(n_samples)] for i in range(n_samples)])
        result_S2_int = np.array([[m.evaluate(S2_int[i][j]) for j in range(n_samples)] for i in range(n_samples)])
        result_noise1 = np.array([[m.evaluate(noise1[i][j]).as_decimal(25) for j in range(n_samples)] for i in range(n_samples)])
        result_noise2 = np.array([[m.evaluate(noise2[i][j]).as_decimal(25) for j in range(n_samples)] for i in range(n_samples)])
        print("X:")
        print(result_X)
        print("S1_int:")
        print(result_S1_int)
        print("S2_int:")
        print(result_S2_int)
        print("noise1:")
        print(result_noise1)
        print("noise2:")
        print(result_noise2)
    else:
        print("Sat: False")

funct(3, 2)

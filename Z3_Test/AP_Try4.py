from z3 import *
import numpy as np

def funct(n_samples, dimension, max_iter=20):
    s = Solver()

    X = [[Real(f'x_{i}_{j}') for j in range(dimension)] for i in range(n_samples)]
    Sp1 = [[Real(f'S1_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    Sp2 = [[Real(f'S2_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    S1 = [[Real(f'S1_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    S2 = [[Real(f'S2_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    
    A1_int = [[Int(f'S1_int_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    A2_int = [[Int(f'S2_int_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]

    noise1 = [[Real(f'noise1_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    noise2 = [[Real(f'noise2_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]


    for i in range(n_samples):
        for j in range(n_samples):
            distance = sum([(X[i][k] - X[j][k])**2 for k in range(dimension)])
            Sp1[i][j] = distance
            Sp2[i][j] = distance
            
            s.add(S1[i][j] == Sp1[i][j] + noise1[i][j])
            s.add(S2[i][j] == Sp2[i][j] + noise2[i][j])
            
            s.add(noise1[i][j] >= -0.000000000000001)
            s.add(noise1[i][j] <= 0.000000000000001)
            s.add(noise2[i][j] >= -0.000000000000001)
            s.add(noise2[i][j] <= 0.000000000000001)
            
    A1 = [[Real(f'S1_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    A2 = [[Real(f'S2_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    
    
    for i in range(n_samples):
        for j in range(n_samples):
            A1[i][j] = 0
            
    for iter in range(max_iter):
        for i in range(n_samples):
            for j in range(n_samples):
                A1[i][j] = S1[i][j]*S1[j][i]
                A2[i][j] = S2[i][j]*S2[j][i]
    
    for i in range(n_samples):
        for j in range(n_samples):
            s.add(A1_int[i][j] == If(A1[i][j] - ToInt(A1[i][j]) >= 0.5, ToInt(A1[i][j]) + 1, ToInt(A1[i][j])))
            s.add(A2_int[i][j] == If(A2[i][j] - ToInt(A2[i][j]) >= 0.5, ToInt(A2[i][j]) + 1, ToInt(A2[i][j])))
            
            
    s.add(Or([A1_int[i][j] != A2_int[i][j] for i in range(n_samples) for j in range(n_samples)]))


    if s.check() == sat:
        print("Sat: True")
        m = s.model()
        result_X = np.array([[m.evaluate(X[i][j]).as_decimal(5) for j in range(dimension)] for i in range(n_samples)])
        result_A1_int = np.array([[m.evaluate(A1_int[i][j]) for j in range(n_samples)] for i in range(n_samples)])
        result_A2_int = np.array([[m.evaluate(A2_int[i][j]) for j in range(n_samples)] for i in range(n_samples)])
        result_noise1 = np.array([[m.evaluate(noise1[i][j]).as_decimal(25) for j in range(n_samples)] for i in range(n_samples)])
        result_noise2 = np.array([[m.evaluate(noise2[i][j]).as_decimal(25) for j in range(n_samples)] for i in range(n_samples)])
        print("X:")
        print(result_X)
        print("S1_int:")
        print(result_A1_int)
        print("S2_int:")
        print(result_A2_int)
        print("noise1:")
        print(result_noise1)
        print("noise2:")
        print(result_noise2)
    else:
        print("Sat: False")

funct(3, 2)


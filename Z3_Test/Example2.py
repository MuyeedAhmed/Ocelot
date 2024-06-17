from z3 import *
import numpy as np

def funct(n_samples, dimension):
    s = Solver()

    X = [[Real(f'x_{i}_{j}') for j in range(dimension)] for i in range(n_samples)]
    Sp1 = [[Real(f'S1_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    Sp2 = [[Real(f'S2_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    S1 = [[Real(f'S1_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    S2 = [[Real(f'S2_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    
    S1_int = [[Int(f'S1_int_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    S2_int = [[Int(f'S2_int_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]

    noise1 = [[Real(f'noise1_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    noise2 = [[Real(f'noise2_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]


    for i in range(n_samples):
        for j in range(n_samples):
            distance = sum([(X[i][k] - X[j][k])**2 for k in range(dimension)])
            Sp1[i][j] = distance
            Sp2[i][j] = distance
            
            s.add(S1[i][j] == Sp1[i][j] + noise1[i][j])
            s.add(S2[i][j] == Sp2[i][j] + noise2[i][j])
            
            s.add(noise1[i][j] >= -0.001)
            s.add(noise1[i][j] <= 0.001)
            s.add(noise2[i][j] >= -0.001)
            s.add(noise2[i][j] <= 0.001)
    
    for i in range(n_samples):
        for j in range(n_samples):
            S1_int[i][j] = ToInt(S1[i][j])
            S2_int[i][j] = ToInt(S2[i][j])
            
            
    s.add(Or([S1_int[i][j] != S2_int[i][j] for i in range(n_samples) for j in range(n_samples)]))


    if s.check() == sat:
        print("Sat: True")
        m = s.model()
        result_X = np.array([[m.evaluate(X[i][j]).as_decimal(5) for j in range(dimension)] for i in range(n_samples)])
        result_S1_int = np.array([[m.evaluate(S1_int[i][j]) for j in range(n_samples)] for i in range(n_samples)])
        result_S2_int = np.array([[m.evaluate(S2_int[i][j]) for j in range(n_samples)] for i in range(n_samples)])
        print("X:")
        print(result_X)
        print("S1_int:")
        print(result_S1_int)
        print("S2_int:")
        print(result_S2_int)
    else:
        print("Sat: False")

funct(3, 2)


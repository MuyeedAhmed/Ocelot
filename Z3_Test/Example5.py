from z3 import *
import numpy as np


def Max(*args):
    if len(args) == 1:
        return args[0]
    elif len(args) == 2:
        return If(args[0] > args[1], args[0], args[1])
    else:
        mid = len(args) // 2
        return Max(Max(*args[:mid]), Max(*args[mid:]))

def Min(*args):
    if len(args) == 1:
        return args[0]
    elif len(args) == 2:
        return If(args[0] < args[1], args[0], args[1])
    else:
        mid = len(args) // 2
        return Min(Min(*args[:mid]), Min(*args[mid:]))


def funct(X, n_samples, dimension, max_iter=20, damping=0.5):
    s = Solver()

    # X = [[Real(f'x_{i}_{j}') for j in range(dimension)] for i in range(n_samples)]
    
    Sdist = [[Real(f'S1_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    
    for i in range(n_samples):
        for j in range(n_samples):
            distance = sum([(X[i][k] - X[j][k])**2 for k in range(dimension)])
            Sdist[i][j] = distance

    
    S_flat = [Sdist[i][j] for i in range(n_samples) for j in range(n_samples)]
    median = Real('median')
    n = n_samples * n_samples
    s.add(Sum([If(value < median, 1, 0) for value in S_flat]) <= n // 2)
    s.add(Sum([If(value >= median, 1, 0) for value in S_flat]) <= (n + 1) // 2)
    for i in range(n_samples):
        s.add(Sdist[i][i] == median)
    # for i in range(n_samples):
    #     s.add(Sdist[i][i] == 0)
    
    S1 = [[Real(f'S1_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    S2 = [[Real(f'S2_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    noise1 = [[Real(f'noise1_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    noise2 = [[Real(f'noise2_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]

    for i in range(n_samples):
        for j in range(n_samples):            
            s.add(S1[i][j] == Sdist[i][j] + noise1[i][j])
            s.add(S2[i][j] == Sdist[i][j] + noise2[i][j])
            
            # s.add(noise1[i][j] >= -0.000000000000001)
            # s.add(noise1[i][j] <= 0.000000000000001)
            # s.add(noise2[i][j] >= -0.000000000000001)
            # s.add(noise2[i][j] <= 0.000000000000001)

            s.add(noise1[i][j] >= -0.1)
            s.add(noise1[i][j] <= 0.1)
            s.add(noise2[i][j] >= -0.1)
            s.add(noise2[i][j] <= 0.1)
            
    A1 = [[Real(f'A1_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    A2 = [[Real(f'A2_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    R1 = [[Real(f'R1_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    R2 = [[Real(f'R2_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    
    
    for i in range(n_samples):
        for j in range(n_samples):
            A1[i][j] = 0
            A2[i][j] = 0
            R1[i][j] = 0
            R2[i][j] = 0
            
            
    for iteration in range(max_iter):
        R_old1 = [[Real(f'R_old1_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
        R_old2 = [[Real(f'R_old2_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
        for i in range(n_samples):
            for j in range(n_samples):
                R_old1[i][j] = R1[i][j]
                R_old2[i][j] = R2[i][j]
        
        for i in range(n_samples):
            for k in range(n_samples):
                max_AS1 = If(n_samples > 1, Max(*[A1[i][kk] + S1[i][kk] for kk in range(n_samples) if kk != k]), 0)
                max_AS2 = If(n_samples > 1, Max(*[A2[i][kk] + S2[i][kk] for kk in range(n_samples) if kk != k]), 0)

                R1[i][k] = damping * R_old1[i][k] + (1 - damping) * (S1[i][k] - max_AS1)
                R2[i][k] = damping * R_old2[i][k] + (1 - damping) * (S2[i][k] - max_AS2)
        

        A_old1 = [[Real(f'A_old1_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
        A_old2 = [[Real(f'A_old2_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
        for i in range(n_samples):
            for j in range(n_samples):
                A_old1[i][j] = A1[i][j]
                A_old2[i][j] = A2[i][j]
        for i in range(n_samples):
            for k in range(n_samples):
                sum_Rp1 = Sum([If(j != i, Max(R1[j][k], 0), 0) for j in range(n_samples)])
                sum_Rp2 = Sum([If(j != i, Max(R2[j][k], 0), 0) for j in range(n_samples)])
                if i != k:
                    A1[i][k] = damping * A_old1[i][k] + (1 - damping) * Min(0, R1[k][k] + sum_Rp1)
                    A2[i][k] = damping * A_old2[i][k] + (1 - damping) * Min(0, R2[k][k] + sum_Rp2)
                else:
                    A1[i][k] = damping * A_old1[i][k] + (1 - damping) * sum_Rp1
                    A2[i][k] = damping * A_old2[i][k] + (1 - damping) * sum_Rp2
    
 
        # E1 = [If(A1[i][i] + R1[i][i] > 0, 1, 0) for i in range(n_samples)]
        # E2 = [If(A2[i][i] + R2[i][i] > 0, 1, 0) for i in range(n_samples)]
        # sum_E1 = Sum(E1)
        # sum_E2 = Sum(E2)
        
        exemplars1 = [Bool(f'exemplar_{i}') for i in range(n_samples)]
        exemplars2 = [Bool(f'exemplar_{i}') for i in range(n_samples)]
        for i in range(n_samples):
            exemplars1[i] = (A1[i][i] + R1[i][i] > 0)
            exemplars2[i] = (A2[i][i] + R2[i][i] > 0)
        
        # labels = [Int(f'label_{i}') for i in range(n_samples)]

        
    s.add(Or([exemplars1[i] != exemplars2[i] for i in range(n_samples)]))
    
    
    # s.add(Or([R1[i][j] != R2[i][j] for i in range(n_samples) for j in range(n_samples)]))
        
    

    if s.check() == sat:
        print("Sat: True")
        m = s.model()
        # result_X = np.array([[m.evaluate(X[i][j]).as_decimal(5) for j in range(dimension)] for i in range(n_samples)])
        result_noise1 = np.array([[m.evaluate(noise1[i][j]).as_decimal(25) for j in range(n_samples)] for i in range(n_samples)])
        result_noise2 = np.array([[m.evaluate(noise2[i][j]).as_decimal(25) for j in range(n_samples)] for i in range(n_samples)])
        
        exemplars1_values = [i for i in range(n_samples) if m.eval(exemplars1[i])]
        exemplars2_values = [i for i in range(n_samples) if m.eval(exemplars2[i])]
        
        # print("X:")
        # print(result_X)
        print("noise1:")
        print(result_noise1)
        print("noise2:")
        print(result_noise2)
        
        print(exemplars1_values)
        print(exemplars2_values)
    else:
        print("Sat: False")

X = [[1.1, 2.2], [3.3, 4.4], [5.5, 6.6], [7.7, 8.8], [9.9, 10.0], [11.1, 12.2]]


# X = [[0.125 , -0.5],
#  [0.5, -0.5],
#  [1, 3.72973]]

funct(X, 6,2)


from z3 import *
import numpy as np
from sklearn.metrics.pairwise import euclidean_distances
import time


def Max(*args):
    max_val = args[0]
    for i in range(1, len(args)):
        max_val = If(args[i] > max_val, args[i], max_val)
    return max_val

def Min(*args):
    return If(args[0] < args[1], args[0], args[1])

def funct(n_samples, dimension, max_iter=1, damping=0.5):
        
    
    # preference = np.median(Sdist)
    # np.fill_diagonal(Sdist, preference)
    
    s = Solver()
    X = [[Real(f'x_{i}_{j}') for j in range(dimension)] for i in range(n_samples)]
    # Sp1 = [[Real(f'S1_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    # Sp2 = [[Real(f'S2_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    
    Sdist = [[Real(f'S1_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    
    for i in range(n_samples):
        for j in range(n_samples):
            distance = sum([(X[i][k] - X[j][k])**2 for k in range(dimension)])
            Sdist[i][j] = distance
    """Mean"""
    average = Sum([Sdist[i][j] for i in range(n_samples) for j in range(n_samples)])/(n_samples*n_samples)
    for i in range(n_samples):
        s.add(Sdist[i][i] == average)
    """Median"""
    # S_flat = [Sdist[i][j] for i in range(n_samples) for j in range(n_samples)]
    # median = Real('median')
    # n = n_samples * n_samples
    # s.add(Sum([If(value < median, 1, 0) for value in S_flat]) <= n // 2)
    # s.add(Sum([If(value >= median, 1, 0) for value in S_flat]) <= (n + 1) // 2)
    # for i in range(n_samples):
    #     s.add(Sdist[i][i] == median)

    S1 = [[Real(f'S1_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    S2 = [[Real(f'S2_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    noise1 = [[Real(f'noise1_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    noise2 = [[Real(f'noise2_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]

    for i in range(n_samples):
        for j in range(n_samples):
            distance = sum([(X[i][k] - X[j][k])**2 for k in range(dimension)])
            # Sp1[i][j] = distance
            # Sp2[i][j] = distance
            
            s.add(S1[i][j] == Sdist[i][j] + noise1[i][j])
            s.add(S2[i][j] == Sdist[i][j] + noise2[i][j])
            
            s.add(Or(noise1[i][j] == (2.220446049250313e-16 * S1[i][j] + 2.2250738585072014e-308 * 100) * -6, noise1[i][j] == (2.220446049250313e-16 * S1[i][j] + 2.2250738585072014e-308 * 100) * 6))
            s.add(Or(noise2[i][j] == (2.220446049250313e-16 * S2[i][j] + 2.2250738585072014e-308 * 100) * -6, noise2[i][j] == (2.220446049250313e-16 * S2[i][j] + 2.2250738585072014e-308 * 100) * 6))
            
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
        R_new1 = [[Real(f'R_new1_{i}_{j}_{iteration}') for j in range(n_samples)] for i in range(n_samples)]
        R_new2 = [[Real(f'R_new2_{i}_{j}_{iteration}') for j in range(n_samples)] for i in range(n_samples)]
        A_new1 = [[Real(f'A_new1_{i}_{j}_{iteration}') for j in range(n_samples)] for i in range(n_samples)]
        A_new2 = [[Real(f'A_new2_{i}_{j}_{iteration}') for j in range(n_samples)] for i in range(n_samples)]
        
        for i in range(n_samples):
            for k in range(n_samples):
                max_AS1 = If(n_samples > 1, Max(*[A1[i][kk] + S1[i][kk] for kk in range(n_samples) if kk != k]), 0)
                max_AS2 = If(n_samples > 1, Max(*[A2[i][kk] + S2[i][kk] for kk in range(n_samples) if kk != k]), 0)

                R_new1[i][k] = damping * R1[i][k] + (1 - damping) * (S1[i][k] - max_AS1)
                R_new2[i][k] = damping * R2[i][k] + (1 - damping) * (S2[i][k] - max_AS2)
        
        for i in range(n_samples):
            for k in range(n_samples):        
                sum_Rp1 = Sum([If(j != i, Max(R_new1[j][k], 0), 0) for j in range(n_samples)])
                sum_Rp2 = Sum([If(j != i, Max(R_new2[j][k], 0), 0) for j in range(n_samples)])
                
                if i != k:
                    sum_Rp1 = If(0 < R_new1[k][k] + sum_Rp1, 0, R_new1[k][k] + sum_Rp1)
                    sum_Rp2 = If(0 < R_new2[k][k] + sum_Rp2, 0, R_new2[k][k] + sum_Rp2)

                A_new1[i][k] = damping * A1[i][k] + (1 - damping) * sum_Rp1
                A_new2[i][k] = damping * A2[i][k] + (1 - damping) * sum_Rp2
        
        exemplars1 = [Bool(f'exemplar_{i}_{iteration}') for i in range(n_samples)]
        exemplars2 = [Bool(f'exemplar_{i}_{iteration}') for i in range(n_samples)]
        for i in range(n_samples):
            exemplars1[i] = (A_new1[i][i] + R_new1[i][i] > 0)
            exemplars2[i] = (A_new2[i][i] + R_new2[i][i] > 0)
        
        s.push()
        s.add(Or([exemplars1[i] != exemplars2[i] for i in range(n_samples)]))
        if s.check() == sat:
            print(f"Iteration {iteration + 1}: Exemplars are different.")
            m = s.model()
            result_X = np.array([[m.evaluate(X[i][j]).as_decimal(5) for j in range(dimension)] for i in range(n_samples)])
            print("X:")
            print(result_X)
            exemplars1_values = [i for i in range(n_samples) if m.eval(exemplars1[i])]
            exemplars2_values = [i for i in range(n_samples) if m.eval(exemplars2[i])]
            print(f"Exemplars 1: {exemplars1_values}")
            print(f"Exemplars 2: {exemplars2_values}")
            break
        else:
            print(f"Iteration {iteration + 1}: Exemplars are the same.")
        s.pop()
        
        R1 = R_new1
        R2 = R_new2
        A1 = A_new1
        A2 = A_new2


t0 = time.time()
funct(3, 2, max_iter=20)
print(time.time()-t0)

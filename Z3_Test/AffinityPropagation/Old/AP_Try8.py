from z3 import *
import numpy as np
from sklearn.metrics.pairwise import euclidean_distances
import time


def Max(*args):
    max_val = args[0]
    for i in range(1, len(args)):
        max_val = If(args[i] > max_val, args[i], max_val)
    return max_val

# def Max(*args):
#     if len(args) == 1:
#         return args[0]
#     elif len(args) == 2:
#         return If(args[0] > args[1], args[0], args[1])
#     else:
#         mid = len(args) // 2
#         return Max(Max(*args[:mid]), Max(*args[mid:]))

# def Min(*args):
#     if len(args) == 1:
#         return args[0]
#     elif len(args) == 2:
#         return If(args[0] < args[1], args[0], args[1])
#     else:
#         mid = len(args) // 2
#         return Min(Min(*args[:mid]), Min(*args[mid:]))
def Min(*args):
    return If(args[0] < args[1], args[0], args[1])

def funct(X, n_samples, dimension, max_iter=1, damping=0.5):
        
    Sdist = -euclidean_distances(X, squared=True)
    
    preference = np.median(Sdist)
    np.fill_diagonal(Sdist, preference)
    
    s = Solver()

    S1 = [[Real(f'S1_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    S2 = [[Real(f'S2_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    # noise1 = [[Real(f'noise1_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    noise2 = [[Real(f'noise2_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]

    for i in range(n_samples):
        for j in range(n_samples):            
            # s.add(S1[i][j] == Sdist[i][j] + noise1[i][j])
            s.add(S1[i][j] == Sdist[i][j])
            s.add(S2[i][j] == Sdist[i][j] + noise2[i][j])

            # s.add(noise1[i][j] >= -0.000000000000001, noise1[i][j] <= 0.000000000000001)
            # s.add(noise2[i][j] >= -0.000000000000001, noise2[i][j] <= 0.000000000000001)
            
            # s.add(noise1[i][j] >= -0.0001, noise1[i][j] <= 0.0001)
            s.add(noise2[i][j] >= -0.0001, noise2[i][j] <= 0.0001)
            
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
                sum_Rp2 = Sum([If(j != i, Max(R_new1[j][k], 0), 0) for j in range(n_samples)])
                
                if i != k:
                    sum_Rp1 = If(0 < R_new1[k][k] + sum_Rp1, 0, R_new1[k][k] + sum_Rp1)
                    sum_Rp2 = If(0 < R_new2[k][k] + sum_Rp2, 0, R_new2[k][k] + sum_Rp2)

                A_new1[i][k] = damping * A1[i][k] + (1 - damping) * sum_Rp1
                A_new2[i][k] = damping * A2[i][k] + (1 - damping) * sum_Rp2

                # sum_Rp1 = Sum([If(j != i, Max(R1[j][k], 0), 0) for j in range(n_samples)])
                # sum_Rp2 = Sum([If(j != i, Max(R2[j][k], 0), 0) for j in range(n_samples)])
                # if i != k:
                #     A_new1[i][k] = damping * A1[i][k] + (1 - damping) * If(0 < R_new1[k][k] + sum_Rp1, 0, R_new1[k][k] + sum_Rp1)
                #     A_new2[i][k] = damping * A2[i][k] + (1 - damping) * If(0 < R_new2[k][k] + sum_Rp2, 0, R_new2[k][k] + sum_Rp2)
                #     # A_new1[i][k] = damping * A1[i][k] + (1 - damping) * Min(0, R1[k][k] + sum_Rp1)
                #     # A_new2[i][k] = damping * A2[i][k] + (1 - damping) * Min(0, R2[k][k] + sum_Rp2)
                # else:
                #     A_new1[i][k] = damping * A1[i][k] + (1 - damping) * sum_Rp1
                #     A_new2[i][k] = damping * A2[i][k] + (1 - damping) * sum_Rp2
        
        R1 = R_new1
        R2 = R_new2
        A1 = A_new1
        A2 = A_new2

    exemplars1 = [Bool(f'exemplar_{i}') for i in range(n_samples)]
    exemplars2 = [Bool(f'exemplar_{i}') for i in range(n_samples)]
    for i in range(n_samples):
        exemplars1[i] = (A1[i][i] + R1[i][i] > 0)
        exemplars2[i] = (A2[i][i] + R2[i][i] > 0)
        
    s.add(Or([exemplars1[i] != exemplars2[i] for i in range(n_samples)]))
    # s.add(And([exemplars1[i] == exemplars2[i] for i in range(n_samples)]))
    
        
    

    if s.check() == sat:
        print("Sat: True")
        m = s.model()
        # result_X = np.array([[m.evaluate(X[i][j]).as_decimal(5) for j in range(dimension)] for i in range(n_samples)])
        # result_noise1 = np.array([[m.evaluate(noise1[i][j]).as_decimal(25) for j in range(n_samples)] for i in range(n_samples)])
        result_noise2 = np.array([[m.evaluate(noise2[i][j]).as_decimal(25) for j in range(n_samples)] for i in range(n_samples)])
        
        exemplars1_values = [i for i in range(n_samples) if m.eval(exemplars1[i])]
        exemplars2_values = [i for i in range(n_samples) if m.eval(exemplars2[i])]
        
        print(exemplars1_values)
        print(exemplars2_values)
        # print("X:")
        # print(result_X)
        print("noise1:")
        # print(result_noise1)
        print("noise2:")
        print(result_noise2)
        
        # for i in range(n_samples):
        #     print(f'exemplar1_{i}:', m[exemplars1[i]])
    
        # for i in range(n_samples):
        #     print(f'exemplar2_{i}:', m[exemplars2[i]])
    else:
        print("Sat: False")

X = [[0.99740942, 0.84332644],
#  [0.92454438, 0.26359859],
 [0.27653568, 0.85729576],
#  [0.92870608, 0.39862678],
 [0.10426566, 0.21368486],
 [0.87665619, 0.18443742]]

# X = [[0.125 , -0.5],
#  [0.5, -0.5],
#  [1, 3.72973]]

# t0 = time.time()
# funct(X, 4,2, max_iter=5)
# print(time.time()-t0)

import sys

filename = 'Time_Test_AP_'+sys.argv[1]+'.txt'
# filename = 'Time_Test_AP_M1.txt'

for i in range(1, 21):    
    t0 = time.time()
    funct(X, 4,2, max_iter=i)
    f = open(filename, "a")
    f.write(f"Iter {i}: {time.time()-t0}\n")
    f.close()
    print()

for i in range(20, 40, 5):    
    t0 = time.time()
    funct(X, 4,2, max_iter=i)
    f = open(filename, "a")
    f.write(f"Iter {i}: {time.time()-t0}\n")
    f.close()
    print()





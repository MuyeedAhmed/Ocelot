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
    s = Solver()
    X = [[Real(f'x_{i}_{j}') for j in range(dimension)] for i in range(n_samples)]
    # for i in range(n_samples-1):
    #     s.add(X[i][0] > X[i+1][0])
    Sdist = [[Real(f'Sdist_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    
    for i in range(n_samples):
        for j in range(n_samples):
            # distance = sum([(X[i][k] - X[j][k])**2 for k in range(dimension)])
            Sdist[i][j] = sum([(X[i][k] - X[j][k])**2 for k in range(dimension)])
   
    """Mean"""
    average = Sum([Sdist[i][j] for i in range(n_samples) for j in range(n_samples)])/(n_samples*n_samples)
    for i in range(n_samples):
        s.add(Sdist[i][i] == average)

    S = [[Real(f'S_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    # noise = [[Real(f'noise_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    
    for i in range(n_samples):
        for j in range(n_samples):
            # s.add(S[i][j] == Sdist[i][j] + noise[i][j])            
            # s.add(Or(noise[i][j] == (2.220446049250313e-16 * S[i][j] + 2.2250738585072014e-308 * 100) * -6, noise[i][j] == (2.220446049250313e-16 * S[i][j] + 2.2250738585072014e-308 * 100) * 6))
            s.add(S[i][j] == Sdist[i][j])            
            
    A = [[[Real(f'A_{i}_{j}_{iter}') for j in range(n_samples)] for i in range(n_samples)] for iter in range(max_iter+2)]
    R = [[[Real(f'R_{i}_{j}_{iter}') for j in range(n_samples)] for i in range(n_samples)] for iter in range(max_iter+2)]
    
    for i in range(n_samples):
        for j in range(n_samples):
            s.add(A[0][i][j] == 0)
            s.add(R[0][i][j] == 0)
            
       
    for iteration in range(max_iter):
        for i in range(n_samples):
            for k in range(n_samples):
                max_AS = Max(*[A[iteration][i][kk] + S[i][kk] for kk in range(n_samples) if kk != k])
                new_responsibility = S[i][k] - max_AS
                s.add(R[iteration+1][i][k] == damping * R[iteration][i][k] + (1 - damping) * new_responsibility)

                # R[iteration+1][i][k] = damping * R[iteration][i][k] + (1 - damping) * (S[i][k] - max_AS)
        
        for i in range(n_samples):
            for k in range(n_samples):   
                R_positive = [Max(R[iteration+1][j][k], 0) for j in range(n_samples) if j != i]
                sum_Rp = Sum(R_positive)
                # sum_Rp = Sum([If(j != i, Max(R[iteration+1][j][k], 0), 0) for j in range(n_samples)])
                if i != k:
                    sum_Rp = If(0 < R[iteration+1][k][k] + sum_Rp, 0, R[iteration+1][k][k] + sum_Rp)

                s.add(A[iteration+1][i][k] == damping * A[iteration][i][k] + (1 - damping) * sum_Rp)
        if iteration > 1:
            s.push()
            exemplars_1 = [Bool(f'exemplar_sk_{i}_{iteration}') for i in range(n_samples)]
            exemplars_2 = [Bool(f'exemplar_R_{i}_{iteration}') for i in range(n_samples)]
            
            for i in range(n_samples):
                s.add(exemplars_1[i] == (A[iteration][i][i] + R[iteration][i][i] > 0))
                s.add(exemplars_2[i] == (A[iteration+1][i][i] + R[iteration+1][i][i] > 0))

            s.add(Or([exemplars_1[i] != exemplars_2[i] for i in range(n_samples)]))
            if s.check() == sat:
                print(f"Iteration {iteration + 1}: Exemplars are different.")
                m = s.model()
                result_X = np.array([[m.evaluate(X[i][j]).as_decimal(5) for j in range(dimension)] for i in range(n_samples)])
                print("X:")
                print(result_X)
                exemplars1_values = [i for i in range(n_samples) if m.eval(exemplars_1[i])]
                exemplars2_values = [i for i in range(n_samples) if m.eval(exemplars_2[i])]
                print(f"Exemplars 1: {exemplars1_values}")
                print(f"Exemplars 2: {exemplars2_values}")

            s.pop()




    exemplars_sk = [Bool(f'exemplar_sk_{i}') for i in range(n_samples)]
    exemplars_R = [Bool(f'exemplar_R_{i}') for i in range(n_samples)]
    
    for i in range(n_samples):
        s.add(exemplars_sk[i] == (A[iteration][i][i] + R[iteration][i][i] > 0))
    for i in range(n_samples):
        s.add(exemplars_R[i] == (A[iteration+1][i][i] + R[iteration+1][i][i] > 0))

    s.add(Or([exemplars_sk[i] != exemplars_R[i] for i in range(n_samples)]))
    # s.set("timeout", 10000)
    if s.check() == sat:
        print(f"Iteration {iteration + 1}: Exemplars are different.")
        m = s.model()
        result_X = np.array([[m.evaluate(X[i][j]).as_decimal(5) for j in range(dimension)] for i in range(n_samples)])
        print("X:")
        print(result_X)
        
        # for iter in range(max_iter+2):
        #     print(f"Iteration {iter}:")
        #     print([[m.evaluate(A[iter][i][j]) for j in range(n_samples)] for i in range(n_samples)])
        
        exemplars1_values = [i for i in range(n_samples) if m.eval(exemplars_sk[i])]
        exemplars2_values = [i for i in range(n_samples) if m.eval(exemplars_R[i])]
        print(f"Exemplars 1: {exemplars1_values}")
        print(f"Exemplars 2: {exemplars2_values}")

    else:
        print(f"Iteration {iteration + 1}: Exemplars are the same.")


t0 = time.time()
funct(3, 1, max_iter=20)
print(time.time()-t0)

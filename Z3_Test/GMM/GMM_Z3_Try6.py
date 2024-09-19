from z3 import *
import random
import numpy as np
import math
import time

def exp_approx(x, terms=5):
    return Sum([x**i / math.factorial(i) for i in range(terms)])


def RunGmm(solver, dataset, rows, columns, k, run, max_iter=1):
    mu1 = [[Real(f'mu1_{i}_{j}') for j in range(columns)] for i in range(k)]
    for i in range(k):
        for j in range(columns):
            solver.add(mu1[i][j] == dataset[i+run][j])

    pi1 = [Real("pi1_1"), Real("pi1_2")]
    solver.add(pi1[0] == 0.5)
    solver.add(pi1[1] == 0.5)
    
    gamma_og1 = [[Real(f'gamma_og1_{i}_{j}') for j in range(k)] for i in range(rows)]

    for itr in range(max_iter):
        gamma1 = [[Real(f'gamma1_{i}_{j}_{itr}') for j in range(k)] for i in range(rows)]
        conditional_distribution1 = [[Real(f'cond_dist1_{i}_{j}_{itr}') for j in range(k)] for i in range(rows)]

        for j in range(k):
            for i in range(rows):
                distance_squared1 = Sum([(dataset[i][d] - mu1[j][d]) ** 2 for d in range(columns)])  # Z3 expression for distance squared
                solver.add(conditional_distribution1[i][j] == If(distance_squared1 == 0, 1, exp_approx(-distance_squared1 / 2)))

        numerators1 = [[Real(f'num1_{i}_{j}_{itr}') for j in range(k)] for i in range(rows)]
        denominators1 = [Real(f'denom1_{i}_{itr}') for i in range(rows)]
        for i in range(rows):
            for j in range(k):
                solver.add(numerators1[i][j] == conditional_distribution1[i][j] * pi1[j])
            solver.add(denominators1[i] == Sum(numerators1[i]))

        for i in range(rows):
            for j in range(k):
                solver.add(gamma1[i][j] == numerators1[i][j] / denominators1[i])

        Nk1 = [Sum([gamma1[i][j] for i in range(rows)]) for j in range(k)]
        pi_new1 = [Real(f"pi1_new_1_{itr}"), Real(f"pi1_new_2_{itr}")]
        for j in range(k):
            solver.add(pi_new1[j] == Nk1[j] / rows)

        mu_new1 = [[Real(f'mu1_{i}_{j}_{itr}') for j in range(columns)] for i in range(k)]
        for j in range(k):
            for d in range(columns):
                solver.add(mu_new1[j][d] == If(Nk1[j] == 0, 0, Sum([dataset[i][d] * gamma1[i][j] for i in range(rows)]) / Nk1[j]))

        mu1 = mu_new1
        gamma_og1 = gamma1
        pi1 = pi_new1

    predictions1 = [Int(f'func_pred1_{i}') for i in range(rows)]
    for i in range(rows):
        solver.add(predictions1[i] == If(gamma_og1[i][0] > gamma_og1[i][1], 0, 1))
    
    
    # solver.add(predictions1[0] == 0)
    
    return predictions1, gamma_og1

    
def gmm(rows=3, columns=2, k=2, max_iter=1):
    s = Solver()
    dataset = [[Real(f'ds_{i}_{j}') for j in range(columns)] for i in range(rows)]
    for i in range(rows):
        for j in range(columns):
            s.add(dataset[i][j] != 0)
    s.add(dataset[0][0] > 1)
    s.add(dataset[0][0] < 3)
    s.add(dataset[1][0] > 3)
    s.add(dataset[1][0] < 5)
    s.add(dataset[2][0] > 5)
    s.add(dataset[2][0] < 7)
    predictions1 = [Int(f'pred1_{i}') for i in range(rows)]
    # predictions2 = [Int(f'pred2_{i}') for i in range(rows)]

    predictions1, gg = RunGmm(s, dataset, rows, columns, k, run=1)
    # predictions2 = RunGmm(s, dataset, rows, columns, k, 1)
    
    # s.add(Or([predictions1[i] != predictions2[i] for i in range(rows)]))
    # s.add(predictions1[0] == 0)
    # s.add(predictions1[1] == 1)

    if s.check() == sat:
        print("True")
        model = s.model()
        print("Dataset")
        for i in range(rows):
            print([model.evaluate(dataset[i][j]) for j in range(columns)])
        print("Gamma")
        for i in range(rows):
            print([model.evaluate(gg[i][j]) for j in range(columns)])
        
        prediction_values1 = [model[predictions1[i]] for i in range(rows)]
        
        # prediction_values2 = [model[predictions2[i]] for i in range(rows)]

        print(f"predictions: {prediction_values1}")
        # print(f"predictions: {prediction_values2}")
        
    else:
        print("False")
t0 = time.time()
gmm(max_iter=1)
print(time.time()-t0)
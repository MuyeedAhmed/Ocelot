from z3 import *
import random
import numpy as np
import math
import time

def exp_approx(x, terms=5):
    return Sum([x**i / math.factorial(i) for i in range(terms)])


def gmm(r=3, c=2, k=2, max_iter=1):
    s = Solver()
    rows = r
    columns = c
    dataset = [[Real(f'ds_{i}_{j}') for j in range(columns)] for i in range(rows)]

    mu1 = [[Real(f'mu1_{i}_{j}') for j in range(columns)] for i in range(k)]
    mu2 = [[Real(f'mu2_{i}_{j}') for j in range(columns)] for i in range(k)]
    
    
    for i in range(k):
        for j in range(columns):
            mu1[i][j] = dataset[i][j]
    for i in range(k):
        for j in range(columns):
            mu2[i][j] = dataset[i+1][j]

    
    pi1 = [Real("pi1_1"), Real("pi1_2")]
    s.add(pi1[0] == 0.5)
    s.add(pi1[1] == 0.5)  
    pi2 = [Real("pi2_1"), Real("pi2_2")]
    s.add(pi2[0] == 0.5)
    s.add(pi2[1] == 0.5) 
    
    gamma_og1 = [[Real(f'gamma_og1_{i}_{j}') for j in range(k)] for i in range(rows)]
    gamma_og2 = [[Real(f'gamma_og2_{i}_{j}') for j in range(k)] for i in range(rows)]


    for itr in range(max_iter):
        s.push()
        gamma1 = [[Real(f'gamma1_{i}_{j}_{itr}') for j in range(k)] for i in range(rows)]
        conditional_distribution1 = [[Real(f'cond_dist1_{i}_{j}_{itr}') for j in range(k)] for i in range(rows)]
        gamma2 = [[Real(f'gamma2_{i}_{j}_{itr}') for j in range(k)] for i in range(rows)]
        conditional_distribution2 = [[Real(f'cond_dist2_{i}_{j}_{itr}') for j in range(k)] for i in range(rows)]

        for j in range(k):
            for i in range(rows):
                distance_squared1 = Sum([(dataset[i][d] - mu1[j][d])**2 for d in range(columns)])
                s.add(conditional_distribution1[i][j] == If(distance_squared1 == 0, 1, exp_approx(-distance_squared1 / 2)))

                distance_squared2 = Sum([(dataset[i][d] - mu2[j][d])**2 for d in range(columns)])
                s.add(conditional_distribution2[i][j] == If(distance_squared2 == 0, 1, exp_approx(-distance_squared2 / 2)))

        numerators1 = [[conditional_distribution1[i][j] * pi1[j] for j in range(k)] for i in range(rows)]
        numerators2 = [[conditional_distribution2[i][j] * pi2[j] for j in range(k)] for i in range(rows)]
        denominators1 = [Sum(numerators1[i]) for i in range(rows)]
        denominators2 = [Sum(numerators2[i]) for i in range(rows)]

        for i in range(rows):
            for j in range(k):
                s.add(gamma1[i][j] == numerators1[i][j] / denominators1[i])
                s.add(gamma2[i][j] == numerators2[i][j] / denominators2[i])

        Nk1 = [Sum([gamma1[i][j] for i in range(rows)]) for j in range(k)]
        Nk2 = [Sum([gamma2[i][j] for i in range(rows)]) for j in range(k)]
        pi_new1 = [Real(f"pi1_new_1_{itr}"), Real("pi1_new_2_{itr}")]
        pi_new2 = [Real(f"pi2_new_1_{itr}"), Real("pi2_new_2_{itr}")]

        for j in range(k):
            s.add(pi_new1[j] == Nk1[j] / rows)
            s.add(pi_new2[j] == Nk2[j] / rows)

        mu_new1 = [[Real(f'mu1_{i}_{j}_{itr}') for j in range(columns)] for i in range(k)]
        mu_new2 = [[Real(f'mu2_{i}_{j}_{itr}') for j in range(columns)] for i in range(k)]
        for j in range(k):
            for d in range(columns):
                s.add(mu_new1[j][d] == If(Nk1[j] == 0, 0, Sum([dataset[i][d] * gamma1[i][j] for i in range(rows)]) / Nk1[j]))
                s.add(mu_new2[j][d] == If(Nk2[j] == 0, 0, Sum([dataset[i][d] * gamma2[i][j] for i in range(rows)]) / Nk2[j]))
                
        mu1 = mu_new1
        mu2 = mu_new2
        gamma_og1 = gamma1
        gamma_og2 = gamma2
        pi1 = pi_new1
        pi2 = pi_new2
        # predictions1_tmp = [Int(f'pred1_tmp_{i}_{itr}') for i in range(rows)]
        # predictions2_tmp = [Int(f'pred2_tmp_{i}_{itr}') for i in range(rows)]
        # for i in range(rows):
        #     predictions1_tmp[i] = If(gamma1[i][0] > gamma1[i][1], 0, 1)
        #     predictions2_tmp[i] = If(gamma2[i][0] > gamma2[i][1], 0, 1)
        # s.add(Or([predictions1_tmp[i] != predictions2_tmp[i] for i in range(rows)]))
        s.pop()
    predictions1 = [Int(f'pred1_{i}') for i in range(rows)]
    predictions2 = [Int(f'pred2_{i}') for i in range(rows)]
    for i in range(rows):
        s.add(predictions1[i] == If(gamma_og1[i][0] > gamma_og1[i][1], 0, 1))
        s.add(predictions2[i] == If(gamma_og2[i][0] > gamma_og2[i][1], 0, 1))

    s.add(Or([predictions1[i] == predictions2[i] for i in range(rows)]))
    if s.check() == sat:
        print(predictions1)

        print("True")
        model = s.model()
        print("Dataset")
        evaluated_dataset = []
        for i in range(rows):
            row = []
            for j in range(columns):
                value = model.evaluate(dataset[i][j], model_completion=True)
                row.append(value)
            evaluated_dataset.append(row)
            print(row)

        prediction_values1 = [model[predictions1[i]] for i in range(rows)]
        prediction_values2 = [model[predictions2[i]] for i in range(rows)]
        print(f"predictions: {prediction_values1}")
        print(f"predictions: {prediction_values2}")

        for i in range(rows):
            for j in range(k):
                print(f'gamma_og1_{i}_{j} = {model.evaluate(gamma_og2[i][j])}')        
    else:
        print("False")
t0 = time.time()
gmm(max_iter=20)
print(time.time()-t0)
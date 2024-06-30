from z3 import *
import random
import numpy as np

def exp_approx(x, terms=5):
    return Sum([x**i / math.factorial(i) for i in range(terms)])

def log_approx(x, terms=5):
    return Sum([((-1)**(i+1) * (x - 1)**i) / i for i in range(1, terms + 1)])

def gmm(dataset, k, max_iter=4):
    rows, columns = dataset.shape
    
    s = Solver()
    
    # dataset = [[Real(f'ds_{i}_{j}') for j in range(columns)] for i in range(rows)]

    mu1 = [[Real(f'mu1_{i}_{j}') for j in range(columns)] for i in range(k)]
    mu2 = [[Real(f'mu2_{i}_{j}') for j in range(columns)] for i in range(k)]
    
    # for i in range(k):
    #     for j in range(columns):
    #         mu1[i][j] = dataset[i][j]
    # for i in range(k):
    #     for j in range(columns):
    #         mu2[i][j] = dataset[i+1][j]

    # dsi_k1_1 = Int('dsi1_1')
    # dsi_k2_1 = Int('dsi2_1')
    # s.add(dsi_k1_1 >= 0, dsi_k1_1 < rows)
    # s.add(dsi_k2_1 >= 0, dsi_k2_1 < rows)
    # dsi_k1_2 = Int('dsi1_2')
    # dsi_k2_2 = Int('dsi2_2')
    # s.add(dsi_k1_2 >= 0, dsi_k1_2 < rows)
    # s.add(dsi_k2_2 >= 0, dsi_k2_2 < rows)
    # for index in range(rows):
    #     # s.add(If(dsi_k1 == index, And(mu_init[0][0] == dataset[index][0], mu_init[0][1] == dataset[index][1]), True))
    #     # s.add(If(dsi_k2 == index, And(mu_init[1][0] == dataset[index][0], mu_init[1][1] == dataset[index][1]), True))
    #     s.add(If(dsi_k1_1 == index, And(mu1[0][0] == dataset[index][0], mu1[0][1] == dataset[index][1]), True))
    #     s.add(If(dsi_k2_1 == index, And(mu1[1][0] == dataset[index][0], mu1[1][1] == dataset[index][1]), True))
    #     s.add(If(dsi_k1_2 == index, And(mu2[0][0] == dataset[index][0], mu2[0][1] == dataset[index][1]), True))
    #     s.add(If(dsi_k2_2 == index, And(mu2[1][0] == dataset[index][0], mu2[1][1] == dataset[index][1]), True))
    
    s.add(mu1[0][0] == 10)
    s.add(mu1[0][1] == 5)
    s.add(mu1[1][0] == -9)
    s.add(mu1[1][1] == -9)
    s.add(mu2[0][0] == 0)
    s.add(mu2[0][1] == 9)
    s.add(mu2[1][0] == 4)
    s.add(mu2[1][1] == 9)
    
    pi1 = [Real("pi1_1"), Real("pi1_2")]
    pi1[0] = 0.5    
    pi1[1] = 0.5    
    pi2 = [Real("pi2_1"), Real("pi2_2")]
    pi2[0] = 0.5    
    pi2[1] = 0.5    
    
    gamma_og1 = [[Real(f'gamma_og1_{i}_{j}') for j in range(k)] for i in range(rows)]
    gamma_og2 = [[Real(f'gamma_og2_{i}_{j}') for j in range(k)] for i in range(rows)]

    conditional_iters = []

    for itr in range(max_iter):
        gamma1 = [[Real(f'gamma1_{i}_{j}_{itr}') for j in range(k)] for i in range(rows)]
        conditional_distribution1 = [[Real(f'cond_dist1_{i}_{j}_{itr}') for j in range(k)] for i in range(rows)]
        gamma2 = [[Real(f'gamma2_{i}_{j}_{itr}') for j in range(k)] for i in range(rows)]
        conditional_distribution2 = [[Real(f'cond_dist2_{i}_{j}_{itr}') for j in range(k)] for i in range(rows)]

        conditional_iters.append(conditional_distribution2)

        for j in range(k):
            for i in range(rows):
                distance_squared1 = Sum([(dataset[i][d] - mu1[j][d])**2 for d in range(columns)])
                conditional_distribution1[i][j] = If(distance_squared1 == 0, 1, exp_approx(-distance_squared1 / 2))
                distance_squared2 = Sum([(dataset[i][d] - mu2[j][d])**2 for d in range(columns)])
                conditional_distribution2[i][j] = If(distance_squared2 == 0, 1, exp_approx(-distance_squared2 / 2))

        numerators1 = [[conditional_distribution1[i][j] * pi1[j] for j in range(k)] for i in range(rows)]
        numerators2 = [[conditional_distribution2[i][j] * pi2[j] for j in range(k)] for i in range(rows)]
        denominators1 = [Sum(numerators1[i]) for i in range(rows)]
        denominators2 = [Sum(numerators2[i]) for i in range(rows)]
        # for i in range(rows):
        #     s.add(denominators[i] != 0)
        for i in range(rows):
            for j in range(k):
                gamma1[i][j] = numerators1[i][j] / denominators1[i]
                gamma2[i][j] = numerators2[i][j] / denominators2[i]

        # for i in range(rows):
        #     numerator1 = Sum([conditional_distribution1[i][j] * pi1[j] for j in range(k)])
        #     denominator1 = Sum([conditional_distribution1[i][j] * pi1[j] for j in range(k)])
        #     numerator2 = Sum([conditional_distribution2[i][j] * pi2[j] for j in range(k)])
        #     denominator2 = Sum([conditional_distribution2[i][j] * pi2[j] for j in range(k)])
            
        #     for j in range(k):
        #         gamma1[i][j] = If(denominator1 == 0, 0, numerator1 / denominator1)
        #         gamma2[i][j] = If(denominator2 == 0, 0, numerator2 / denominator2)

        Nk1 = [Sum([gamma1[i][j] for i in range(rows)]) for j in range(k)]
        Nk2 = [Sum([gamma2[i][j] for i in range(rows)]) for j in range(k)]
        pi_new1 = [Real(f"pi1_new_1_{itr}"), Real("pi1_new_2_{itr}")]
        pi_new2 = [Real(f"pi2_new_1_{itr}"), Real("pi2_new_2_{itr}")]

        for j in range(k):
            pi_new1[j] = Nk1[j] / rows
            pi_new2[j] = Nk2[j] / rows

        mu_new1 = [[Real(f'mu1_{i}_{j}_{itr}') for j in range(columns)] for i in range(k)]
        mu_new2 = [[Real(f'mu2_{i}_{j}_{itr}') for j in range(columns)] for i in range(k)]
        for j in range(k):
            for d in range(columns):
                # sum_weighted = Sum([dataset[i][d] * gamma[i][j] for i in range(rows)])
                # mu[j][d] = If(Nk[j] == 0, 0, sum_weighted / Nk[j])
                mu_new1[j][d] = If(Nk1[j] == 0, 0, Sum([dataset[i][d] * gamma1[i][j] for i in range(rows)]) / Nk1[j])
                mu_new2[j][d] = If(Nk2[j] == 0, 0, Sum([dataset[i][d] * gamma2[i][j] for i in range(rows)]) / Nk2[j])
        

        mu1 = mu_new1
        mu2 = mu_new2
        gamma_og1 = gamma1
        gamma_og2 = gamma2
        pi1 = pi_new1
        pi2 = pi_new2
        predictions1_tmp = [Int(f'pred1_tmp_{i}_{itr}') for i in range(rows)]
        predictions2_tmp = [Int(f'pred2_tmp_{i}_{itr}') for i in range(rows)]
        for i in range(rows):
            predictions1_tmp[i] = If(gamma1[i][0] > gamma1[i][1], 0, 1)
            predictions2_tmp[i] = If(gamma2[i][0] > gamma2[i][1], 0, 1)
        s.add(Or([predictions1_tmp[i] != predictions2_tmp[i] for i in range(rows)]))

    predictions1 = [Int(f'pred1_{i}') for i in range(rows)]
    predictions2 = [Int(f'pred2_{i}') for i in range(rows)]
    for i in range(rows):
        s.add(predictions1[i] == If(gamma_og1[i][0] > gamma_og1[i][1], 0, 1))
        s.add(predictions2[i] == If(gamma_og2[i][0] > gamma_og2[i][1], 0, 1))
        # predictions1[i] = If(gamma_og1[i][0] > gamma_og1[i][1], 0, 1)
        # predictions2[i] = If(gamma_og2[i][0] > gamma_og2[i][1], 0, 1)

    s.add(Or([predictions1[i] != predictions2[i] for i in range(rows)]))
    
    if s.check() == sat:
        print("True")
        model = s.model()
        # mu_values = [[model[mu_init[0][0]], model[mu_init[0][1]]],
        #              [model[mu_init[1][0]], model[mu_init[1][1]]]]
        prediction_values1 = [model[predictions1[i]] for i in range(rows)]
        prediction_values2 = [model[predictions2[i]] for i in range(rows)]

        # print(f"dsi: {model[dsi_k1_1]}")
        # print(f"dsi: {model[dsi_k2_1]}")
        
        # print(f"dsi: {model[dsi_k1_2]}")
        # print(f"dsi: {model[dsi_k2_2]}")
        # print(f"mu: {mu_values}")
        print(f"predictions: {prediction_values1}")
        print(f"predictions: {prediction_values2}")
        # print(f"denom_sum: {model.evaluate(denom_sum)}")
        # for i in range(rows):
        #     for j in range(k):
        #         print(f'gamma_og1_{i}_{j} = {model.evaluate(gamma_og2[i][j])}')
        
        # for itr in range(max_iter):
        #     for i in range(rows):
        #         for j in range(k):
        #             if i == 6 and j == 1:
        #                 print(f'gamma1_{i}_{j}_{itr} = {model.evaluate(conditional_iters[itr][i][j])}')
        
    else:
        print("False")

dataset = np.array([[11, 5], [9, 9], [0, 9]])
k = 2
gmm(dataset, k)

from z3 import *
import random


def exp_approx(x, terms=10):
    return Sum([x**i / math.factorial(i) for i in range(terms)])

def log_approx(x, terms=10):
    return Sum([((-1)**(i+1) * (x - 1)**i) / i for i in range(1, terms + 1)])


def gmm(dataset, k, max_iter=100):
    rows, columns = dataset.shape
    
    mu_init = [[Real(f'mu_{i}_{j}') for j in range(columns)] for i in range(k)]
    mu = [[Real(f'mu_{i}_{j}') for j in range(columns)] for i in range(k)]
    
    sigma = [[[Real(f'sigma_{i}_{j}_{l}') for l in range(columns)] for j in range(columns)] for i in range(k)]
    
    s = Solver()
    
    dsi_k1 = Int('dsi1')
    dsi_k2 = Int('dsi2')
    s.add(dsi_k1 >= 3, dsi_k1 < rows)
    s.add(dsi_k2 >= 0, dsi_k2 < rows)
    s.add(dsi_k1 != dsi_k2)
    
    for index in range(rows):
        s.add(If(dsi_k1 == index, And(mu_init[0][0] == dataset[index][0], mu_init[0][1] == dataset[index][1]), True))
        s.add(If(dsi_k2 == index, And(mu_init[1][0] == dataset[index][0], mu_init[1][1] == dataset[index][1]), True))
        
        s.add(If(dsi_k1 == index, And(mu[0][0] == dataset[index][0], mu[0][1] == dataset[index][1]), True))
        s.add(If(dsi_k2 == index, And(mu[1][0] == dataset[index][0], mu[1][1] == dataset[index][1]), True))
    print()
    for i in range(k):
        cov_matrix = np.cov(dataset, rowvar=False) + np.eye(columns) * 1e-6
        for r in range(columns):
            for c in range(columns):
                s.add(sigma[i][r][c] == cov_matrix[r][c])
    
    # pi = [0.5, 0.5]    
    pi = [Real("pi_1"), Real("pi_2")]
    pi[0] = 0.5    
    pi[1] = 0.5    
    
    loglikelihood = Real('loglikelihood')
    loglikelihood = -999999999

    gamma_og = [[Real(f'gamma_{i}_{j}') for j in range(k)] for i in range(rows)]
    conditional_distribution_og = [[Real(f'cond_dist_{i}_{j}') for j in range(k)] for i in range(rows)]

            
    for itr in range(max_iter):
        gamma = [[Real(f'gamma_{i}_{j}_{itr}') for j in range(k)] for i in range(rows)]
        conditional_distribution = [[Real(f'cond_dist_{i}_{j}_{itr}') for j in range(k)] for i in range(rows)]
        for j in range(k):
            for i in range(rows):
                distance_squared = Sum([(dataset[i][d] - mu[j][d])**2 for d in range(columns)])
                s.add(conditional_distribution[i][j] == If(distance_squared == 0, 1, exp_approx(-distance_squared / 2)))

        for i in range(rows):
            numerator = Sum([conditional_distribution[i][j] * pi[j] for j in range(k)])
            denominator = Sum([conditional_distribution[i][j] * pi[j] for j in range(k)])
            for j in range(k):
                s.add(gamma[i][j] == If(denominator == 0, 0, numerator / denominator))

        Nk = [Sum([gamma[i][j] for i in range(rows)]) for j in range(k)]
        pi_new = [Real(f"pi_new_1_{itr}"), Real("pi_new_2_{itr}")]

        for j in range(k):
            s.add(pi_new[j] == Nk[j] / rows)

        mu_new = [[Real(f'mu_{i}_{j}_{itr}') for j in range(columns)] for i in range(k)]
        for j in range(k):
            for d in range(columns):
                # sum_weighted = Sum([dataset[i][d] * gamma[i][j] for i in range(rows)])
                # mu[j][d] = If(Nk[j] == 0, 0, sum_weighted / Nk[j])
                s.add(mu_new[j][d] == If(Nk[j] == 0, 0, Sum([dataset[i][d] * gamma[i][j] for i in range(rows)]) / Nk[j]))
        
        # for j in range(k):
        #     for d in range(columns):
        #         mu[j][d] = mu_new[j][d]
        mu = mu_new

        sigma_new = [[[Real(f'sigma_{i}_{j}_{l}_{itr}') for l in range(columns)] for j in range(columns)] for i in range(k)]

        # Update sigma
        for j in range(k):
            for r in range(columns):
                for c in range(columns):
                    diff = [Real(f'diff_{i}_{r}_{c}_{itr}') for i in range(rows)]
                    for i in range(rows):
                        diff[i] = dataset[i][r] - mu[j][r]
                    s.add(sigma_new[j][r][c] == (Sum([gamma[i][j] * diff[i] * (dataset[i][c] - mu[j][c]) for i in range(rows)]) / Nk[j]) + (If(r == c, 1e-6, 0)))
        sigma = sigma_new
        # # Update loglikelihood
        # cond_dist = [[Real(f'cond_dist_prod_{i}_{j}') for j in range(k)] for i in range(rows)]
        # for i in range(rows):
        #     for j in range(k):
        #         cond_dist[i][j] = conditional_distribution[i][j] * pi_new[j]
                
        # var1 = [Sum([cond_dist[i][j] for j in range(k)]) for i in range(rows)]
        # lnvar1 = [If(var1[i] == 0, -999999999, log_approx(var1[i])) for i in range(rows)]
        # new_loglikelihood = Sum(lnvar1)

        # difference = new_loglikelihood - loglikelihood
        # loglikelihood = new_loglikelihood
        # s.add(difference < 0.001)
        gamma_og = gamma
        conditional_distribution_og = conditional_distribution
        pi = pi_new

    predictions = [Int(f'pred_{i}') for i in range(rows)]
    for i in range(rows):
        s.add(predictions[i] == If(gamma_og[i][0] > gamma_og[i][1], 0, 1))

    # s.add(predictions[4] == 0)
    
    if s.check() == sat:
        print("True")
        model = s.model()
        mu_values = [[model[mu_init[0][0]], model[mu_init[0][1]]],
                     [model[mu_init[1][0]], model[mu_init[1][1]]]]
        prediction_values = [model[predictions[i]] for i in range(rows)]

        print(f"dsi: {model[dsi_k1]}")
        print(f"dsi: {model[dsi_k2]}")
        print(f"mu: {mu_values}")
        print(f"predictions: {prediction_values}")
        # print(f"denom_sum: {model.evaluate(denom_sum)}")

    else:
        print("False")

dataset = np.array([[11, 5], [9, 9], [0, 9], [4, 9], [1, 8], [5, 2], [2, 5], [1, 5]])
k = 2
gmm(dataset, k)

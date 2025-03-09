from z3 import *
import numpy as np


def irls_z3(n_samples, n_features, max_iter=2, tol=1e-6):
    solver = Solver()

    X_data = [[Real(f'X_{i}_{j}') for j in range(n_features)] for i in range(n_samples)]
    y_data = [Real(f'Y_{i}') for i in range(n_samples)]

    for i in range(n_samples):
        solver.add(X_data[i][0] == 1)
    for i in range(n_samples):
        solver.add(Or(y_data[i] == 0, y_data[i] == 1))
    # X_data = np.array([[1, 2,8], [1, 3,8], [1, 5,0], [1, 7,80], [1, 9,5], [1,8, 11]])
    # y_data = np.array([0, 0, 0, 1, 1, 1])

    beta = [[Real(f'beta_{iter}_{j}') for j in range(n_features)] for iter in range(max_iter+1)]
    
    for j in range(n_features):
        solver.add(beta[0][j] == 0)
    
    for iter in range(max_iter):
        # eta = [Real(f'eta_{iter}_{i}') for i in range(n_samples)]
        # p = [Real(f'p_{iter}_{i}') for i in range(n_samples)]
        # z = [Real(f'z_{iter}_{i}') for i in range(n_samples)]
        # for i in range(n_samples):
        #     solver.add(eta[i] == Sum([X_data[i][j] * beta[j] for j in range(n_features)]))
        # for i in range(n_samples):
        #     solver.add(p[i] == 1/(1+2.718281**-eta[i]))
        # W = [p[i] * (1 - p[i]) for i in range(n_samples)]
        # for i in range(n_samples):
        #     solver.add(z[i] == eta[i] + If(W[i] != 0, (y_data[i] - p[i]) / W[i], 0))        
        
        eta = [Sum([X_data[i][j] * beta[iter][j] for j in range(n_features)]) for i in range(n_samples)]
        
        p = [Real(f'p_{iter}_{i}') for i in range(n_samples)]
        for i in range(n_samples):
            solver.add(p[i] == 1/(1+2.718281**-eta[i]))
        
        W = [p[i] * (1 - p[i]) for i in range(n_samples)]
        z = [eta[i] + If(W[i] != 0, (y_data[i] - p[i]) / W[i], 0) for i in range(n_samples)]

        XTWX = [[Sum([X_data[k][i] * W[k] * X_data[k][j] for k in range(n_samples)]) 
                 for j in range(n_features)] for i in range(n_features)]
        XTWz = [Sum([X_data[k][i] * W[k] * z[k] for k in range(n_samples)]) for i in range(n_features)]

        # beta_new = [Real(f'beta_new_{iter}_{j}') for j in range(n_features)]
        # constraints = [Sum([XTWX[i][j] * beta[iter+1][j] for j in range(n_features)]) == XTWz[i] 
        #                for i in range(n_features)]
        # solver.add(*constraints)

        for i in range(n_features):
            solver.add(Sum([XTWX[i][j] * beta[iter+1][j] for j in range(n_features)]) == XTWz[i])


        if solver.check() == sat:
            model = solver.model()
            beta_values = [model[beta[iter+1][j]] for j in range(n_features)]
            print("Coef", beta_values)
            # beta = beta_values
            # eta_values = [model[eta[i]] for i in range(n_samples)]
            # p_values = [model[p[i]] for i in range(n_samples)]
            # z_values = [model[z[i]] for i in range(n_samples)]
            # print("Solved eta:", eta_values)
            # print("Solved p:", p_values)
            # print("Solved z:", z_values)


        else:
            print("Unsolved")
            # break

    # return beta

n_samples = 3
n_features = 2



irls_z3(n_samples, n_features)


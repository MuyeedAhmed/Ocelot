from z3 import *
import numpy as np

def z3_exp(z, terms=4):
    return Sum([(z**i) / math.factorial(i) for i in range(terms)])

def sigmoid(z):
    return 1 / (1 + z3_exp(-z))
    # return If(z < -10, 0, If(z > 10, 1, 0.5 + z / 20))
    # # return 1 / 1 + z*z


def sag_z3(solver, X_data, y_data, n_samples, n_features, coef, intercept, learning_rate=0.01, max_iter=100, tol=1e-4):
    for i in range(n_features):
        solver.add(coef[0][i] == 0)
    solver.add(intercept[0] == 0)
    idx = 1

    for iteration in range(1, max_iter + 1):
        for i in range(n_samples):
            linear_output = Sum([X_data[i][j] * coef[idx - 1][j] for j in range(n_features)]) + intercept[idx - 1]
            # predictions = Real(f"prediction_{idx}")
            # solver.add(predictions == 1/(1+(2.718281 ** -linear_output)))
            predictions = sigmoid(linear_output)

            for j in range(n_features):
                solver.add(coef[idx][j] == coef[idx - 1][j] - learning_rate * (predictions - y_data[i]) * X_data[i][j])
            solver.add(intercept[idx] == intercept[idx - 1] - learning_rate * (predictions - y_data[i]))
            idx += 1
    return idx

def irls_z3(solver, X_data, y_data, n_samples, n_features, beta, max_iter=2, tol=1e-6):
    
    X = [[Real(f'X_{i}_{j}') for j in range(n_features)] for i in range(n_samples)]

    for i in range(n_samples):
        solver.add(X[i][0] == 1)
        for j in range(1, n_features):
            solver.add(X[i][j] == X_data[i][j-1])

    for j in range(n_features):
        solver.add(beta[0][j] == 0)
    
    for iter in range(max_iter):
        eta = [Sum([X[i][j] * beta[iter][j] for j in range(n_features)]) for i in range(n_samples)]
        
        p = [Real(f'p_{iter}_{i}') for i in range(n_samples)]
        for i in range(n_samples):
            solver.add(p[i] == 1/(1+2.718281**-eta[i]))
        
        W = [p[i] * (1 - p[i]) for i in range(n_samples)]
        z = [eta[i] + If(W[i] != 0, (y_data[i] - p[i]) / W[i], 0) for i in range(n_samples)]

        XTWX = [[Sum([X[k][i] * W[k] * X[k][j] for k in range(n_samples)]) 
                 for j in range(n_features)] for i in range(n_features)]
        XTWz = [Sum([X[k][i] * W[k] * z[k] for k in range(n_samples)]) for i in range(n_features)]

        for i in range(n_features):
            solver.add(Sum([XTWX[i][j] * beta[iter+1][j] for j in range(n_features)]) == XTWz[i])


def checkIncon(n_samples, n_features, max_iter=1):
    solver = Solver()

    X_data = [[Real(f'X_data_{i}_{j}') for j in range(n_features)] for i in range(n_samples)]
    y_data = [Real(f'Y_data_{i}') for i in range(n_samples)]

    # for i in range(n_samples):
    #     solver.add(X_data[i][0] == 1)
    for i in range(n_samples):
        solver.add(Or(y_data[i] == 0, y_data[i] == 1))
    # X_data = np.array([[1, 2,8], [1, 3,8], [1, 5,0], [1, 7,80], [1, 9,5], [1,8, 11]])
    # y_data = np.array([0, 0, 0, 1, 1, 1])
    
    '''irls'''
    beta = [[Real(f'beta_{iter}_{j}') for j in range(n_features+1)] for iter in range(max_iter + 1)] 
    irls_z3(solver, X_data, y_data, n_samples, n_features+1, beta, max_iter=max_iter)

    '''sag'''
    # coef = [[Real(f"coef_{i}_{iter}") for i in range(n_features)] for iter in range(max_iter + 1)] 
    # intercept = [Real(f"intercept_{iter}") for iter in range(max_iter + 1)] 
    coef = [[Real(f"coef_{i}_{iter}") for i in range(n_features)] for iter in range((max_iter + 1)*n_samples)]
    intercept = [Real(f"intercept_{iter}") for iter in range((max_iter + 1)*n_samples)]
    idx = 1

    idx = sag_z3(solver, X_data, y_data, n_samples, n_features, coef, intercept, max_iter=max_iter)

    solver.add(beta[max_iter][0] != intercept[idx-1])

    if solver.check() == sat:
        model = solver.model()
        for i in range(n_samples):
            print(f"X[{i}]: {[model[x] for x in X_data[i]]}, y[{i}]: {model[y_data[i]]}")
        print("Sag")
        print(f"\tcoef[{idx-1}] = {[model[c] for c in coef[idx-1]]}")
        print(f"\tintercept[{idx-1}] = {model[intercept[idx-1]]}")

        beta_values = [model[beta[max_iter][j]] for j in range(n_features)]
        print("IRLS: ", beta_values)
    else:
        print("Unsolved")
        # break


n_samples = 3
n_features = 1

checkIncon(n_samples, n_features)






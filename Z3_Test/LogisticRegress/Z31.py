import numpy as np
from z3 import *
import math

def z3_exp(z, terms=1):
    return Sum([(z**i) / math.factorial(i) for i in range(terms)])

def sigmoid(z):
    # return 1 / (1 + z3_exp(-z))
    return If(z < -10, 0, If(z > 10, 1, 0.5 + z / 20))


def logistic_regression(learning_rate=0.01, max_iter=100, tol=1e-4):
    solver = Solver()
    rows = 4
    n_features = 2
    X = [[Real(f"X_{i}_{j}") for j in range(n_features)] for i in range(rows)]
    y = [Int(f"y_{i}") for i in range(rows)]
    for i in range(rows):
        solver.add(Or(y[i] == 0, y[i] == 1))

    coef = [[Real(f"coef_{i}_{iter}") for i in range(n_features)] for iter in range(max_iter + 1)]
    intercept = [Real(f"intercept_{iter}") for iter in range(max_iter + 1)]

    for i in range(n_features):
        solver.add(coef[0][i] == 0)
    solver.add(intercept[0] == 0)

    for iteration in range(1, max_iter + 1):
        for i in range(rows):
            linear_output = Sum([X[i][j] * coef[iteration - 1][j] for j in range(n_features)]) + intercept[iteration - 1]
            predictions = sigmoid(linear_output)
            errors = predictions - y[i]
            grad_w = [errors * X[i][j] for j in range(n_features)]
            grad_b = errors

            for j in range(n_features):
                solver.add(coef[iteration][j] == coef[iteration - 1][j] - learning_rate * grad_w[j])
            solver.add(intercept[iteration] == intercept[iteration - 1] - learning_rate * grad_b)

    final_coef = coef[max_iter]
    final_intercept = intercept[max_iter]

    linear_output = [Sum([X[i][j] * final_coef[j] for j in range(n_features)]) + final_intercept for i in range(rows)]
    proba = [sigmoid(lo) for lo in linear_output]
    Y_pred = [If(p > 0.5, 1, 0) for p in proba]

    solver.add(Y_pred[0] == 0)
    solver.add(Y_pred[1] == 1)
    
    # solver.add(Or([yp == 1 for yp in Y_pred]))
    # solver.add(Or([yp == 0 for yp in Y_pred]))

    if solver.check() == sat:
        model = solver.model()
        print("Sat")
        for i in range(rows):
            print(f"X[{i}]: {[model[x] for x in X[i]]}, y[{i}]: {model[y[i]]}")
    else:
        print("Unsat")

logistic_regression(learning_rate=0.1, max_iter=2, tol=1e-4)

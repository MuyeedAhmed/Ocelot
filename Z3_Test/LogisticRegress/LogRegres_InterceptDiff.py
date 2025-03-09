import numpy as np
from z3 import *
import math
import time

def z3_exp(z, terms=10):
    return Sum([(z**i) / math.factorial(i) for i in range(terms)])

def sigmoid(z):
    return 1 / (1 + z3_exp(-z))
    # return If(z < -10, 0, If(z > 10, 1, 0.5 + z / 20))
    # # return 1 / 1 + z*z


def logistic_regression(learning_rate=0.01, max_iter=100, tol=1e-4):
    solver = Solver()
    rows = 4
    n_features = 2

    X = [[Real(f"X_{i}_{j}") for j in range(n_features)] for i in range(rows)]
    X_b = [[Real(f"X_b_{i}_{j}") for j in range(n_features)] for i in range(rows)]
    
    y = [Int(f"y_{i}") for i in range(rows)]
    y_b = [Int(f"y_b_{i}") for i in range(rows)]

    for i in range(rows):
        for j in range(n_features):
            solver.add(X_b[i][j] == X[rows-i-1][j])
        solver.add(y_b[i] == y[rows-i-1])
            
    for i in range(rows):
        solver.add(Or(y[i] == 0, y[i] == 1))

    ''' Calculate Coef and intercept for run1'''
    coef = [[Real(f"coef_{i}_{iter}") for i in range(n_features)] for iter in range((max_iter + 1)*rows)]
    intercept = [Real(f"intercept_{iter}") for iter in range((max_iter + 1)*rows)]

    for i in range(n_features):
        solver.add(coef[0][i] == 0)
    solver.add(intercept[0] == 0)
    idx = 1
    
    ''' Calculate Coef and intercept for run2'''
    coef_b = [[Real(f"coef_b_{i}_{iter}") for i in range(n_features)] for iter in range((max_iter + 1)*rows)]
    intercept_b = [Real(f"intercept_b_{iter}") for iter in range((max_iter + 1)*rows)]

    for i in range(n_features):
        solver.add(coef_b[0][i] == 0)
    solver.add(intercept_b[0] == 0)
    idx_b = 1

    for iteration in range(1, max_iter + 1):
        ''' Calculate Coef and intercept for run1'''
        for i in range(rows):
            linear_output = Sum([X[i][j] * coef[idx - 1][j] for j in range(n_features)]) + intercept[idx - 1]
            
            predictions = sigmoid(linear_output)
        
            for j in range(n_features):
                solver.add(coef[idx][j] == coef[idx - 1][j] - learning_rate * (predictions - y[i]) * X[i][j])
            solver.add(intercept[idx] == intercept[idx - 1] - learning_rate * (predictions - y[i]))
            idx += 1
        
        ''' Calculate Coef and intercept for run2'''
        for i in range(rows):
            linear_output_b = Sum([X_b[i][j] * coef_b[idx_b - 1][j] for j in range(n_features)]) + intercept_b[idx_b - 1]
            
            predictions_b = sigmoid(linear_output_b)
        
            for j in range(n_features):
                solver.add(coef_b[idx_b][j] == coef_b[idx_b - 1][j] - learning_rate * (predictions_b - y_b[i]) * X_b[i][j])
            solver.add(intercept_b[idx_b] == intercept_b[idx_b - 1] - learning_rate * (predictions_b - y_b[i]))
            idx_b += 1

        
        solver.push()
        start_time = time.time()
        # solver.add(intercept!= intercept_b)
        solver.add(intercept[idx - 1] != intercept_b[idx_b - 1])

        print(solver.statistics())
        
        if solver.check() == sat:
            model = solver.model()
            # print(f"\tlinear_output[{i}] = {model.evaluate(linear_output)}")
            # print(f"\tpredictions[{i}] = {model.evaluate(predictions)}")
            # print("\n Coef")
            # for j in range(n_features):
            #     print("\t", model[coef[idx-1][j]], end='')
            # print()
            print(f"\tintercept_a[{idx-1}] = {model[intercept[idx-1]]}")
            print(f"\tintercept_b[{idx_b-1}] = {model[intercept_b[idx_b-1]]}")
        else:
            print("Unsat at iteration", iteration)

        end_time = time.time()
        # print(f"Time for iteration {iteration}: {end_time - start_time:.6f} seconds")
        with open("TimeLogs/TimeLog_InterceptDiff.txt", "a") as log_file:
            log_file.write(f"Iteration {iteration}: {end_time - start_time:.6f} seconds\n")


        solver.pop()
    
    # solver.add(intercept!= intercept_b)
    
    solver.add(intercept[idx - 1] != intercept_b[idx_b - 1])
    # print(solver.assertions())
    if solver.check() == sat:
        model = solver.model()
        print("Sat")
        for i in range(rows):
            print(f"X[{i}]: {[model[x] for x in X[i]]}, y[{i}]: {model[y[i]]}")

        for i in range(rows):
            print(f"X_b[{i}]: {[model[x] for x in X_b[i]]}, y_b[{i}]: {model[y_b[i]]}")
        print(f"\tintercept[{idx-1}] = {model[intercept[idx-1]]}")
        print(f"\tintercept_b[{idx_b-1}] = {model[intercept_b[idx_b-1]]}")
    else:
        print("Unsat")

logistic_regression(learning_rate=0.1, max_iter=100, tol=1e-4)

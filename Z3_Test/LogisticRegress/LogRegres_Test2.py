import numpy as np
from z3 import *
import math
import time

def z3_exp(z, terms=4):
    return Sum([(z**i) / math.factorial(i) for i in range(terms)])

def sigmoid(z):
    return 1 / (1 + z3_exp(-z))
    # return If(z < -10, 0, If(z > 10, 1, 0.5 + z / 20))
    # return 1 / 1 + z*z


def logistic_regression(rows=4, n_features=2, learning_rate=0.01, max_iter=100, tol=1e-4):
    solver = Solver()
    # rows = 2
    # n_features = 1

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
    coef = [Real(f"coef_{i}") for i in range(n_features)]
    intercept = Real(f"intercept")

    for i in range(n_features):
        coef[i] = RealVal(0)
    intercept == RealVal(0)
    
    ''' Calculate Coef and intercept for run2'''
    coef_b = [Real(f"coef_b_{i}") for i in range(n_features)]
    intercept_b = Real(f"intercept_b")

    for i in range(n_features):
        coef_b[i] = RealVal(0)
    intercept_b = RealVal(0)
    

    for iteration in range(1, max_iter + 1):
        ''' Calculate Coef and intercept for run1'''
        for i in range(rows):
            coef_new = [Real(f"coef_new_{j}_{i}_{iteration}") for j in range(n_features)]
            intercept_new = Real(f"intercept_new_{i}_{iteration}")

            linear_output = Sum([X[i][j] * coef[j] for j in range(n_features)]) + intercept
            
            predictions = sigmoid(linear_output)
        
            for j in range(n_features):
                solver.add(coef_new[j] == coef[j] - learning_rate * (predictions - y[i]) * X[i][j])
            solver.add(intercept_new == intercept - learning_rate * (predictions - y[i]))
        
            coef = coef_new
            intercept = intercept_new
        ''' Calculate Coef and intercept for run2'''
        for i in range(rows):
            coef_b_new = [Real(f"coef_b_new_{j}_{i}_{iteration}") for j in range(n_features)]
            intercept_b_new = Real(f"intercept_b_new_{i}_{iteration}")

            linear_output_b = Sum([X_b[i][j] * coef_b[j] for j in range(n_features)]) + intercept_b
            
            predictions_b = sigmoid(linear_output_b)
        
            for j in range(n_features):
                solver.add(coef_b_new[j] == coef_b[j] - learning_rate * (predictions_b - y_b[i]) * X_b[i][j])
            solver.add(intercept_b_new == intercept_b - learning_rate * (predictions_b - y_b[i]))

            coef_b = coef_b_new
            intercept_b = intercept_b_new

        # solver.push()
        # start_time = time.time()
        # solver.add(intercept!= intercept_b)
        # # solver.add(intercept[idx - 1] != intercept_b[idx_b - 1])

        # # solver.add(intercept[idx - 1] > 0.5)
        # # print(solver.statistics())
        
        # if solver.check() == sat:
        #     model = solver.model()
        #     # print(f"\tlinear_output[{i}] = {model.evaluate(linear_output)}")
        #     # print(f"\tpredictions[{i}] = {model.evaluate(predictions)}")
        #     # print("\n Coef")
        #     # for j in range(n_features):
        #     #     print("\t", model[coef[idx-1][j]], end='')
        #     # print()
        #     print(f"\tintercept_a = {model[intercept]}")
        #     print(f"\tintercept_b = {model[intercept_b]}")
        # else:
        #     print("Unsat at iteration", iteration)

        # end_time = time.time()
        # # print(f"Time for iteration {iteration}: {end_time - start_time:.6f} seconds")
        # with open("TimeLogs/TimeLog_Test2.txt", "a") as log_file:
        #     log_file.write(f"Iteration {iteration}: {end_time - start_time:.6f} seconds\n")


        # solver.pop()
    
    # solver.add(Or(intercept < intercept_b, intercept > intercept_b))
    # solver.add(intercept - intercept_b != 0)

    # solver.add(intercept[idx - 1] != intercept_b[idx_b - 1])
    # print(solver.assertions())
    # with open("Assertions_mi2.txt", "a") as asserts:
    #     for asrtn in solver.assertions():
    #         asserts.write(f"{asrtn}\n")
    if solver.check() == sat:
        model = solver.model()
        print("Sat")
        for i in range(rows):
            print(f"X[{i}]: {[model[x] for x in X[i]]}, y[{i}]: {model[y[i]]}")

        for i in range(rows):
            print(f"X_b[{i}]: {[model[x] for x in X_b[i]]}, y_b[{i}]: {model[y_b[i]]}")
        # print(f"\tintercept = {model[intercept]}")
        # print(f"\tintercept_b = {model[intercept_b]}")
    else:
        print("Unsat")

logistic_regression(2, 1, learning_rate=0.1, max_iter=6, tol=1e-4)

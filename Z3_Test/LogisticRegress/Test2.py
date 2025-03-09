import numpy as np
from z3 import *
import math
import time

def z3_exp(z, terms=4):
    return Sum([(z**i) / math.factorial(i) for i in range(terms)])

def sigmoid(z):
    # return 1 / (1 + z3_exp(-z))
    return If(z < -10, 0, If(z > 10, 1, 0.5 + z / 20))
    # return 1 / 1 + z*z


def logistic_regression(learning_rate=0.01, max_iter=100, tol=1e-4):
    solver = Solver()
    rows = 4
    n_features = 2
    X = [[4,2], [1,2], [3,1],[6,5]]
    # X = [[Real(f"X_{i}_{j}") for j in range(n_features)] for i in range(rows)]
    # Xb = [[Real(f"Xb_{i}_{j}") for j in range(n_features)] for i in range(rows)]
    
    y = [0, 0, 0, 0]
    # y = [Int(f"y_{i}") for i in range(rows)]
    # yb = [Int(f"yb_{i}") for i in range(rows)]

    for i in range(rows):
        solver.add(Or(y[i] == 0, y[i] == 1))
        # solver.add(Or(yb[i] == 0, yb[i] == 1))
 
    coef = [[Real(f"coef_{i}_{iter}") for i in range(n_features)] for iter in range((max_iter + 1)*rows)]
    intercept = [Real(f"intercept_{iter}") for iter in range((max_iter + 1)*rows)]

    for i in range(n_features):
        solver.add(coef[0][i] == 0)
    solver.add(intercept[0] == 0)
    idx = 1

    for iteration in range(1, max_iter + 1):
        linear_output = [[Real(f"linear_output_{i}_{j}_{iteration}") for j in range(n_features)] for i in range(rows)]
        
        for i in range(rows):
            # linear_output = Real(f"linear_output_{i}_{iteration}")
            # solver.add(linear_output == Sum([X[i][j] * coef[idx - 1][j] for j in range(n_features)]) + intercept[idx - 1])
            linear_output = Sum([X[i][j] * coef[idx - 1][j] for j in range(n_features)]) + intercept[idx - 1]
            
            predictions = sigmoid(linear_output)
        
            for j in range(n_features):
                solver.add(coef[idx][j] == coef[idx - 1][j] - learning_rate * (predictions - y[i]) * X[i][j])
            solver.add(intercept[idx] == intercept[idx - 1] - learning_rate * (predictions - y[i]))
            idx += 1
        solver.push()
        start_time = time.time()

        print(f"Iteration {iteration}, {i}:")
        # print(solver.assertions())
        if solver.check() == sat:
            model = solver.model()
            # print(f"\tlinear_output[{i}] = {model.evaluate(linear_output)}")
            # print(f"\tpredictions[{i}] = {model.evaluate(predictions)}")
            # print("\n Coef")
            # for j in range(n_features):
            #     print("\t", model[coef[idx-1][j]], end='')
            # print()
            # print(f"\tintercept[{idx-1}] = {model[intercept[idx-1]]}")
        else:
            print("Unsat at iteration", iteration)

        end_time = time.time()
        print(f"Time for iteration {iteration}: {end_time - start_time:.6f} seconds")
        solver.pop()
        
        # for i in range(rows):
        #     linear_output = Sum([X[i][j] * coef[iteration - 1][j] for j in range(n_features)]) + intercept[iteration - 1]
        #     predictions = sigmoid(linear_output)
        #     errors = predictions - y[i]
        #     grad_w = [errors * X[i][j] for j in range(n_features)]
        #     grad_b = errors

        #     for j in range(n_features):
        #         solver.add(coef[iteration][j] == coef[iteration - 1][j] - learning_rate * grad_w[j])
        #     solver.add(intercept[iteration] == intercept[iteration - 1] - learning_rate * grad_b)

    # final_coef = coef[max_iter]
    # final_intercept = intercept[max_iter]

    # linear_output = [Sum([X[i][j] * final_coef[j] for j in range(n_features)]) + final_intercept for i in range(rows)]
    # proba = [sigmoid(lo) for lo in linear_output]

    # Y_pred = [If(p > 0.5, 1, 0) for p in proba]
    # Y_pred = [Int(f"Y_pred_{i}") for i in range(rows)]
    # for i in range(rows):
    #     If(proba[i] > 0.5, Y_pred[i] == 1, Y_pred[i] == 0)

    # solver.add(Y_pred[0] == 0)
    # solver.add(Y_pred[1] == 1)
    
    # solver.add(Or([yp == 1 for yp in Y_pred]))
    # solver.add(Or([yp == 0 for yp in Y_pred]))
    
    # print(solver.assertions())
    if solver.check() == sat:
        model = solver.model()
        print("Sat")
        # for i in range(rows):
        #     print(f"X[{i}]: {[model[x] for x in X[i]]}, y[{i}]: {model[Y_pred[i]]}")
    else:
        print("Unsat")

logistic_regression(learning_rate=0.1, max_iter=10, tol=1e-4)

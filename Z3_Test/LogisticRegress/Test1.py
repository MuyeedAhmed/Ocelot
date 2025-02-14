import numpy as np
from z3 import *
import math

def z3_exp(z, terms=4):
    return Sum([(z**i) / math.factorial(i) for i in range(terms)])

def sigmoid(z):
    return 1 / (1 + z3_exp(-z))
    # return If(z < -10, 0, If(z > 10, 1, 0.5 + z / 20))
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
 
    coef = [[Real(f"coef_{i}_{iter}") for i in range(n_features)] for iter in range(max_iter + 1)]
    intercept = [Real(f"intercept_{iter}") for iter in range(max_iter + 1)]

    for i in range(n_features):
        solver.add(coef[0][i] == 0)
    solver.add(intercept[0] == 0)

    for iteration in range(1, max_iter + 1):
        linear_output = [[Real(f"linear_output_{i}_{j}_{iteration}") for j in range(n_features)] for i in range(rows)]
        coef_new = [[Real(f"coef_new_{i}_{j}_{iteration}") for j in range(n_features)] for i in range(rows)]
        intercept_new = [Real(f"intercept_new_{i}_{iteration}") for i in range(rows)]
        
        for i in range(rows):
            linear_output = Real(f"linear_output_{i}_{iteration}")
            solver.add(If(
                i == 0,
                linear_output == Sum([X[i][j] * coef[iteration - 1][j] for j in range(n_features)]) + intercept[iteration - 1],
                linear_output == Sum([X[i][j] * coef_new[i - 1][j] for j in range(n_features)]) + intercept_new[i - 1]
            ))

            # linear_output = If(
            #     i == 0,
            #     Sum([X[i][j] * coef[iteration - 1][j] for j in range(n_features)]) + intercept[iteration - 1],
            #     Sum([X[i][j] * coef_new[i - 1][j] for j in range(n_features)]) + intercept_new[i - 1]
            # )
            # if i == 0:
            #     linear_output = Sum([X[i][j] * coef[iteration - 1][j] for j in range(n_features)]) + intercept[iteration - 1]
            # else:
            #     linear_output = Sum([X[i][j] * coef_new[i - 1][j] for j in range(n_features)]) + intercept_new[i - 1]

            predictions = sigmoid(linear_output)
            # predictions = 0.5
            # errors = predictions - y[i]
            
            # grad_w = [Real(f"grad_w_{i}_{j}_{iteration}") for j in range(n_features)]
            # grad_b = Real(f"grad_b_{i}_{iteration}")
            # for j in range(n_features):
            #     solver.add(grad_w[j] == errors * X[i][j])
            # solver.add(grad_b == errors)

            for j in range(n_features):
                solver.add(coef_new[i][j] == coef_new[i - 1][j] - learning_rate * (predictions - y[i]) * X[i][j])
            solver.add(intercept_new[i] == intercept_new[i - 1] - learning_rate * (predictions - y[i]))

            # for j in range(n_features):
            #     solver.add(coef_new[i][j] == coef_new[i - 1][j] - learning_rate * grad_w[j])
            # solver.add(intercept_new[i] == intercept_new[i - 1] - learning_rate * grad_b)
        
        for j in range(n_features):
            solver.add(coef[iteration][j] == coef_new[rows-1][j])
        solver.add(intercept[iteration] == intercept_new[rows-1])

        solver.push()
        print(f"Iteration {iteration}:")
        # print(solver.assertions())
        if solver.check() == sat:
            model = solver.model()
            for i in range(rows):
                # print(f"X[{i}] = {[model.evaluate(X[i][j]) for j in range(n_features)]}, y[{i}] = {model.evaluate(y[i])}")
                print(f"linear_output[{i}] = {model.evaluate(linear_output)}")
                print(f"predictions[{i}] = {model.evaluate(predictions)}")
                # print(f"errors[{i}] = {model.evaluate(errors)}")
                # for j in range(n_features):
                #     print(f"grad_w[{i}][{j}] = {model.evaluate(grad_w[j])}")
                # print(f"grad_b[{i}] = {model.evaluate(grad_b)}")
            for j in range(n_features):
                print(f"coef[{iteration}][{j}] = {model[coef[iteration][j]]}")
            print(f"intercept[{iteration}] = {model[intercept[iteration]]}")
        else:
            print("Unsat at iteration", iteration)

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

logistic_regression(learning_rate=0.1, max_iter=3, tol=1e-4)

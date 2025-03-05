# from NN.Network import NN, RunNN
from z3 import *
import numpy as np
# from sklearn.datasets import load_breast_cancer

def relu(x):
    return If(x > 0, x, 0)

# def sigmoid_approx(x):
#     return x / (1 + Abs(x))
# def sigmoid_approx(x):
#     return If(x >= 2.5, 1, If(x <= -2.5, 0, 0.2 * x + 0.5))
def sigmoid_approx(x):
    return If(x >= 6, 1, If(x <= -6, 0, (x / (2 * (1 + Abs(x))))))

def forward_pass_with_constraints(X, y, W1, b1, W2, b2, W3, b3, solver):
    # l1_size = len(W1[0])
    # l2_size = len(W2[0])
    # print(b1)
    # y_predict = [Real(f'y_pred_{j}') for j in range(len(y))] 

    # # W1_offset = [[Real(f'W1_offset_{i}_{j}') for j in range(l1_size)] for i in range(len(W1))]
    # # W2_offset = [[Real(f'W2_offset_{i}_{j}') for j in range(l2_size)] for i in range(len(W2))]

    # # NewW1 = [[W1[i][j] + W1_offset[i][j] for j in range(l1_size)] for i in range(len(W1))]
    # # NewW2 = [[W2[i][j] + W2_offset[i][j] for j in range(l2_size)] for i in range(len(W2))]

    l1_size = len(W1[0])
    l2_size = len(W2[0])

    y_predict = [Real(f'y_pred_{j}') for j in range(len(y))] 

    for row_idx in range(len(X)):
        X_row = X[row_idx]
        y_row = y[row_idx]

        Z1 = [
            sum([
                RealVal(X_row[i]) * W1[i][j]
                for i in range(len(X_row))
            ]) + b1[0][j]
            for j in range(len(W1[0]))
        ]
        A1 = [relu(Z1[j]) for j in range(len(Z1))]

        Z2 = [
            sum([
                A1[i] * W2[i][j] 
                for i in range(len(A1))
            ]) + b2[0][j]
            for j in range(len(W2[0]))
        ]
        A2 = [relu(Z2[j]) for j in range(len(Z2))]

        Z3 = [
            sum([
                A2[i] * W3[i][j] 
                for i in range(len(A2))
            ]) + b3[0][j]
            for j in range(len(W3[0])) 
        ]
        # print("lz", len(Z3))
        # A3 = [sigmoid_approx(Z3[j]) for j in range(len(Z3))]  
        solver.add(y_predict[row_idx] == If(Z3[0] >= 0.5, 1, 0))

        # A3 = [Real(f'A3_{i}') for i in range(len(Z3))]
        
        # for j in range(len(Z3)):
        #     solver.add(A3[j] == 1 / (1 + 2.7**(-Z3[j])))
        # # y_predict[row_idx] = If(A3[0] >= 0.5, 1, 0)
        # solver.add(y_predict[row_idx] == If(A3[0] >= 0.5, 1, 0))


        # if row_idx == 9:
        #     solver.add(y_predict[row_idx] != y_row[0])
        # else:
        # solver.add(y_predict[row_idx] == y_row[0])

    # return W1_offset, W2_offset, y_predict
    return y_predict

# data = load_breast_cancer()
# X = data.data
# y = data.target.reshape(-1, 1)
# trn = RunNN(X, y, hs1=2, hs2=1, out_size=1, lr = 0.1, epoch=1000)
# nn, predictions, X_filtered, y_filtered, X_wrong, y_wrong = trn.TrainReturnWeights()

# print("NN done", len(X_filtered), len(X_wrong))

# solver = Solver()
# print(predictions.reshape(1, -1))
# # print(predictions[10:20])
# y_predict = forward_pass_with_constraints(X[10:20], predictions[10:20], nn.W1, nn.b1, nn.W2, nn.b2, nn.W3, nn.b3, solver)
# # W1_offset, W2_offset, y_predict = forward_pass_with_constraints(X_filtered[:10], y_filtered[:10], nn.W1, nn.b1, nn.W2, nn.b2, nn.W3, nn.b3, solver)

# if solver.check() == sat:
#     model = solver.model()
#     print("Solution found:")
#     # for i in range(len(W1_offset)):
#     #     for j in range(len(W1_offset[0])):
#     #         print(f"W1_offset[{i}][{j}] =", model[W1_offset[i][j]])
    
#     # for i in range(len(W2_offset)):
#     #     for j in range(len(W2_offset[0])):
#     #         print(f"W2_offset[{i}][{j}] =", model[W2_offset[i][j]])

#     # for i in range(len(W2_offset)):
#     #     print("[", end=", ")
#     #     for j in range(len(W2_offset[0])):
#     #         print(model[W2_offset[i][j]], end=", ")
#     #     print("]")
#     # print("Divide")
#     # for i in range(len(W2_offset)):
#     #     print("[", end=", ")
#     #     for j in range(len(W2_offset[0])):
#     #         print(nn.W2[i][j], end=", ")
#     #     print("]")
#     print("y pred", end=":")
#     for i in range(10):
#         print(model.eval(y_predict[i]), end=", ")
#     print()
#     print("y: ", predictions[10:20].reshape(1,-1)) 
# else:
#     print("No solution found.")


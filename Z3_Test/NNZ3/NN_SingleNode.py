from z3 import *
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from NN import NN
from sklearn.metrics import accuracy_score
import time

class TrainNN:
    def __init__(self):
        self.data = load_breast_cancer()
        
    def ReturnWeights(self):
        X = self.data.data
        y = self.data.target.reshape(-1, 1)
 
        # print(len(self.data.data[:10]))

        scaler = StandardScaler()
        X = scaler.fit_transform(X)
        # X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

        nn = NN(input_size=X.shape[1], hidden_size1=2, hidden_size2=1, output_size=1, learning_rate=0.1)
        
        # nn.train(X_train, y_train, epochs=1000)
        nn.train(X, y, epochs=1000)

        # predictions = nn.predict(X_test)
        predictions = nn.predict(X)
        # print(accuracy_score(y, predictions))

        incorrect_indices = np.where(predictions.flatten() != y.flatten())[0]
        correct_indices = np.where(predictions.flatten() == y.flatten())[0]

        X_wrong = X[incorrect_indices]
        y_wrong = y[incorrect_indices]

        X_filtered = X[correct_indices]
        y_filtered = y[correct_indices]
        # print(y_wrong)
        # print("^y")
        return X, y, X_filtered, y_filtered, X_wrong, y_wrong, nn


def relu(x):
    return If(x > 0, x, 0)

def sigmoid_approx(x):
    return x / (1 + Abs(x))

def forward_pass_with_constraints(X, y, W1, b1, W2, b2, solver, fraction, flipI, l1_sym = -1, l2_sym = -1):
    l1_size = len(W1[0])
    l2_size = len(W2[0])
    # print("Sizes, ", l1_size, l2_size, len(W1), len(W2))
    y_predict = [Real(f'y_pred_{j}') for j in range(len(y))] 

    # W1_offset = []
    W1_offset = [[Real(f'W1_offset_{i}_{j}') for j in range(l1_size)] for i in range(len(W1))]
    W2_offset = [[Real(f'W2_offset_{i}_{j}') for j in range(l2_size)] for i in range(len(W2))]

    # for i in range(len(W1)):
    #     for j in range(l1_size):
    #         if j != 0:
    #            solver.add(W1_offset[i][j] == 0) 

    for i in range(len(W1)):
        for j in range(l1_size):
            if W1[i][j] >= 0:
               solver.add(And(W1_offset[i][j] < W1[i][j]/fraction, W1_offset[i][j] > -W1[i][j]/fraction))
            else:
               solver.add(And(W1_offset[i][j] > W1[i][j]/fraction, W1_offset[i][j] < -W1[i][j]/fraction))

    for i in range(len(W2)):
        for j in range(l2_size):
            if W2[i][j] >= 0:
               solver.add(And(W2_offset[i][j] < W2[i][j]/fraction, W2_offset[i][j] > -W2[i][j]/fraction))
            else:
               solver.add(And(W2_offset[i][j] > W2[i][j]/fraction, W2_offset[i][j] < -W2[i][j]/fraction))


    NewW1 = [[W1[i][j] + W1_offset[i][j] for j in range(l1_size)] for i in range(len(W1))]
    NewW2 = [[W2[i][j] + W2_offset[i][j] for j in range(l2_size)] for i in range(len(W2))]

    for row_idx in range(len(X)):
        X_row = X[row_idx]
        y_row = y[row_idx]

        # Z1 = [Real(f'Z1_{row_idx}_{j}') for j in range(l1_size)]
        # Z1 = [Real(f'Z1_{row_idx}_{j}') for j in range(l1_size)]
        Z1 = [
            sum([
                RealVal(float(X_row[i])) * NewW1[i][j] # NewW1
                for i in range(len(X_row))
            ]) + RealVal(float(b1[0, j]))
            for j in range(len(W1[0]))
        ]
        # Z1 = [sum([RealVal(float(X_row[i])) * NewW1[i][j] for i in range(len(X_row))]) + RealVal(float(b1[j])) for j in range(len(W1[0]))]
        # Z1 = [Sum([RealVal(X_row[i]) * NewW1[i][j] for i in range(len(X_row))]) + b1[j] for j in range(l1_size)]
        A1 = [relu(Z1[j]) for j in range(len(Z1))]
        Z2 = [
            sum([
                A1[i] * NewW2[i][j]
                for i in range(len(A1))
            ]) + RealVal(float(b2[0, j]))
            for j in range(len(W2[0]))
        ]
        # Z2 = [sum(A1[i] * NewW2[i][j] for i in range(len(A1))) + b2[j] for j in range(l2_size)]
        A2 = [relu(Z2[j]) for j in range(len(Z2))]

        Z3 = sum(A2)
        y_prob = sigmoid_approx(Z3)
        
        y_predict[row_idx] = If(y_prob >= 0.5, 1, 0)
        if row_idx == flipI:
            # print("yes")
            solver.add(y_predict[row_idx] != y_row[0])
        else:
            solver.add(y_predict[row_idx] == y_row[0])

    return W1_offset, W2_offset, y_predict

trn = TrainNN()
X, y, X_filtered, y_filtered, X_wrong, y_wrong, nn = trn.ReturnWeights()
print("NN done")
print(len(y_filtered), len(y_wrong))
print(nn.b1[0,3])
X_test = X[:10]
y_test = y[:10]
# X_test = X[10:30]
# y_test = y[10:30]
# print(X_test, y_test)

# for fraction in range(1, 3):
#     print(f"fraction {fraction}")
#     runtime = []
#     for flipI in range(10):
#         # print("Flip point", flipI)
#         time0 = time.time()
#         solver = Solver()
#         solver.push()
#         W1_offset, W2_offset, y_predict = forward_pass_with_constraints(X_test, y_test, nn.W1, nn.b1, nn.W2, nn.b2, solver, fraction, flipI)

#         if solver.check() == sat:
#             model = solver.model()
#             print(f"Flip point {flipI} : solution found")

#             # print("Solution found:")
#             # for i in range(len(W1_offset)):
#             #     for j in range(len(W1_offset[0])):
#             #         print(f"W1_offset[{i}][{j}] =", model[W1_offset[i][j]])
            
#             # for i in range(len(W2_offset)):
#             #     for j in range(len(W2_offset[0])):
#             #         print(f"W2_offset[{i}][{j}] =", model[W2_offset[i][j]])
#             # print("y pred: ", end="")
#             # for i in range(len(y_test)):
#             #     print(model.eval(y_predict[i]), end=", ")
#             # print() 
#         # else:
#         #     print("No solution found.")
#         solver.pop()

#         runtime.append(time.time()-time0)

#     # print(f"Avg time {np.mean(runtime)} Times: {runtime}")
#     print(f"Avg time {np.mean(runtime)}")

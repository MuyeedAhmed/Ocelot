import numpy as np
from ..NN.Network import NN, RunNN
from sklearn.datasets import load_breast_cancer




data = load_breast_cancer()
X = data.data
y = data.target.reshape(-1, 1)

trn = RunNN(X, y, hs1=10, hs2=5, out_size=1, lr = 0.1, epoch=1000)
X_filtered, y_filtered, X_wrong, y_wrong, nn = trn.TrainReturnWeights()
print(len(X_filtered), len(X_wrong))
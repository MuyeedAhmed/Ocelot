import numpy as np
from z3 import *

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

def sigmoidZ3():
    solver = Solver()
    z = RealVal(4)
    S = Real("S")

    solver.add(S == 1/(1+2.718281**-z))

    if solver.check() == sat:
        model = solver.model()
        print(model[S])

sigmoidZ3()
print(sigmoid(4))
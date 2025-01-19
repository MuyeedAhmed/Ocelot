import numpy as np
from z3 import *
import math

def z3_exp(z, terms=1):
    return Sum([(z**i) / math.factorial(i) for i in range(terms)])



def sigmoid(z):
    return If(z < -10, 0, If(z > 10, 1, 0.5 + z / 20))

def logistic_regression():
    solver = Solver()
    a = Real('a')
    b = Real('b')
    c = Real('c')
    solver.add(c>0.5)
    solver.add(b>0.5)
    solver.add(a>0.5)
    
    solver.add(sigmoid(a) == sigmoid(b)*sigmoid(c))
    if solver.check() == sat:
        model = solver.model()
        print("Satisfiable: \n", model[a], model[b], model[c])

        print(sigmoid(model[a]), sigmoid(model[b])*sigmoid(model[c]))
    else:
        print("U")

logistic_regression()

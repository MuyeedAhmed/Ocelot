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
    # solver.add(c>0.5)
    # solver.add(b>0.5)
    # solver.add(a==0.5)
    b = RealVal(2)
    for i in range(3):
        new_b = Real(f"new_b_{i}")
        new_c = Real(f"new_c_{i}")

        solver.add(new_b == a*b)
        solver.add(new_c == new_b - a)

        b = new_b #1 0.5
        c = new_c #0.5 0
    # solver.add(b < 1)
    # solver.add(c < 1)
    solver.add(a > 1)
    # solver.add(sigmoid(a) == sigmoid(b)*sigmoid(c))
    if solver.check() == sat:
        model = solver.model()
        print("Satisfiable: \n", model[a], model[b], model[c])

        # print(sigmoid(model[a]), sigmoid(model[b])*sigmoid(model[c]))
    else:
        print("U")

logistic_regression()

import math
from z3 import *

def log_approx1(x, terms=10):
    return Sum([((-1) ** (i + 1) * (x - 1) ** i) / i for i in range(1, terms + 1)])

def log_approx2(z):
    return If(z == 1.0, 0,
              If(z == 0.5, -1,
                 If(z == 0.25, -2,
                    If(z == 0.125, -3,
                       If(z == 0.0625, -4, 0)))))

def logTest():
    solver = Solver()
    Z = Real("Z")
    
    l1 = log_approx1(Z)
    l2 = log_approx2(Z)
    
    solver.add(l1 != l2)
    
    if solver.check() == sat:
        model = solver.model()
        print("Sat")
        print("Z =", model[Z])
    else:
        print("Unsat")

logTest()

from z3 import *
import numpy as np


def main():
    s = Solver()
    s.set("timeout", 5000)
    n = 3
    X = [Real(f'X_{j}') for j in range(n)]
    Y1 = [Real(f'Y1_{j}') for j in range(n)]
    Y2 = [Real(f'Y2_{j}') for j in range(n)]
    
    dist1 = [[Real(f'dist1_{i}_{j}') for j in range(n)] for i in range(n)]
    dist2 = [[Real(f'dist2_{i}_{j}') for j in range(n)] for i in range(n)]
        
    noise1 = [[Real(f'noise1_{i}_{j}') for j in range(n)] for i in range(n)]
    noise2 = [[Real(f'noise2_{i}_{j}') for j in range(n)] for i in range(n)]

    for i in range(n):
        for j in range(n):
            s.add(Or(noise1[i][j] == -1, noise1[i][j] == 1))
            s.add(Or(noise2[i][j] == -1, noise2[i][j] == 1))

    for i in range(n):
        for j in range(n):
            s.add(dist1[i][j] == (X[i] - X[j])**2 + noise1[i][j]) 
            s.add(dist2[i][j] == (X[i] - X[j])**2 + noise2[i][j]) 

    denominator1 = Real('d1')
    denominator2 = Real('d2')
    denominator1 = Sum([dist1[i][j] for i in range(n) for j in range(n)])/(n*n)
    denominator2 = Sum([dist2[i][j] for i in range(n) for j in range(n)])/(n*n)


    s.add(denominator1 != 0)
    s.add(denominator2 != 0)
    # epsilon = RealVal(1e-6000)
    # s.add(Or(denominator1 > epsilon, denominator1 < -epsilon))
    # s.add(Or(denominator2 > epsilon, denominator2 < -epsilon))

    for i in range(n):
        s.add(Y1[i] == X[i]/denominator1)
        s.add(Y2[i] == X[i]/denominator2)

    s.add(Or([Y1[i] != Y2[i] for i in range(n)]))

    print("Constraints:")
    for constraint in s.assertions():
        print(constraint)


    if s.check() == sat:
        print("sat")
        model = s.model()
        result_X = np.array([model.evaluate(X[i]).as_decimal(5) for i in range(n)])
        print("X")
        print(result_X)
        print("denominator1", model.evaluate(denominator1).as_decimal(5))
        print("denominator2", model.evaluate(denominator2).as_decimal(5))

    else:
        print("unsat")

main()
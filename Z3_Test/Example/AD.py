from z3 import *
import numpy as np

def z3_min(*values):
    if not values:
        raise ValueError("At least one value must be provided")
    
    min_val = values[0]
    for val in values[1:]:
        min_val = If(val < min_val, val, min_val)
    return min_val

def main():
    s = Solver()
    s.set("timeout", 5000)
    n = 3
    X = [Real(f'X_{j}') for j in range(n)]

    dist = [[Real(f'dist_{i}_{j}') for j in range(n)] for i in range(n)]

    labels1 = [Real(f'Y1_{j}') for j in range(n)]
    labels2 = [Real(f'Y2_{j}') for j in range(n)]
    
    S1 = [[Real(f'S1_{i}_{j}') for j in range(n)] for i in range(n)]
    S2 = [[Real(f'S2_{i}_{j}') for j in range(n)] for i in range(n)]
     
    noise1 = [[Real(f'noise1_{i}_{j}') for j in range(n)] for i in range(n)]
    noise2 = [[Real(f'noise2_{i}_{j}') for j in range(n)] for i in range(n)]


    for i in range(n):
        for j in range(n):
            dist[i][j] = (X[i] - X[j])**2
    
    flat_X = [dist[i][j] for i in range(n) for j in range(n)]
    median = Real('median')
    s.add(Sum([If(flat_X[i] <= median, 1, 0) for i in range(n*n)]) >= (n*n // 2))
    s.add(Sum([If(flat_X[i] >= median, 1, 0) for i in range(n*n)]) >= (n*n // 2))

    min1 = [Real(f'min1_{i}') for i in range(n)]
    min2 = [Real(f'min2_{i}') for i in range(n)]


    for i in range(n):
        dist[i][i] = median

    for i in range(n):
        for j in range(n):
            s.add(Or(noise1[i][j] == -1, noise1[i][j] == 1))
            s.add(Or(noise2[i][j] == -1, noise2[i][j] == 1))

            s.add(S1[i][j] == dist[i][j] + noise1[i][j]) 
            s.add(S2[i][j] == dist[i][j] + noise2[i][j]) 


    # for i in range(n):
    #     s.add(labels1[i] == z3_min(*S1[i]))
    #     s.add(labels2[i] == z3_min(*S2[i]))
    for i in range(n):
        s.add(min1[i] == z3_min(*S1[i]))
        s.add(min2[i] == z3_min(*S2[i]))

        for j in range(n):
            s.add(Implies(min1[i] == S1[i][j], labels1[i] == j))
        for j in range(n):
            s.add(Implies(min2[i] == S2[i][j], labels2[i] == j))
    # for i in range(n):
    #     s.add(If(Or([dist1[i][j] < mean1 for j in range(n)]), labels1[i] == 0, labels1[i] == 1))
    #     s.add(If(Or([dist2[i][j] < mean2 for j in range(n)]), labels2[i] == 0, labels2[i] == 1))


    s.add(Or([labels1[i] != labels2[i] for i in range(n)]))

    print("Constraints:")
    for constraint in s.assertions():
        print(constraint)


    if s.check() == sat:
        print("sat")
        model = s.model()
        result_X = np.array([model.evaluate(X[i]).as_decimal(5) for i in range(n)])
        print("X")
        print(result_X)
        print("L1", np.array([model.evaluate(labels1[i]).as_decimal(5) for i in range(n)]))
        print("L2", np.array([model.evaluate(labels2[i]).as_decimal(5) for i in range(n)]))

    else:
        print("unsat")

main()
from z3 import *


def foo(iter):
    n = 2
    s = Solver()

    X = [[Real(f'A_{i}_{j}') for j in range(n)] for i in range(n)]
    A = [[Real(f'A_{i}_{j}') for j in range(n)] for i in range(n)]
    p = Real("p")
    s.add(p == 0.5)
    # p = 0.5    
    for _ in range(iter):
        # s.push()
        B = [[Real(f'B_{i}_{j}') for j in range(n)] for i in range(n)]
        for i in range(n):
            for j in range(n):
                B[i][j] = X[i][j] * p
                A[i][j] = X[i][j] + B[i][j]
        # p = Sum([A[i][j] for i in range(n) for j in range(n)])/(n*n)
        sum_A = Sum([A[i][j] for i in range(n) for j in range(n)])
        new_p = Real(f'p_{_}')
        s.add(new_p == sum_A / (n * n))
        p = new_p 
        
        # s.pop()
    for i in range(n):
        for j in range(n):
            s.add(X[i][j] == 3)
    
    

    if s.check() == sat:
        model = s.model()
        print("Matrix X:")
        for i in range(n):
            print([model.evaluate(X[i][j]) for j in range(n)])
        print("Matrix A:")
        for i in range(n):
            print([model.evaluate(A[i][j]) for j in range(n)])
        print("Matrix B:")
        for i in range(n):
            print([model.evaluate(B[i][j]) for j in range(n)])
        print(model.evaluate(p))
    else:
        print("No solution found.")


import numpy as np
def bar(iter):
    X = np.array([[3, 3], [3, 3]], dtype=float)
    A = np.array([[0, 0], [0, 0]], dtype=float)
    B = np.array([[0, 0], [0, 0]], dtype=float)
    p = 0.5
    n=2
    for _ in range(iter):
        for i in range(n):
            for j in range(n):
                B[i][j] = X[i][j] * p
                A[i][j] = X[i][j] + B[i][j]
        
        p = np.mean(A)
        
    print("A", A)
    print("B", B)
    print("p", p)
foo(2)
print()
bar(2)
from z3 import *

n = 5
k = 2

X = [[Real(f'X_{i}_{d}') for d in range(2)] for i in range(n)]
W = [[Real(f'W_{i}_{j}') for j in range(n)] for i in range(n)]
D = [[Real(f'D_{i}_{j}') if i == j else RealVal(0) for j in range(n)] for i in range(n)]
L = [[Real(f'L_{i}_{j}') for j in range(n)] for i in range(n)]
gamma = Real('gamma')

distances = [[Sum([(X[i][d] - X[j][d]) ** 2 for d in range(2)]) if i != j else 0 for j in range(n)] for i in range(n)]

constraints = []
for i in range(n):
    for j in range(n):
        constraints.append(W[i][j] == 1 / (1 + distances[i][j]))  # W is inversely proportional to the distance -- simplified

for i in range(n):
    constraints.append(D[i][i] == Sum([W[i][j] for j in range(n)]))

constraints += [
    L[i][j] == D[i][i] - W[i][j] if i == j else L[i][j] == -W[i][j]
    for i in range(n) for j in range(n)
]

v = [[Real(f'v_{i}_{j}') for j in range(n)] for i in range(k)]
lam = [Real(f'lam_{i}') for i in range(k)]

eigen_equations = []
for i in range(k):
    eigen_equations += [
        Sum([L[row][col] * v[i][col] for col in range(n)]) == lam[i] * v[i][row]
        for row in range(n)
    ]

s = Solver()
s.add(constraints)
s.add(eigen_equations)

if s.check() == sat:
    model = s.model()

    print("Laplacian Matrix L:")
    for i in range(n):
        print([model[L[i][j]] if model[L[i][j]] is not None else 0 for j in range(n)])
    
    print("\nWeight Matrix W:")
    for i in range(n):
        print([model[W[i][j]] if model[W[i][j]] is not None else 0 for j in range(n)])

    print("\nDegree Matrix D:")
    for i in range(n):
        print([model[D[i][j]] if model[D[i][j]] is not None else 0 for j in range(n)])

    print("\nData Points X:")
    for i in range(n):
        print([model[X[i][d]] if model[X[i][d]] is not None else 0 for d in range(2)])
else:
    print("No solution found.")

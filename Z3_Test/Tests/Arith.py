from z3 import *

X = Int('X')

solver = Solver()

solver.add(X == 15**3 + 1)

if solver.check() == sat:
    model = solver.model()
    print(f"X: {model[X]}")




# def GetLength(S):
#     R = 0
#     while R < len(S):
#         R += 1

#     return R

# def T():
#     S = "ABSCNSJAKS"
#     K = GetLength(S)
#     print(K)
# T()
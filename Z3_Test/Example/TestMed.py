from z3 import *
import numpy as np
# Define the size of the matrix
n = 3  # Example size, replace with your n
X = [[Real(f'X_{i}_{j}') for j in range(n)] for i in range(n)]

# Flatten the matrix into a list
m = len(flat_X)

# Define the median as a Z3 real variable

# Create a solver instance
solver = Solver()

flat_X = [X[i][j] for i in range(n) for j in range(n)]
median = Real('median')
solver.add(Sum([If(flat_X[i] <= median, 1, 0) for i in range(m)]) >= (m // 2))
solver.add(Sum([If(flat_X[i] >= median, 1, 0) for i in range(m)]) >= (m // 2))


solver.add(median > 10)
# Solve for the median
if solver.check() == sat:
    model = solver.model()
    result_X = np.array([model.evaluate(X[i][j]).as_decimal(5) for i in range(n) for j in range(n)])
    print("X")
    print(result_X)
    median_value = model[median]
    print("Median:", median_value)
else:
    print("No solution found")

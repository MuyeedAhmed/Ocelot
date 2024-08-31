from z3 import *

def complex_nonlinear_problem(n):
    # Create Z3 solver instance
    solver = Solver()

    # Define a large number of variables
    x = [Real(f'x_{i}') for i in range(n)]
    y = [Real(f'y_{i}') for i in range(n)]
    z = [Real(f'z_{i}') for i in range(n)]

    # Add complex non-linear constraints
    for i in range(n):
        solver.add(x[i]**2 + y[i]**2 + z[i]**2 == 1)  # High-dimensional sphere
        solver.add(x[i]**3 + y[i]**3 == z[i]**2)      # Non-linear relationship

    # Add constraints that create a large search space
    for i in range(n):
        for j in range(i+1, n):
            solver.add(x[i] + y[j] > 1)
            solver.add(z[i] - x[j] < 0.5)

    # # Add a final complex constraint
    # solver.add(Sum([x[i]*y[i] + z[i] for i in range(n)]) == n/2)

    # Check satisfiability
    # print("Starting to check satisfiability...")
    result = solver.check()
    if result == sat:
        print("Satisfiable")
        model = solver.model()
        for i in range(n):
            print(f"x[{i}] = {model[x[i]]}")
            print(f"y[{i}] = {model[y[i]]}")
            print(f"z[{i}] = {model[z[i]]}")
    else:
        print("Unsatisfiable")
import time
if __name__ == "__main__":
    n = 100

    for n in range(5):
        t0 = time.time()
        complex_nonlinear_problem(n)
        print(n, ": ", time.time() - t0)

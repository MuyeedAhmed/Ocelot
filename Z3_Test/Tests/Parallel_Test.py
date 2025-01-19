from z3 import *

# Enable parallel mode
set_param("parallel.enable", True)
set_param("parallel.threads.max", 8)  # Adjust based on your CPU cores

# Create a computationally heavy SAT problem
def create_large_sat_problem(n_vars, n_clauses):
    # Create n_vars boolean variables
    variables = [Bool(f'x{i}') for i in range(n_vars)]
    
    clauses = []
    for i in range(n_clauses):
        # Randomly create clauses with 3 variables per clause
        clauses.append(Or(variables[i % n_vars], Not(variables[(i + 1) % n_vars]), variables[(i + 2) % n_vars]))
    return clauses

# Problem configuration
n_vars = 50000  # Increase number of variables
n_clauses = 500000  # Increase number of clauses

# Generate the SAT problem
problem = create_large_sat_problem(n_vars, n_clauses)

# Create a solver using the psat tactic
tactic = Tactic("psat")
solver = tactic.solver()

# Add the problem to the solver
solver.add(problem)

# Solve the problem and measure time
import time
start = time.time()
result = solver.check()
end = time.time()

# Print results
print(f"Result: {result}")
print(f"Solved in {end - start:.2f} seconds")

# Instructions for monitoring CPU usage
print("Run a system monitor (e.g., htop or Task Manager) to observe CPU utilization during this test.")

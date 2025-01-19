from z3 import Solver, Int, sat
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

# Function to create and solve a Z3 problem
def solve_problem(instance_id):
    x, y = Int(f"x_{instance_id}"), Int(f"y_{instance_id}")
    solver = Solver()
    solver.add(x + y == 10)
    solver.add(x - y == 2)
    result = solver.check()
    if result == sat:
        return solver.model()
    else:
        return None

# Regular Sequential Implementation
def regular_solver(num_instances):
    results = []
    for i in range(num_instances):
        results.append(solve_problem(i))
    return results

# Parallel Implementation using ThreadPoolExecutor
def parallel_solver(num_instances):
    results = []
    with ThreadPoolExecutor() as executor:
        futures = {executor.submit(solve_problem, i): i for i in range(num_instances)}
        for future in as_completed(futures):
            results.append(future.result())
    return results

# Number of instances to solve
num_instances = 100

# Measure time for regular_solver
start = time.time()
regular_results = regular_solver(num_instances)
end = time.time()
print(f"Regular Solver Time: {end - start:.2f} seconds")

# Measure time for parallel_solver
start = time.time()
parallel_results = parallel_solver(num_instances)
end = time.time()
print(f"Parallel Solver Time: {end - start:.2f} seconds")

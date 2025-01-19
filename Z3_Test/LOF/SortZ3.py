from z3 import *

# Define Z3 reals
A = [Real(f'A_{i}') for i in range(4)]

# Variables to represent the sorted array
sorted_A = [Real(f'sorted_A_{i}') for i in range(4)]

# Create a solver instance
s = Solver()

# Add constraints to ensure sorted_A is a permutation of A
s.add(Or(sorted_A[0] == A[0], sorted_A[0] == A[1], sorted_A[0] == A[2], sorted_A[0] == A[3]))
s.add(Or(sorted_A[1] == A[0], sorted_A[1] == A[1], sorted_A[1] == A[2], sorted_A[1] == A[3]))
s.add(Or(sorted_A[2] == A[0], sorted_A[2] == A[1], sorted_A[2] == A[2], sorted_A[2] == A[3]))
s.add(Or(sorted_A[3] == A[0], sorted_A[3] == A[1], sorted_A[3] == A[2], sorted_A[3] == A[3]))

# Add constraints to ensure the sorted array is in increasing order
s.add(sorted_A[0] < sorted_A[1])
s.add(sorted_A[1] < sorted_A[2])
s.add(sorted_A[2] < sorted_A[3])

# Check satisfiability
if s.check() == sat:
    model = s.model()
    values = [model[A[i]] for i in range(4)]
    print(f"Sorted values: {values}")
    sorted_values = [model[sorted_A[i]] for i in range(4)]
    print(f"Sorted values: {sorted_values}")
else:
    print("No solution found")

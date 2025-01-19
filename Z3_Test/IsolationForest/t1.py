# import z3
# import math

# # Precompute the real-valued exponentiation outside of Z3
# def real_pow(base, exponent):
#     return base ** exponent

# # Testing the logic with Z3
# depth = z3.Real('depth')
# denom = z3.Real('denom')
# solver = z3.Solver()

# # Example: Set up test conditions for depth and denom
# solver.add(depth == 3)
# solver.add(denom == 1)

# # Manually compute the power (0.5)^(depth / denom)
# # In this case, we know depth / denom = 3 / 2 = 1.5
# computed_value = real_pow(0.5, depth / denom)  # This computes 0.5^1.5, should be around 0.35355

# # Create a Z3 variable for anomaly score and add the constraint
# anomaly_score = z3.Real('anomaly_score')
# solver.add(anomaly_score == computed_value)

# # Check and display results
# if solver.check() == z3.sat:
#     model = solver.model()
#     print(f"Anomaly Score: {model[anomaly_score].as_decimal(5)}")
# else:
#     print("No solution found.")


import math

def c(n):
    if n <= 1:
        return 0
    harmonic_number = math.log(n - 1) + 0.5772156649  # Approximation of H(n-1)
    return 2 * harmonic_number - (2 * (n - 1) / n)

# Example usage:
n_values = [1, 2, 3, 4, 4]
# n_values = [0.031, 0.093, 0.156, 0.218, 0.281]
C = c(5)
print(C)
for i in range(5):
    print(2**(-n_values[i]/C))

print()

def custom_pow(base, exponent, precision=30):
    result = 1
    term = 1
    delta = base - 1
    for i in range(1, precision):
        term = term * (exponent / i)
        
        result = result + term * delta ** i

        print(term *delta ** i, term, result)
    return result

custom_pow(2, -2)


import math

def taylor_pow(a, b, a0, b0):
    # Calculate the original value at the point (a0, b0)
    f_a0_b0 = a0 ** b0
    
    # Calculate the partial derivatives
    df_da = b0 * (a0 ** (b0 - 1))
    df_db = f_a0_b0 * math.log(a0)
    
    # Taylor series approximation
    taylor_approx = f_a0_b0 + df_da * (a - a0) + df_db * (b - b0)
    
    return taylor_approx

# Example usage:
a = 2
b = -2
a0 = 2
b0 = -2

result = taylor_pow(a, b, a0, b0)
print(f"Taylor approximation of {a}^{b} around ({a0}, {b0}) is: {result}")


import z3

# Create the solver
solver = z3.Solver()

# Define the anomaly_r1[2] expression (symbolically)
a = z3.RealVal(1/2)
exp = ((a**(4/z3.RealVal(775673350679927)))**1000000000000000)

# Define the condition (Not((1/2)^((1/775673350679927))^1000000000000000 <= 1/2))
condition = z3.Not(exp <= a)

# Add the condition to the solver
solver.add(condition)

# Check if the condition is satisfiable
if solver.check() == z3.sat:
    print("The condition is satisfiable and evaluates to True.")
else:
    print("The condition is unsatisfiable and evaluates to False.")

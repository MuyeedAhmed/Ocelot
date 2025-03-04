from z3 import *

# Declare integer variables
a = 9
b = Int('b')

# Create an optimizer instance
opt = Optimize()

# Add the constraint: a > b
opt.add(a > b)

# Minimize b (find the smallest possible b that satisfies the constraint)
h = opt.maximize(b)

# Check for a solution
if opt.check() == sat:
    model = opt.model()
    # print(f"a = {model[a]}")
    print(f"b = {model[b]}")
else:
    print("No solution found")

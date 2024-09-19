from z3 import *

solver = Solver()

A = Int('A')

def GetB(A, B, C):
    solver.add(B == C * 2 + A)
    return B
C = Int('C')
solver.add(Or(C == -6, C == 6))

B = Int('B')
B = GetB(A, B, C)

solver.add(B == 12)

if solver.check() == sat:
    model = solver.model()
    C_value = model[C]
    C_value_result = C_value.as_long()
    print(f"True step 1")
    
    solver.push()
    C2 = Int('C2')
    solver.add(Or(C2 == -6, C2 == 6))

    
    B2 = Int('B2')
    B2 = GetB(A, B2, C2)
    solver.add(B2 == -12)
    
    if solver.check() == sat:
        model = solver.model()
        A_value = model[A]
        print(A_value)
        print(f"True step 2.")
    else:
        print("False step 2.")
    solver.pop()
else:
    print("False step 1.")

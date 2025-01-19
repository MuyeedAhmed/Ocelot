from z3 import *
import time

start_time = time.time()

a = Real('a')
b = Real('b')
e = Real('e')

solver = Solver()

solver.add(a == 0)
solver.add(Or(e == -10, e == 10))
steps = 3

for i in range(steps):
    a_next = Real(f'a_next_{i}')
    b_next = Real(f'b_next_{i}')
    solver.add(a_next == a + e)
    solver.add(b_next == (a_next + e) * 2)
    a = a_next
    b = b_next

solver.add(b > 50)

if solver.check() == sat:
    print("Sat", solver.model())
else:
    print("Unsat")

end_time = time.time()
print("Ad-hoc:", end_time - start_time)

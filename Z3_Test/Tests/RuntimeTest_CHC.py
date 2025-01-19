from z3 import *
import time

start_time = time.time()

State = Function('State', RealSort(), RealSort(), IntSort(), BoolSort())

a = Real('a')
b = Real('b')
e = Real('e')
step = Int('step') 

fp = Fixedpoint()
fp.declare_var(a, b, e, step)
fp.register_relation(State)

fp.add_rule(State(0, 0, 0))


fp.add_rule(Implies(
    And(State(a, b, step), step < 3, e >= -10, e <= 10),
    State(a + e, (a + e) * 2, step + 1)
))

query = And(State(a, b, step), b > 50)

if fp.query(query) == sat:
    print("Sat", fp.get_answer())
else:
    print("Unsat")

end_time = time.time()
print("CHC Runtime:", end_time - start_time)

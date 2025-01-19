from z3 import *

# data = [[Int(f'data_{i}_{it}') for it in range(2)] for i in range(4)]

# leaf_values = Concat(Unit(ToReal(data[0][0])), Unit(RealVal(2.2)))


Tree = Datatype('Tree')
Tree.declare('empty')
Tree.declare('node', 
             ('values', SeqSort(RealSort())),
             ('size', IntSort()),
             ('splitVal', RealSort()),
             ('left', Tree),
             ('right', Tree))
Tree = Tree.create()

t1 = Const('t1', Tree)
t2 = Const('t2', Tree)

leaf_values = Concat(Unit(RealVal(1.1)), Unit(RealVal(2.2)))
leaf = Tree.node(leaf_values, IntVal(2), RealVal(1.5), Tree.empty, Tree.empty)

tree_values = Concat(Unit(RealVal(3.3)), Unit(RealVal(4.4)))
tree = Tree.node(tree_values, IntVal(4), RealVal(2.5), leaf, Tree.empty)

solver = Solver()
solver.add(t1 == tree)
solver.add(t2 == Tree.node(Concat(Unit(RealVal(5.5)), Unit(RealVal(6.6))), IntVal(2), RealVal(1.8), Tree.empty, Tree.empty))

solver.push()
solver.add(t1 == t2)

print("Is t1 equal to t2?")
if solver.check() == sat:
    print("Yes")
else:
    print("No")

solver.pop()

solver.push()
solver.add(Contains(Tree.values(t1), Unit(RealVal(3.3))))

print("Does the root value of t1 contain 3.3?")
if solver.check() == sat:
    print("Yes")
else:
    print("No")

solver.pop()

solver.push()
solver.add(Tree.size(t1) == 4)

print("Is the size of the root of t1 equal to 4?")
if solver.check() == sat:
    print("Yes")
else:
    print("No")

solver.pop()

solver.push()
solver.add(Tree.splitVal(t1) == 2.5)

print("Is the split value of the root of t1 equal to 2.5?")
if solver.check() == sat:
    print("Yes")
else:
    print("No")

solver.pop()

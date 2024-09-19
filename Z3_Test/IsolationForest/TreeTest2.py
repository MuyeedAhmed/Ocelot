from z3 import *

splitValue = Real('split')
data = [[Real(f'data_{i}_{it}') for it in range(2)] for i in range(4)]

Tree = Datatype('Tree')
Tree.declare('empty')
Tree.declare('node', 
             ('values', SeqSort(RealSort())), 
             ('size', IntSort()), 
             ('splitVal', RealSort()), 
             ('left', Tree), 
             ('right', Tree))
Tree = Tree.create()

solver = Solver()

smaller_values = []
larger_values = []

for i in range(4):
    for j in range(2):
        smaller_values.append(If(data[i][j] < splitValue, Unit(data[i][j]), Empty(SeqSort(RealSort()))))
        larger_values.append(If(data[i][j] >= splitValue, Unit(data[i][j]), Empty(SeqSort(RealSort()))))

smaller_seq = simplify(Concat(*smaller_values))
larger_seq = simplify(Concat(*larger_values))

smaller_size = Length(smaller_seq)
larger_size = Length(larger_seq)

smaller_node = Tree.node(smaller_seq, smaller_size, splitValue, Tree.empty, Tree.empty)
larger_node = Tree.node(larger_seq, larger_size, splitValue, Tree.empty, Tree.empty)

solver.add(smaller_node != Tree.empty)
solver.add(larger_node != Tree.empty)

# Add condition that the lengths of both trees are the same
solver.add(smaller_size == larger_size)

print("Solver check result:")
if solver.check() == sat:
    print("SAT")
    model = solver.model()

    print("\nSmaller Node Values:")
    print(model.eval(smaller_seq))

    print("\nLarger Node Values:")
    print(model.eval(larger_seq))
else:
    print("UNSAT")

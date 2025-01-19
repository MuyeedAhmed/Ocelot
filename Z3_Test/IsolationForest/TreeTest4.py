from z3 import *

splitValue = Real('split')
data = [[Real(f'data_{i}_{it}') for it in range(2)] for i in range(3)]

Tree = Datatype('Tree')
Tree.declare('empty')
Tree.declare('node', 
             ('values', SeqSort(RealSort())), 
             ('depth', IntSort()),
             ('splitVal', RealSort()), 
             ('left', Tree), 
             ('right', Tree))
Tree = Tree.create()

solver = Solver()

def split_node(values, split_value):
    smaller_values = []
    larger_values = []

    for val in values:
        smaller_values.append(If(val < split_value, Unit(val), Empty(SeqSort(RealSort()))))
        larger_values.append(If(val >= split_value, Unit(val), Empty(SeqSort(RealSort()))))

    smaller_seq = simplify(Concat(*smaller_values))
    larger_seq = simplify(Concat(*larger_values))

    return smaller_seq, larger_seq, Length(smaller_seq), Length(larger_seq)

def build_tree(values, depth=0):
    if len(values) == 0:
        return Tree.empty

    if len(values) == 1:
        return Tree.node(Unit(values[0]), IntVal(depth), splitValue, Tree.empty, Tree.empty)

    split_value = Real(f'split_{depth}')

    smaller_seq, larger_seq, smaller_size, larger_size = split_node(values, split_value)

    left_values = [values[i] for i in range(len(values)) if i < len(values) // 2]
    right_values = [values[i] for i in range(len(values)) if i >= len(values) // 2]


    left_child = build_tree(left_values, depth + 1)
    right_child = build_tree(right_values, depth + 1)

    return Tree.node(Concat(smaller_seq, larger_seq), IntVal(depth), split_value, left_child, right_child)

all_values = [data[i][j] for i in range(3) for j in range(2)]

root_node = build_tree(all_values)

solver.add(root_node != Tree.empty)

def add_depth_three_constraint(node):
    nodes_to_explore = [node]
    constraints = []

    while nodes_to_explore:
        current_node = nodes_to_explore.pop()

        constraints.append(If(current_node != Tree.empty, Tree.depth(current_node) == 2, False))

        nodes_to_explore.append(Tree.left(current_node))
        nodes_to_explore.append(Tree.right(current_node))
    
    solver.add(Or(constraints))

add_depth_three_constraint(root_node)

print("Solver:")
if solver.check() == sat:
    print("SAT")
    model = solver.model()

    def print_tree(node, indent=0):
        if model.eval(node == Tree.empty):
            print(" " * indent + "Empty")
            return
        values = model.eval(Tree.values(node))
        depth = model.eval(Tree.depth(node))
        split_val = model.eval(Tree.splitVal(node))
        print(" " * indent + f"Node(Depth={depth}, SplitVal={split_val}, Values={values})")
        left = Tree.left(node)
       

import ast
import networkx as nx
import matplotlib.pyplot as plt

def build_cfg(node, graph, parent_node=None):
    if node is None:
        return

    current_node = parent_node

    if isinstance(node, ast.FunctionDef):
        current_node = node.name
        graph.add_node(current_node)
        if parent_node:
            graph.add_edge(parent_node, current_node)
    elif isinstance(node, ast.For):
        current_node = "For"
        graph.add_node(current_node)
        if parent_node:
            graph.add_edge(parent_node, current_node)
    elif isinstance(node, ast.If):
        current_node = "If"
        graph.add_node(current_node)
        if parent_node:
            graph.add_edge(parent_node, current_node)

    for stmt in ast.iter_child_nodes(node):
        if isinstance(stmt, ast.FunctionDef) or isinstance(stmt, ast.For) or isinstance(stmt, ast.If):
            build_cfg(stmt, graph, current_node)
        elif isinstance(stmt, ast.Assign):
            assign_node = f"Assign {ast.dump(stmt)}"
            graph.add_node(assign_node)
            graph.add_edge(current_node, assign_node)
        else:
            build_cfg(stmt, graph, current_node)

# Example usage
filename = 'test_ast_cfg.py' 
with open(filename, 'r') as file:
    source_code = file.read()

tree = ast.parse(source_code)

cfg_graph = nx.DiGraph()
build_cfg(tree, cfg_graph)

# Visualize the CFG
pos = nx.spring_layout(cfg_graph)
nx.draw(cfg_graph, pos, with_labels=True, font_weight='bold', node_size=2000, node_color="skyblue")
plt.show()

# print("Nodes:", cfg_graph.nodes())
for n in cfg_graph.nodes():
    print(n)
# print("Edges:", cfg_graph.edges())
for e in cfg_graph.edges():
    print(e)
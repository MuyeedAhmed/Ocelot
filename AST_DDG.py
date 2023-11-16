import ast
import networkx as nx
import matplotlib.pyplot as plt

def find_variable_dependencies(node, dependencies):
    if isinstance(node, ast.Assign):
        for target in node.targets:
            if isinstance(target, ast.Name):
                variable_name = target.id
                find(variable_name, node, dependencies)
            elif isinstance(target, ast.Attribute) and isinstance(target.value, ast.Name):
                if target.value.id == 'self':
                    s = f'self.{target.attr}'
                else:
                    s = f'{target.value.id}.{target.attr}'
                variable_name = s
                find(variable_name, node, dependencies)
            elif isinstance(target, ast.Subscript):
                # e[:, it % convergence_iter] = E
                if isinstance(target.value, ast.Name):
                    variable_name = target.value.id
                    find(variable_name, node, dependencies)
                # S.flat[:: (n_samples + 1)] = preference
                elif isinstance(target.value.value, ast.Name):
                    variable_name = target.value.value.id
                    find(variable_name, node, dependencies)
            # a, b = 5, 7
            else:
                try:
                    variable_names = [target.id for target in node.targets[0].elts if isinstance(target, ast.Name)]
                    for v in variable_names:
                        var_dict['LineNumber'].append(node.end_lineno)
                        variable_name = v
                        find(variable_name, node, dependencies)
                except:
                    print("Error in ", node.lineno, self.FilePath)
                    pass
    elif isinstance(node, ast.AugAssign):
        if isinstance(node.target, ast.Name):
            variable_name = node.target.id
            find(variable_name, node, dependencies)
            
    # if isinstance(node, ast.Assign):
    #     for target in node.targets:
    #         if isinstance(target, ast.Name):
    #             variable_name = target.id
    #             find(variable_name, node, dependencies)

    for child_node in ast.iter_child_nodes(node):
        find_variable_dependencies(child_node, dependencies)

def find(variable_name, node, dependencies):
    if variable_name not in dependencies:
        dependencies[variable_name] = set()

    for child_node in ast.walk(node.value):
        if isinstance(child_node, ast.Name):
            dependency_name = child_node.id
            dependencies[variable_name].add(dependency_name)

def analyze_dependencies(script):
    with open(script, 'r') as file:
        content = file.read()

    tree = ast.parse(content)
    dependencies = {}

    find_variable_dependencies(tree, dependencies)

    return dependencies

def visualize_dependency_graph(dependencies):
    G = nx.DiGraph()

    for variable, dependencies_set in dependencies.items():
        for dependency in dependencies_set:
            G.add_edge(dependency, variable)

    pos = nx.spring_layout(G)
    nx.draw(G, pos, with_labels=True, node_size=700, node_color="skyblue", font_size=10, font_color="black", font_weight="bold", arrowsize=20)
    plt.show()

# Example usage
script_path = '/Users/muyeedahmed/Desktop/Gitcode/ForkedLibrary/scikit-learn/sklearn/cluster/_affinity_propagation.py'
all_variable_dependencies = analyze_dependencies(script_path)

# Print dependencies for each variable
for variable, dependencies_set in all_variable_dependencies.items():
    print(f"Variable '{variable}' depends on: {dependencies_set}")

# Visualize the dependency graph
visualize_dependency_graph(all_variable_dependencies)



import ast
import networkx as nx
import matplotlib.pyplot as plt

def find_variable_dependencies(node, dependencies):
    
    
    if isinstance(node, ast.Assign):
        
        # print(node.lineno, end=': ')
        for target in node.targets:
            if isinstance(target, ast.Name):
                variable_name = target.id
                find(variable_name, node, dependencies)
            elif isinstance(target, ast.Attribute) and isinstance(target.value, ast.Name):
                if target.value.id == 'self':
                    s = f'self.{target.attr}'
                    # find(target.attr, node, dependencies)
                else:
                    s = f'{target.value.id}.{target.attr}'
                    # find(target.value.id, node, dependencies)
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
                        # var_dict['LineNumber'].append(node.end_lineno)
                        variable_name = v
                        find(variable_name, node, dependencies)
                except:
                    print("Error in ", node.lineno)
                    pass
    elif isinstance(node, ast.AugAssign):
        if isinstance(node.target, ast.Name):
            variable_name = node.target.id
            find(variable_name, node, dependencies)
    # else:
    #     print(node.lineno)
    # if isinstance(node, ast.Assign):
    #     for target in node.targets:
    #         if isinstance(target, ast.Name):
    #             variable_name = target.id
    #             find(variable_name, node, dependencies)

    for child_node in ast.iter_child_nodes(node):
        # print("__", end='')
        find_variable_dependencies(child_node, dependencies)

    # for child_ in ast.iter_child_nodes(node):

    #     if isinstance(node, ast.Assign):
    #         print("Ture")
    #         for child_node in ast.walk(child_.value):
    #             if isinstance(child_node, ast.Name):
    #                 dependency_name = child_node.id
    #                 print(dependency_name)
    #     find_variable_dependencies(child_, dependencies)
                    
def find(variable_name, node, dependencies):
    # print(variable_name)
    if variable_name not in dependencies:
        dependencies[variable_name] = set()
    for child_node in ast.walk(node.value):
        if isinstance(child_node, ast.Name):
            dependency_name = child_node.id
            # print(dependency_name)
            dependencies[variable_name].add(dependency_name)
        elif isinstance(child_node, ast.Attribute) and isinstance(child_node.value, ast.Name):
            if child_node.value.id == 'self':
                s = f'self.{child_node.attr}'
                dependencies[variable_name].add(f'self.{child_node.attr}')
                dependencies[variable_name].add('self')
            elif child_node.value.id not in ['numpy', 'np', 'pandas', 'pd']:
                s = f'{child_node.value.id}.{child_node.attr}'
                dependencies[variable_name].add(f'{child_node.value.id}.{child_node.attr}')
                dependencies[variable_name].add(child_node.value.id)
                # print(s)

def find_function_declaration(source_code, function_name):
    tree = ast.parse(source_code)

    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == function_name:
            # start_line, start_col = node.lineno, node.col_offset
            # end_line, end_col = node.end_lineno, node.end_col_offset
            args = [arg.arg for arg in node.args.args]
            return args
    return None            

def get_returned_variable_names(script, function_name):
    tree = ast.parse(script)

    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == function_name:
            for inner_node in ast.walk(node):
                if isinstance(inner_node, ast.Return):
                    if isinstance(inner_node.value, ast.Tuple):
                        return [element.id for element in inner_node.value.elts if isinstance(element, ast.Name)]
                    elif isinstance(inner_node.value, ast.Name):
                        return [inner_node.value.id]
                    else:
                        return None                    
    return None

def analyze_dependencies(script):
    # with open(script, 'r') as file:
    #     content = file.read()
    # tree = ast.parse(content)
    tree = ast.parse(script)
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
    return G


'''
Test Content
'''
script_path = """
a, b, c = foo(x, y, z)

def foo(q, r, s):
    l = q * r
    m = r + 9
    n = s * s
    return l, m, n
"""

# script_path = '/Users/muyeedahmed/Desktop/Gitcode/ForkedLibrary/scikit-learn/sklearn/cluster/_affinity_propagation.py'
all_variable_dependencies = analyze_dependencies(script_path)

for variable, dependencies_set in all_variable_dependencies.items():
    print(f"Variable '{variable}' depends on: {dependencies_set}")

G = visualize_dependency_graph(all_variable_dependencies)
terminal_nodes = [node for node, out_degree in G.out_degree() if out_degree == 0]
print("Nodes with no outgoing edges:", terminal_nodes)

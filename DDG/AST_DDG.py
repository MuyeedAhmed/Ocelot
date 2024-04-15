import ast
import astor
import networkx as nx
import matplotlib.pyplot as plt
import pandas as pd

def find_variable_dependencies(script):
    tree = ast.parse(script)
    var_dict = {'LineNumber': [], 'VariableName': []}
    dependencies = {}
    variable_names = None
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    variable_name = target.id
                    var_dict['LineNumber'].append(node.end_lineno)
                    var_dict['VariableName'].append(variable_name)
                    find(variable_name, node, dependencies)
                    variable_names = variable_name
                elif isinstance(target, ast.Attribute) and isinstance(target.value, ast.Name):
                    if target.value.id == 'self':
                        s = f'self.{target.attr}'
                    else:
                        s = f'{target.value.id}.{target.attr}'
                    variable_name = s
                    var_dict['LineNumber'].append(node.end_lineno)
                    var_dict['VariableName'].append(variable_name)
                    find(variable_name, node, dependencies)
                    variable_names = variable_name
                elif isinstance(target, ast.Subscript):
                    # e[:, it % convergence_iter] = E
                    if isinstance(target.value, ast.Name):
                        variable_name = target.value.id
                        var_dict['LineNumber'].append(node.end_lineno)
                        var_dict['VariableName'].append(variable_name)
                        find(variable_name, node, dependencies)
                        variable_names = variable_name
                    # S.flat[:: (n_samples + 1)] = preference
                    elif isinstance(target.value.value, ast.Name):
                        variable_name = target.value.value.id
                        var_dict['LineNumber'].append(node.end_lineno)
                        var_dict['VariableName'].append(variable_name)
                        find(variable_name, node, dependencies)
                        variable_names = variable_name
                # a, b = 5, 7
                else:
                    try:
                        variable_names = [target.id for target in node.targets[0].elts if isinstance(target, ast.Name)]
                        for variable_name in variable_names:
                            var_dict['LineNumber'].append(node.end_lineno)
                            var_dict['VariableName'].append(variable_name)
                            find(variable_name, node, dependencies)
                    except:
                        pass
        elif isinstance(node, ast.AugAssign):
            if isinstance(node.target, ast.Name):
                variable_name = node.target.id
                var_dict['LineNumber'].append(node.end_lineno)
                var_dict['VariableName'].append(variable_name)
                find(variable_name, node, dependencies)
                variable_names
                
        ''' Handling Funtions '''
        if isinstance(node, ast.Call):
            func_name = None
            args = []

            if isinstance(node.func, ast.Name):
                func_name = node.func.id
            elif isinstance(node.func, ast.Attribute) and isinstance(node.func.value, ast.Name):
                func_name = f"{node.func.value.id}.{node.func.attr}"
            args = ["m"]
            # args = [astor.to_source(arg).strip() for arg in node.args]
            func_args = find_function_declaration(tree, func_name)
            func_return = get_returned_variable_names(tree, func_name)
            
            ''' Handling function arguments'''
            if func_args is None:
                pass
            elif len(args) > 1:
                for l in range(len(args)):
                    variable_name = func_args[l]
                    assignment_name = args[l]
                    if variable_name not in dependencies:
                        dependencies[variable_name] = set()
                    dependencies[variable_name].add(assignment_name)
            elif len(args) == 1 and len(func_args) == 1:
                variable_name = func_args[0]
                assignment_name = args[0]
                print(variable_name)

                if variable_name not in dependencies:
                    dependencies[variable_name] = set()
                dependencies[variable_name].add(assignment_name)
            
            ''' Handling Return'''
            if func_return is not None:
                if len(func_return) > 1:
                    for l in range(len(func_return)):
                        variable_name = variable_names[l]
                        assignment_name = func_return[l]
                        if variable_name not in dependencies:
                            dependencies[variable_name] = set()
                        dependencies[variable_name].add(assignment_name)
                else:
                    variable_name = variable_names
                    assignment_name = func_return
                    if variable_name not in dependencies:
                        dependencies[variable_name] = set()
                    dependencies[variable_name].add(assignment_name)
    VariableDF = pd.DataFrame(var_dict)
    return dependencies

# def find_variable_dependencies(node, dependencies):
#     if isinstance(node, ast.Assign):
        
#         # print(node.lineno, end=': ')
#         for target in node.targets:
#             if isinstance(target, ast.Name):
#                 variable_name = target.id
#                 find(variable_name, node, dependencies)
#             elif isinstance(target, ast.Attribute) and isinstance(target.value, ast.Name):
#                 if target.value.id == 'self':
#                     s = f'self.{target.attr}'
#                     # find(target.attr, node, dependencies)
#                 else:
#                     s = f'{target.value.id}.{target.attr}'
#                     # find(target.value.id, node, dependencies)
#                 variable_name = s
#                 find(variable_name, node, dependencies)
#             elif isinstance(target, ast.Subscript):
#                 # e[:, it % convergence_iter] = E
#                 if isinstance(target.value, ast.Name):
#                     variable_name = target.value.id
#                     find(variable_name, node, dependencies)
#                 # S.flat[:: (n_samples + 1)] = preference
#                 elif isinstance(target.value.value, ast.Name):
#                     variable_name = target.value.value.id
#                     find(variable_name, node, dependencies)
#             # a, b = 5, 7
#             else:
#                 try:
#                     variable_names = [target.id for target in node.targets[0].elts if isinstance(target, ast.Name)]
#                     for v in variable_names:
#                         # var_dict['LineNumber'].append(node.end_lineno)
#                         variable_name = v
#                         find(variable_name, node, dependencies)
#                 except:
#                     print("Error in ", node.lineno)
#                     pass
#     elif isinstance(node, ast.AugAssign):
#         if isinstance(node.target, ast.Name):
#             variable_name = node.target.id
#             find(variable_name, node, dependencies)
#     # else:
#     #     print(node.lineno)
#     # if isinstance(node, ast.Assign):
#     #     for target in node.targets:
#     #         if isinstance(target, ast.Name):
#     #             variable_name = target.id
#     #             find(variable_name, node, dependencies)

#     for child_node in ast.iter_child_nodes(node):
#         # print("__", end='')
#         find_variable_dependencies(child_node, dependencies)

#     # for child_ in ast.iter_child_nodes(node):

#     #     if isinstance(node, ast.Assign):
#     #         print("Ture")
#     #         for child_node in ast.walk(child_.value):
#     #             if isinstance(child_node, ast.Name):
#     #                 dependency_name = child_node.id
#     #                 print(dependency_name)
#     #     find_variable_dependencies(child_, dependencies)
                    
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

def find_function_declaration(tree, function_name):
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == function_name:
            # start_line, start_col = node.lineno, node.col_offset
            # end_line, end_col = node.end_lineno, node.end_col_offset
            args = [arg.arg for arg in node.args.args]
            return args
    return None            

def get_returned_variable_names(tree, function_name):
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

# def analyze_dependencies(script):
#     # with open(script, 'r') as file:
#     #     content = file.read()
#     # tree = ast.parse(content)
#     tree = ast.parse(script)
#     dependencies = {}
#     find_variable_dependencies(tree, dependencies)
    
#     return dependencies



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
# all_variable_dependencies = find_variable_dependencies(script_path)


script_path = '/Users/muyeedahmed/Desktop/Gitcode/ForkedLibrary/scikit-learn/sklearn/cluster/_affinity_propagation.py'
# all_variable_dependencies = analyze_dependencies(script_path)
with open(script_path, 'r') as file:
    script = file.read()
all_variable_dependencies = find_variable_dependencies(script)

for variable, dependencies_set in all_variable_dependencies.items():
    print(f"Variable '{variable}' depends on: {dependencies_set}")

G = visualize_dependency_graph(all_variable_dependencies)
terminal_nodes = [node for node, out_degree in G.out_degree() if out_degree == 0]
print("Nodes with no outgoing edges:", terminal_nodes)

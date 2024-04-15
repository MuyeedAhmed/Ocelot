import ast
import astor

def analyze_dependencies(source_code):
    tree = ast.parse(source_code)
    dependencies = {}

    for node in ast.walk(tree):
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    
                    variable_name = target.id
                    print(variable_name)
                    value = node.value
                    if variable_name not in dependencies:
                        dependencies[variable_name] = []
                    dependencies[variable_name].append(value)
                else:
                    try:
                        variable_names = [target.id for target in node.targets[0].elts if isinstance(target, ast.Name)]
                        for variable_name in variable_names:
                            value = node.value
                            if variable_name not in dependencies:
                                dependencies[variable_name] = []
                            dependencies[variable_name].append(value)
                    except:
                        # print("Error in ", node.lineno)
                        pass
        if isinstance(node, ast.Call):
            func_name = None
            args = []

            if isinstance(node.func, ast.Name):
                func_name = node.func.id
            elif isinstance(node.func, ast.Attribute) and isinstance(node.func.value, ast.Name):
                func_name = f"{node.func.value.id}.{node.func.attr}"

            args = [astor.to_source(arg).strip() for arg in node.args]
            print(func_name, args)
            f_a = find_function_declaration(source_code, func_name)
            print(f_a)
            f_return = get_returned_variable_names(source_code, func_name)
            print(f_return)
    return dependencies

def find_function_declaration(source_code, function_name):
    tree = ast.parse(source_code)

    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == function_name:
            start_line, start_col = node.lineno, node.col_offset
            end_line, end_col = node.end_lineno, node.end_col_offset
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


def build_dependency_graph(dependencies):
    graph = {}

    for variable, deps in dependencies.items():
        graph[variable] = set()
        for dep in deps:
            if isinstance(dep, ast.Call):
                for arg in dep.args + dep.keywords:
                    if isinstance(arg, ast.Name):
                        graph[variable].add(arg.id)

    return graph

def get_variable_dependencies(graph, variable, visited=None):
    if visited is None:
        visited = set()

    dependencies = set()

    if variable not in visited:
        visited.add(variable)
        for dep in graph.get(variable, []):
            dependencies.add(dep)
            dependencies.update(get_variable_dependencies(graph, dep, visited))

    return dependencies

# Provided source code
complete_source_code = """
a, b, c = foo(x, y, z)

def foo(q, r, s):
    l = q * r
    m = r + 9
    n = s * s
    return l, m, n
"""

# Analyze dependencies in the provided code snippet
dependencies = analyze_dependencies(complete_source_code)
print(dependencies)
# Build a dependency graph
dependency_graph = build_dependency_graph(dependencies)

# Print the identified dependencies
for variable, deps in dependency_graph.items():
    variable_dependencies = get_variable_dependencies(dependency_graph, variable)
    dependencies_str = f"{variable} depends on {', '.join(variable_dependencies)}"
    print(dependencies_str)

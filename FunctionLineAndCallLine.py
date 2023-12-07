import ast
import astor

def find_function_declaration(source_code, function_name):
    tree = ast.parse(source_code)

    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == function_name:
            start_line, start_col = node.lineno, node.col_offset
            end_line, end_col = node.end_lineno, node.end_col_offset
            args = [arg.arg for arg in node.args.args]

            return f"{function_name} declared at line {start_line}, col {start_col} to line {end_line}, col {end_col} with arguments: {', '.join(args)}"

    return f"{function_name} not found in the provided source code"

# Provided source code
complete_source_code = """
a, b, c = foo(x, y, z)

def foo(q, r, s):
    l = q * r
    m = r + 9
    n = s * s
    return l, m, n
"""

# Find the declaration of the "foo" function and its arguments
function_info = find_function_declaration(complete_source_code, "foo")

# Print the result
print(function_info)



def find_function_call(line):
    tree = ast.parse(line)

    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            func_name = None
            args = []

            if isinstance(node.func, ast.Name):
                func_name = node.func.id
            elif isinstance(node.func, ast.Attribute) and isinstance(node.func.value, ast.Name):
                func_name = f"{node.func.value.id}.{node.func.attr}"

            args = [astor.to_source(arg).strip() for arg in node.args]

            return func_name, args

    return None, None

# Line of code
line_of_code = "a, b, c = foo(x, y, z)"

# Find function call information
function_name, function_args = find_function_call(line_of_code)

# Print the result
if function_name is not None:
    print(f"The line calls the function '{function_name}' with arguments: {', '.join(function_args)}")
else:
    print("No function call found in the line.")

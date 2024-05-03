import ast

code = """
def _affinity_propagation(
    S,
    *,
    preference,
    convergence_iter,
    max_iter,
    damping,
    verbose,
    return_n_iter,
    random_state,
):
    pass

def some_function():
    (
        self.cluster_centers_indices_,
        self.labels_,
        self.n_iter_,
    ) = _affinity_propagation(
        self.affinity_matrix_,
        max_iter=self.max_iter,
        convergence_iter=self.convergence_iter,
        preference=self.preference,
        damping=self.damping,
        verbose=self.verbose,
        return_n_iter=True,
        random_state=self.random_state,
    )
"""

# Parse the code into an AST
tree = ast.parse(code)

# Function to find a function call and map arguments
def find_argument_mapping(tree):
    function_defs = {}
    
    # Collect all function definitions and their arguments
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            params = {}
            for arg in node.args.args:
                params[arg.arg] = None  # Positional arguments
            for arg in node.args.kwonlyargs:
                params[arg.arg] = None  # Keyword-only arguments
            function_defs[node.name] = params
    
    # Now, find all calls and map them
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Tuple):  # Unpacking assignment
                    call_node = node.value
                    if isinstance(call_node, ast.Call) and isinstance(call_node.func, ast.Name):
                        function_name = call_node.func.id
                        if function_name in function_defs:
                            params = function_defs[function_name]
                            print(f"Call to {function_name} maps:")
                            if len(target.elts) == len(params):
                                for elt, param in zip(target.elts, params):
                                    if isinstance(elt, ast.Attribute):
                                        attr_name = '.'.join([elt.value.id, elt.attr]) if isinstance(elt.value, ast.Name) else ast.dump(elt.value)
                                        print(f"  {attr_name} -> {param}")
                                    else:
                                        print(f"  {ast.dump(elt)} -> {param}")
                            for kw in call_node.keywords:
                                kw_value = (kw.value.attr if isinstance(kw.value, ast.Attribute) else kw.value.id) if hasattr(kw.value, 'id') else ast.dump(kw.value)
                                print(f"  {kw_value} -> {kw.arg}")

find_argument_mapping(tree)

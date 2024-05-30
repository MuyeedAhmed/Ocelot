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

tree = ast.parse(code)

def find_argument_mapping(tree):
    function_defs = {}
    
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            params = [arg.arg for arg in node.args.args]
            params += [arg.arg for arg in node.args.kwonlyargs]
            function_defs[node.name] = params
    
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Tuple):
                    call_node = node.value
                    if isinstance(call_node, ast.Call) and isinstance(call_node.func, ast.Name):
                        function_name = call_node.func.id
                        if function_name in function_defs:
                            params = function_defs[function_name]
                            print(f"Call to {function_name} maps:")
                            
                            for i, arg in enumerate(call_node.args):
                                if i < len(params):
                                    param_name = params[i]
                                    arg_value = ast.dump(arg) if not isinstance(arg, ast.Attribute) else '.'.join([arg.value.id, arg.attr])
                                    print(f"  {arg_value} -> {param_name}")
                                    
                            for kw in call_node.keywords:
                                kw_value = (kw.value.attr if isinstance(kw.value, ast.Attribute) else kw.value.id) if hasattr(kw.value, 'id') else ast.dump(kw.value)
                                print(f"  {kw_value} -> {kw.arg}")

find_argument_mapping(tree)

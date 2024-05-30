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

parsed_code = ast.parse(code)

def check_line_in_function_call(line_number, tree):
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            start_line = getattr(node, 'lineno', None)
            end_line = getattr(node, 'end_lineno', None)
            if start_line and end_line and start_line <= line_number <= end_line:
                func_name = getattr(node.func, 'id', None) if isinstance(node.func, ast.Name) else None
                func_line = getattr(node.func, 'lineno', None)
                return True, func_name, func_line
    return False, None, None

line_number_to_check = 21
is_in_call = check_line_in_function_call(line_number_to_check, parsed_code)
print(is_in_call)

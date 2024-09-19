from z3 import *
import numpy as np
from sklearn.metrics.pairwise import euclidean_distances

def max_expr(expressions):
    if len(expressions) == 1:
        return expressions[0]
    else:
        return If(expressions[0] >= max_expr(expressions[1:]), expressions[0], max_expr(expressions[1:]))

def min_expr(a, b):
    return If(a <= b, a, b)

def _affinity_propagation(S, preference, convergence_iter, max_iter, damping, verbose, return_n_iter, random_state):
    n_samples = len(S)

    # Create Z3 variables
    A = [[Real(f'A_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    R = [[Real(f'R_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    tmp = [[Real(f'tmp_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    e = [[Bool(f'e_{i}_{j}') for j in range(convergence_iter)] for i in range(n_samples)]
    
    solver = Solver()
    
    # Place preference on the diagonal of S
    for i in range(n_samples):
        solver.add(S[i][i] == preference)
    
    # Remove degeneracies
    eps = np.finfo(float).eps
    tiny = np.finfo(float).tiny
    S_z3 = [[Real(f'S_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    for i in range(n_samples):
        for j in range(n_samples):
            solver.add(S_z3[i][j] == S[i][j] + eps * S[i][j] + tiny * 100 * random_state.standard_normal())
    
    ind = np.arange(n_samples)
    
    for it in range(max_iter):
        # tmp = A + S; compute responsibilities
        for i in range(n_samples):
            for j in range(n_samples):
                solver.add(tmp[i][j] == A[i][j] + S_z3[i][j])
        
        I = [Int(f'I_{i}') for i in range(n_samples)]
        Y = [Real(f'Y_{i}') for i in range(n_samples)]
        Y2 = [Real(f'Y2_{i}') for i in range(n_samples)]
        
        for i in range(n_samples):
            max_val = tmp[i][0]
            I[i] = 0
            for j in range(1, n_samples):
                I[i] = If(tmp[i][j] > max_val, j, I[i])
                max_val = If(tmp[i][j] > max_val, tmp[i][j], max_val)
            Y[i] = max_val
        
        for i in range(n_samples):
            for j in range(n_samples):
                solver.add(tmp[i][j] == If(j == I[i], -1000000, tmp[i][j]))
        
        for i in range(n_samples):
            max_val = tmp[i][0]
            for j in range(1, n_samples):
                max_val = If(tmp[i][j] > max_val, tmp[i][j], max_val)
            Y2[i] = max_val
        
        # tmp = Rnew
        for i in range(n_samples):
            for j in range(n_samples):
                solver.add(tmp[i][j] == S_z3[i][j] - Y[i])
        for i in range(n_samples):
            solver.add(tmp[i][I[i]] == S_z3[i][I[i]] - Y2[i])
        
        # Damping
        for i in range(n_samples):
            for j in range(n_samples):
                solver.add(R[i][j] == damping * R[i][j] + (1 - damping) * tmp[i][j])
        
        # tmp = Rp; compute availabilities
        for i in range(n_samples):
            for j in range(n_samples):
                solver.add(tmp[i][j] == If(R[i][j] > 0, R[i][j], 0))
        
        for i in range(n_samples):
            solver.add(tmp[i][i] == R[i][i])
        
        # tmp = -Anew
        sum_tmp_cols = [Sum([tmp[i][j] for i in range(n_samples)]) for j in range(n_samples)]
        for j in range(n_samples):
            for i in range(n_samples):
                solver.add(tmp[i][j] == tmp[i][j] - sum_tmp_cols[j])
        
        dA = [tmp[i][i] for i in range(n_samples)]
        
        for i in range(n_samples):
            for j in range(n_samples):
                solver.add(tmp[i][j] == If(tmp[i][j] > 0, tmp[i][j], 0))
        
        for i in range(n_samples):
            solver.add(tmp[i][i] == dA[i])
        
        # Damping
        for i in range(n_samples):
            for j in range(n_samples):
                solver.add(A[i][j] == damping * A[i][j] - (1 - damping) * tmp[i][j])
        
        # Check for convergence
        E = [Bool(f'E_{i}') for i in range(n_samples)]
        for i in range(n_samples):
            diag_sum = A[i][i] + R[i][i]
            solver.add(E[i] == (diag_sum > 0))
        
        for i in range(n_samples):
            solver.add(e[i][it % convergence_iter] == E[i])
        
        K = Sum([If(E[i], 1, 0) for i in range(n_samples)])
        
        if it >= convergence_iter:
            se = [Sum([If(e[i][j], 1, 0) for j in range(convergence_iter)]) for i in range(n_samples)]
            unconverged_conditions = [Or(se[i] == convergence_iter, se[i] == 0) for i in range(n_samples)]
            unconverged_count = Sum([If(cond, 1, 0) for cond in unconverged_conditions])
            unconverged = unconverged_count != n_samples
            
            if solver.check() == sat:
                model = solver.model()
                unconverged_value = model.evaluate(unconverged)
                K_value = model.evaluate(K)
                if (not unconverged_value and K_value > 0) or it == max_iter - 1:
                    never_converged = False
                    break
            else:
                never_converged = True
        else:
            never_converged = True
    
    if solver.check() == sat:
        model = solver.model()
        I = [i for i in range(n_samples) if model.evaluate(E[i])]
        K = len(I)
        
        if K > 0:
            c = [Int(f'c_{i}') for i in range(n_samples)]
            for i in range(n_samples):
                max_val = S_z3[i][I[0]]
                c[i] = 0
                for j in range(1, K):
                    c[i] = If(S_z3[i][I[j]] > max_val, j, c[i])
                    max_val = If(S_z3[i][I[j]] > max_val, S_z3[i][I[j]], max_val)
            
            for k in range(K):
                ii = [i for i in range(n_samples) if model.evaluate(c[i]) == k]
                if ii:
                    j = np.argmax([model.evaluate(S_z3[ii[m]][ii[m]]).as_decimal(5) for m in range(len(ii))])
                    I[k] = ii[j]
            
            labels = [0] * n_samples
            for i in range(n_samples):
                max_val = S_z3[i][I[0]]
                labels[i] = 0
                for j in range(1, K):
                    labels[i] = If(S_z3[i][I[j]] > max_val, j, labels[i])
                    max_val = If(S_z3[i][I[j]] > max_val, S_z3[i][I[j]], max_val)
            cluster_centers_indices = np.unique([model.evaluate(labels[i]).as_long() for i in range(n_samples)])
            labels = [np.searchsorted(cluster_centers_indices, model.evaluate(labels[i]).as_long()) for i in range(n_samples)]
        else:
            labels = [-1] * n_samples
            cluster_centers_indices = []
        
        if return_n_iter:
            return labels, it
        else:
            return labels
    else:
        return [-1] * n_samples, max_iter

def check_labels_equality(S, preference, convergence_iter, max_iter, damping, verbose, return_n_iter, random_state):
    # Generate two sets of labels
    labels1 = _affinity_propagation(S, preference, convergence_iter, max_iter, damping, verbose, return_n_iter, random_state)
    labels2 = _affinity_propagation(S, preference, convergence_iter, max_iter, damping, verbose, return_n_iter, random_state)

    # Check for equality using Z3
    solver = Solver()
    labels1_expr = [Int(f'labels1_{i}') for i in range(len(labels1))]
    labels2_expr = [Int(f'labels2_{i}') for i in range(len(labels2))]

    for i in range(len(labels1)):
        solver.add(labels1_expr[i] == labels1[i])
        solver.add(labels2_expr[i] == labels2[i])

    # Add constraint to check if labels1 and labels2 are different
    labels_equal = And([labels1_expr[i] == labels2_expr[i] for i in range(len(labels1))])
    solver.add(Not(labels_equal))

    if solver.check() == sat:
        return False  # Found a case where labels1 != labels2
    else:
        return True  # labels1 and labels2 are always equal

# Example usage
dimension = 2
n_samples = 6
random_state = np.random.RandomState(42)

X = np.array([[1, 2], [1, 4], [1, 0], [10, 2], [10, 4], [10, 0]])
S = -euclidean_distances(X, squared=True)

# Convert S to Z3 compatible format
S_z3 = [[Real(f'S_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]

for i in range(n_samples):
    for j in range(n_samples):
        S_z3[i][j] = S[i][j]

are_labels_equal = check_labels_equality(S_z3, preference=np.median(S), convergence_iter=15, max_iter=200, damping=0.5, verbose=False, return_n_iter=False, random_state=random_state)

print("Labels are always equal:", are_labels_equal)

from z3 import *

def check_labels(X, k):

    n, d = X.shape
    weights = [Real(f'w_{i}') for i in range(k)]
    means = [[Real(f'm_{i}_{j}') for j in range(d)] for i in range(k)]
    covariances = [[[Real(f'cov_{i}_{j}_{l}') for l in range(d)] for j in range(d)] for i in range(k)]
    responsibilities = [[Real(f'res_{i}_{j}') for j in range(k)] for i in range(n)]
    
    weights_sum = Sum([weights[i] for i in range(k)]) == 1
    weights_constraints = [And(w >= 0, w <= 1) for w in weights]

    responsibilities_sum = [Sum([responsibilities[i][j] for j in range(k)]) == 1 for i in range(n)]
    responsibilities_constraints = [And(responsibilities[i][j] >= 0, responsibilities[i][j] <= 1) for i in range(n) for j in range(k)]

    means_constraints = [And(*[means[i][j] == X[i][j] for j in range(d)]) for i in range(min(k, n))]

    cluster_assignments = [Int(f'cluster_{i}') for i in range(n)]
    cluster_constraints = [And(cluster_assignments[i] == If(responsibilities[i][j] == Max(*responsibilities[i]), j, cluster_assignments[i])) for i in range(n) for j in range(k)]
    
    distinct_clusters = Distinct(cluster_assignments)

    s = Solver()
    s.add(weights_sum)
    s.add(weights_constraints)
    s.add(responsibilities_sum)
    s.add(responsibilities_constraints)
    s.add(means_constraints)
    s.add(cluster_constraints)
    s.add(distinct_clusters)

    if s.check() == sat:
        return "true"
    else:
        return "false"

X = np.array([[11,5], [9,9], [0,9], [4,9], [1,8], [5,2], [2,5], [1,5]])
k = 2
result = check_labels(X, k)
print(result)

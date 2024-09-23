from z3 import *

def pairwise_knn(X):
    s = Solver()
    X = [[-1], [2], [100], [3]]

    num_points = len(X)
    distances = [[Real(f'distance_{i}_{j}') for j in range(num_points)] for i in range(num_points)]

    for i in range(num_points):
        s.add(distances[i][i] == 9999999)
        for j in range(i + 1, num_points):
            dist = (X[i][0] - X[j][0])
            
            s.add(If(dist < 0, distances[i][j] == dist*-1, distances[i][j] == dist))
            s.add(If(dist < 0, distances[j][i] == dist*-1, distances[j][i] == dist))
            # s.add(distances[j][i] == dist)

    knn_indices = [[Int(f'knn_indices_{i}_{j}') for j in range(2)] for i in range(num_points)]
    knn = [[Real(f'knn_{i}_{j}') for j in range(2)] for i in range(num_points)]

    for i in range(num_points):
        sorted_dist = [Real(f'sorted_dist_{i}_{j}') for j in range(num_points)]
        s.add(Or(sorted_dist[0] == distances[i][0], sorted_dist[0] == distances[i][1], sorted_dist[0] == distances[i][2], sorted_dist[0] == distances[i][3]))
        s.add(Or(sorted_dist[1] == distances[i][0], sorted_dist[1] == distances[i][1], sorted_dist[1] == distances[i][2], sorted_dist[1] == distances[i][3]))
        s.add(Or(sorted_dist[2] == distances[i][0], sorted_dist[2] == distances[i][1], sorted_dist[2] == distances[i][2], sorted_dist[2] == distances[i][3]))
        s.add(Or(sorted_dist[3] == distances[i][0], sorted_dist[3] == distances[i][1], sorted_dist[3] == distances[i][2], sorted_dist[3] == distances[i][3]))

        s.add(sorted_dist[0] < sorted_dist[1])
        s.add(sorted_dist[1] < sorted_dist[2])
        s.add(sorted_dist[2] < sorted_dist[3])

        s.add(knn[i][0] == sorted_dist[0])
        s.add(knn[i][1] == sorted_dist[1])

        for j in range(num_points):
            s.add(Implies(knn[i][0] == distances[i][j], knn_indices[i][0] == j))
            s.add(Implies(knn[i][1] == distances[i][j], knn_indices[i][1] == j))
        
    dist_k = [[Real(f'dist_k_{i}_{j}') for j in range(2)] for i in range(num_points)]
    for i in range(num_points):
        for j in range(num_points):
            if i!=j:
                s.add(Implies(knn_indices[i][0] == j, dist_k[i][0] == knn[j][1]))
                s.add(Implies(knn_indices[i][1] == j, dist_k[i][1] == knn[j][1]))
    
    reach_dist_array = [[Real(f'reach_dist_array_{i}_{j}') for j in range(2)] for i in range(num_points)]
    for i in range(num_points):
        for j in range(2):
            s.add(If(dist_k[i][j] <= knn[i][j], reach_dist_array[i][j] == knn[i][j], reach_dist_array[i][j] == dist_k[i][j]))

    _lrd = [Real(f'_lrd_{i}') for i in range(num_points)]
    for i in range(num_points):
        s.add(_lrd[i] == 1/((reach_dist_array[i][0]+reach_dist_array[i][1])/2 + 1e-10))

    lrd_ratios_array = [[Real(f'lrd_ratios_array_{i}_{j}') for j in range(2)] for i in range(num_points)]
    for i in range(num_points):
        for j in range(num_points):
            if i!=j:
                s.add(Implies(knn_indices[i][0] == j, lrd_ratios_array[i][0] == _lrd[j]/_lrd[i]))
                s.add(Implies(knn_indices[i][1] == j, lrd_ratios_array[i][1] == _lrd[j]/_lrd[i]))

    _nof = [Real(f'_nof_{i}') for i in range(num_points)]
    for i in range(num_points):
        s.add(_nof[i] == -1*((lrd_ratios_array[i][0]+lrd_ratios_array[i][1])/2))

    labels = [Int(f'labels_{i}') for i in range(num_points)]

    for i in range(num_points):
        s.add(If(_nof[i] > -1.5, labels[i] == 1, labels[i] == -1))

    if s.check() == sat:
        model = s.model()
        distances_result = [[model.evaluate(distances[i][j]).as_decimal(6) for j in range(2)] for i in range(num_points)]
        print(distances_result)
        knn_result = [[model.evaluate(knn[i][j]).as_decimal(6) for j in range(2)] for i in range(num_points)]
        knn_indices_result = [[model.evaluate(knn_indices[i][j]) for j in range(2)] for i in range(num_points)]
        
        print(knn_result)
        print(knn_indices_result)

        dist_k_result = [[model.evaluate(dist_k[i][j]) for j in range(2)] for i in range(num_points)]
        print(dist_k_result)
    
        reach_dist_array_result = [[model.evaluate(reach_dist_array[i][j]) for j in range(2)] for i in range(num_points)]
        print(reach_dist_array_result)

        lrd_result = [model.evaluate(_lrd[i]) for i in range(num_points)]
        print(lrd_result)

        lrd_ratios_array_result = [[model.evaluate(lrd_ratios_array[i][j]) for j in range(2)] for i in range(num_points)]
        print(lrd_ratios_array_result)

        nof_result = [model.evaluate(_nof[i]) for i in range(num_points)]
        print(nof_result)

        labels_result = [model.evaluate(labels[i]) for i in range(num_points)]
        print(labels_result)

    else:
        print("No solution found.")

# Example usage
X = [[1], [3], [100], [4]]  # 1D data points
k = 2  # Number of nearest neighbors to find for each point

# Solve for pairwise k-nearest neighbors
pairwise_knn(X)

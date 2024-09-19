from z3 import *

def euclidean_distance_squared(point1, point2):
    return Sum([(point1[i] - point2[i]) ** 2 for i in range(len(point1))])

def region_query_z3(s, m, point_id, eps, n_points):
    seeds = [Int(f'seed_{point_id}_{i}') for i in range(n_points)]
    
    for i in range(n_points):
        dist_squared = euclidean_distance_squared(m[point_id], m[i])
        s.add(If(dist_squared < eps**2, seeds[i] == 1, seeds[i] == 0))
    return seeds

def dbscan(m, eps, n_points, min_points):
    s = Solver()
    cluster_id = 1
    classifications = [Int(f'class_{i}') for i in range(n_points)]
    
    for point_id in range(n_points):
        seeds = region_query_z3(s, m, point_id, eps, n_points)
        
        inlier = Sum(seeds) >= min_points
        s.add(Implies(inlier, classifications[point_id] == cluster_id))
        
        if s.check() == sat:
            model = s.model()
            result_seeds = [i for i in range(n_points) if model[Int(f'seed_{point_id}_{i}')].as_long() == 1]

            if len(result_seeds) >= min_points:
                for seed_id in result_seeds:
                    s.add(classifications[seed_id] == cluster_id)
                while result_seeds:
                    current_point = result_seeds.pop(0)
                    new_seeds = region_query_z3(s, m, current_point, eps, n_points)
                    
                    if s.check() == sat:
                        model = s.model()
                        new_result_seeds = [i for i in range(n_points) if model[Int(f'seed_{current_point}_{i}')].as_long() == 1]
                        
                        if len(new_result_seeds) >= min_points:
                            for i in new_result_seeds:
                                if model[classifications[i]] is None or model[classifications[i]].as_long() == -1:
                                    if model[classifications[i]] is None:
                                        result_seeds.append(i)
                                    s.add(classifications[i] == cluster_id)
                cluster_id = cluster_id + 1

    s.add(Sum([If(classifications[j] == cluster_id, 1, 0) for j in range(n_points)]) >= min_points)

    if s.check() == sat:
        model = s.model()
        result_seeds = []
        for point_id in range(n_points):
            current_seeds = [i for i in range(n_points) if model[Int(f'seed_{point_id}_{i}')].as_long() == 1]
            result_seeds.append(current_seeds)
            print(f"Seed {point_id}:", current_seeds)
        
        print("Dataset:")
        for j in range(n_points):
            assigned_values = [model[m[j][i]] for i in range(2)]
            print(f"P{j}: {assigned_values}")
        
        print("Cluster Assignments:")
        for i in range(n_points):
            classification_value = model[classifications[i]]
            if classification_value is not None:
                print(f"P{i}: Cluster {classification_value.as_long()}")
            else:
                print(f"P{i}:not assigned")

        return result_seeds
    else:
        return "UnSat"

n_points = 7
m = [[Real(f'm_{i}_{j}') for i in range(2)] for j in range(n_points)]
eps = 0.5
min_points = 4

seeds_result = dbscan(m, eps, n_points, min_points)

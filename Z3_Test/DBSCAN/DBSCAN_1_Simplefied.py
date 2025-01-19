import numpy as np
import math

def _region_query(m, point_id, eps):
    n_points = m.shape[1]
    seeds = []
    for i in range(n_points):
        if math.sqrt(np.power(m[:, point_id] - m[:, i], 2).sum()) < eps:
            seeds.append(i)
    return seeds

def dbscan(m, eps, min_points):
    cluster_id = 1
    n_points = m.shape[1]
    classifications = [False] * n_points
    for point_id in range(0, n_points):
        point = m[:,point_id]
        if classifications[point_id] == False:
            seeds = _region_query(m, point_id, eps)
            if len(seeds) < min_points:
                classifications[point_id] = -1
            else:
                classifications[point_id] = cluster_id
                for seed_id in seeds:
                    classifications[seed_id] = cluster_id
                    
                while len(seeds) > 0:
                    current_point = seeds[0]
                    results = _region_query(m, current_point, eps)
                    if len(results) >= min_points:
                        for i in range(0, len(results)):
                            result_point = results[i]
                            if classifications[result_point] == False or classifications[result_point] == -1:
                                if classifications[result_point] == False:
                                    seeds.append(result_point)
                                classifications[result_point] = cluster_id
                    seeds = seeds[1:]


                cluster_id = cluster_id + 1
    return classifications

m = np.matrix('1 1.2 0.8 3.7 3.9 3.6 10; 1.1 0.8 1 4 3.9 4.1 10')
eps = 0.5
min_points = 2
labels = dbscan(m, eps, min_points)
print(labels)
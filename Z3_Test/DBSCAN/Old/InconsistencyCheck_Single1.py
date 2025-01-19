from z3 import *

def euclidean_distance_squared(point1, point2):
    return Sum([(point1[i] - point2[i]) ** 2 for i in range(len(point1))])

def region_query_1(s, m, point_id, eps, n_points):
    seeds = [Int(f'seed_{point_id}_{i}') for i in range(n_points)]
    
    for i in range(n_points):
        dist_squared = euclidean_distance_squared(m[point_id], m[i])
        s.add(If(dist_squared < eps**2, seeds[i] == 1, seeds[i] == 0))
    return seeds


def dbscan_1(s, m, n_points, eps, min_points):
    classification = Bool('C0')
    
    seeds = region_query_1(s, m, 0, eps, n_points)
    inlier = Sum(seeds) >= min_points
    
    s.add(Implies(inlier, classification == True))
    if s.check(classification == True):
        print("s")
        return classification
    else:
        for i in range(n_points):
            if s.check(seeds[i].as_long() == 1):
                seeds_2 = region_query_1(s, m, i, eps, n_points)
                inlier = Sum(seeds_2) >= min_points
                s.add(Implies(inlier, classification == True))
                return classification
        s.add(classification == False)
        return classification

def check_inconsistency():
    s = Solver()
    n_points = 3
    m = [[Real(f'm_{i}_{j}') for i in range(2)] for j in range(n_points)]
    eps = 0.5
    min_points = 2

    classifications_1 = dbscan_1(s, m, n_points, 0.1, 2)
    classifications_2 = dbscan_1(s, m, n_points, 1.1, 2)
    s.add(classifications_1==False)
    # s.add(classifications_2==True)
    # s.add(Or([classifications_1[i] != classifications_2[i] for i in range(n_points)]))
    # s.add(Or([classifications_1[i] == 1 for i in range(n_points)]))

    if s.check() == sat:
        model = s.model()
        # result_seeds = []
        # for point_id in range(n_points):
        #     current_seeds = [i for i in range(n_points) if model[Int(f'seed_{point_id}_{i}')].as_long() == 1]
        #     result_seeds.append(current_seeds)
        #     print(f"Seed {point_id}:", current_seeds)
        
        print("Dataset:")
        for j in range(n_points):
            assigned_values = [model[m[j][i]] for i in range(2)]
            print(f"P{j}: {assigned_values}")
        print(model[classifications_1])
        print(model[classifications_2])
        # print("Cluster 1 Assignments:")
        # for i in range(n_points):
        #     classification1_value = model[classifications_1[i]]
        #     if classification1_value is not None:
        #         print(f"P{i}: Cluster {classification1_value.as_long()}")
        #     else:
        #         print(f"P{i}:not assigned")
        # print("Cluster 2 Assignments:")
        # for i in range(n_points):
        #     classification2_value = model[classifications_2[i]]
        #     if classification2_value is not None:
        #         print(f"P{i}: Cluster {classification2_value.as_long()}")
        #     else:
        #         print(f"P{i}:not assigned")
    else:
        print("UnSat")

check_inconsistency()

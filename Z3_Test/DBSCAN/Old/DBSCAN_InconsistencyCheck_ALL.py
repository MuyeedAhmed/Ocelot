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
    cluster_id = 1  # Start cluster ID from 1
    classifications = [Int(f'class_{i}') for i in range(n_points)]
    assigned_status = [Bool(f'assigned_{i}') for i in range(n_points)]  # Auxiliary variables

    for point_id in range(n_points):
        # Perform region query to find neighboring points (seeds)
        seeds = region_query_1(s, m, point_id, eps, n_points)

        # Determine if the current point is a core point
        core_point = Sum(seeds) >= min_points

        # Only add constraints if not already assigned
        if not s.check(assigned_status[point_id] == True):  # Check if assigned_status[point_id] is False
            s.push()
            # If the point is a core point, assign it to the current cluster
            s.add(Implies(core_point, And(classifications[point_id] == cluster_id, assigned_status[point_id] == True)))

            if s.check() == sat:
                model = s.model()
                # Check if classifications[point_id] is assigned to the current cluster_id
                classification_value = model[classifications[point_id]]
                if classification_value is not None and classification_value.as_long() == cluster_id:
                    result_seeds = [i for i in range(n_points) if model[Int(f'seed_{point_id}_{i}')].as_long() == 1]

                    # Assign all seeds to the current cluster
                    for seed_id in result_seeds:
                        s.add(Or(classifications[seed_id] == -1, classifications[seed_id] == cluster_id))
                        s.add(classifications[seed_id] == cluster_id)
                        s.add(assigned_status[seed_id] == True)  # Mark seed as assigned

                    # Expand the cluster with reachable points
                    while result_seeds:
                        current_point = result_seeds.pop(0)
                        new_seeds = region_query_1(s, m, current_point, eps, n_points)

                        if s.check() == sat:
                            model = s.model()
                            new_result_seeds = [i for i in range(n_points) if model[Int(f'seed_{current_point}_{i}')].as_long() == 1]

                            if len(new_result_seeds) >= min_points:
                                for i in new_result_seeds:
                                    # Ensure we only add unclassified points to the result_seeds
                                    if model[classifications[i]] is None or model[classifications[i]].as_long() == -1:
                                        result_seeds.append(i)
                                        s.add(classifications[i] == cluster_id)
                                        s.add(assigned_status[i] == True)  # Mark as assigned

                    # Increment the cluster ID for the next potential cluster
                    cluster_id += 1
            else:
                # If not a core point, mark as unclassified
                s.add(classifications[point_id] == -1)
            
            s.pop()

    return classifications




def check_inconsistency():
    s = Solver()
    n_points = 3
    m = [[Real(f'm_{i}_{j}') for i in range(2)] for j in range(n_points)]
    eps = 0.5
    min_points = 2

    classifications_1 = dbscan_1(s, m, n_points, 0.1, 2)
    classifications_2 = dbscan_1(s, m, n_points, 1.1, 2)

    s.add(Or([classifications_1[i] != classifications_2[i] for i in range(n_points)]))
    # s.add(Or([classifications_1[i] != 1 for i in range(n_points)]))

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
        
        print("Cluster 1 Assignments:")
        for i in range(n_points):
            classification1_value = model[classifications_1[i]]
            if classification1_value is not None:
                print(f"P{i}: Cluster {classification1_value.as_long()}")
            else:
                print(f"P{i}:not assigned")
        print("Cluster 2 Assignments:")
        for i in range(n_points):
            classification2_value = model[classifications_2[i]]
            if classification2_value is not None:
                print(f"P{i}: Cluster {classification2_value.as_long()}")
            else:
                print(f"P{i}:not assigned")
    else:
        print("UnSat")

check_inconsistency()

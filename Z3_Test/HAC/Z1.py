from z3 import *

# Function to compute the centroid of a cluster
def compute_centroid(cluster):
    # Symbolically compute the centroid by averaging each dimension
    return [Sum([point[i] for point in cluster]) / len(cluster) for i in range(len(cluster[0]))]

# Function to compute Ward distance symbolically between two clusters
def ward_distance(cluster1, cluster2):
    centroid1 = compute_centroid(cluster1)
    centroid2 = compute_centroid(cluster2)
    
    # Ward distance is proportional to the squared distance between centroids
    dist_squared = Sum([(centroid1[i] - centroid2[i]) ** 2 for i in range(len(centroid1))])
    size1 = len(cluster1)
    size2 = len(cluster2)
    
    return (size1 * size2) / (size1 + size2) * dist_squared

# Main function to perform HAC with Ward's method using Z3
def ward_hac_z3(data_points):
    clusters = [[point] for point in data_points]
    s = Optimize()

    # While there are more than one cluster
    while len(clusters) > 1:
        best_merge = None
        min_distance = None

        # Precompute all distances between clusters without push/pop
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                distance = ward_distance(clusters[i], clusters[j])
                s.minimize(distance)
                if s.check() == sat:
                    model = s.model()
                    distance_value = model.eval(distance).as_decimal(6)  # Extract the distance value

                    if min_distance is None or float(distance_value) < float(min_distance):
                        min_distance = distance_value
                        best_merge = (i, j)
        
        if best_merge:
            i, j = best_merge
            # Merge clusters i and j
            new_cluster = clusters[i] + clusters[j]
            clusters = [clusters[k] for k in range(len(clusters)) if k != i and k != j]
            clusters.append(new_cluster)

            print(f"Merged clusters {i} and {j}, new cluster size: {len(new_cluster)}")
    
    return clusters

# Example with symbolic data points
n = 2  # Number of dimensions
data_points = [[Real(f'x_{i}_{j}') for j in range(n)] for i in range(4)]

# Running the HAC Ward Z3 method
final_cluster = ward_hac_z3(data_points)

# Output the final symbolic cluster
print("\nFinal symbolic cluster:", final_cluster)

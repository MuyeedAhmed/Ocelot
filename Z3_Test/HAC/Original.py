import numpy as np

def euclidean_distance(point1, point2):
    return np.sum((point1 - point2) ** 2)

def compute_centroid(cluster):
    return np.mean(cluster, axis=0)

def ward_distance(cluster1, cluster2):
    centroid1 = compute_centroid(cluster1)
    centroid2 = compute_centroid(cluster2)
    dist_centroids = euclidean_distance(centroid1, centroid2)
    
    size1 = len(cluster1)
    size2 = len(cluster2)
    
    return (size1 * size2) / (size1 + size2) * dist_centroids

def ward_hac(data_points):
    clusters = [[point] for point in data_points]

    while len(clusters) > 1:
        min_distance = float('inf')
        clusters_to_merge = (None, None)

        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                distance = ward_distance(np.array(clusters[i]), np.array(clusters[j]))
                if distance < min_distance:
                    min_distance = distance
                    clusters_to_merge = (i, j)

        i, j = clusters_to_merge
        new_cluster = clusters[i] + clusters[j]
        del clusters[j]
        del clusters[i]
        clusters.append(new_cluster)
        if len(clusters) == 2:
            return clusters
        print(f"Merged clusters {i} and {j} into one: new cluster size is {len(new_cluster)}")

    return clusters

data_points = np.array([[1, 2], [3, 3], [5, 4], [8, 7]])

final_cluster = ward_hac(data_points)

print("\nFinal cluster:", final_cluster)



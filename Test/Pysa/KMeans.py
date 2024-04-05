# Let's start coding the classes outlined in the plan.

class Point:
    def __init__(self, coordinates):
        self.coordinates = coordinates

    def distance(self, other):
        return sum((a - b) ** 2 for a, b in zip(self.coordinates, other.coordinates)) ** 0.5

class Cluster:
    def __init__(self, centroid):
        self.centroid = centroid
        self.points = []

    def add_point(self, point):
        self.points.append(point)

    def calculate_new_centroid(self):
        if not self.points:
            return self.centroid  # No change if no points are assigned

        num_points = len(self.points)
        new_centroid_coordinates = [sum(point.coordinates[i] for point in self.points) / num_points for i in range(len(self.points[0].coordinates))]
        self.centroid = Point(new_centroid_coordinates)

    def clear_points(self):
        self.points = []

class KMeans:
    def __init__(self, k, points, max_iterations=100):
        self.k = k
        self.points = points
        self.max_iterations = max_iterations
        self.clusters = [Cluster(self._choose_initial_centroid()) for _ in range(k)]

    def _choose_initial_centroid(self):
        # For simplicity, we'll choose a random point as the initial centroid. In practice, K-means++ is a better approach.
        import random
        return random.choice(self.points)

    def _assign_points_to_nearest_cluster(self):
        for point in self.points:
            nearest_cluster = min(self.clusters, key=lambda cluster: point.distance(cluster.centroid))
            nearest_cluster.add_point(point)

    def _recalculate_centroids(self):
        for cluster in self.clusters:
            cluster.calculate_new_centroid()

    def _clear_clusters(self):
        for cluster in self.clusters:
            cluster.clear_points()

    def fit(self):
        for _ in range(self.max_iterations):
            self._clear_clusters()
            self._assign_points_to_nearest_cluster()
            old_centroids = [cluster.centroid for cluster in self.clusters]
            self._recalculate_centroids()
            if all(old_centroid.distance(new_centroid) < 0.001 for old_centroid, new_centroid in zip(old_centroids, [cluster.centroid for cluster in self.clusters])):
                break  # Convergence reached

# Note: The Utils class or functions for data loading and preprocessing are not included here for brevity.

# Example function calls are commented out to adhere to the guidelines.
# points = [Point([1, 2]), Point([1, 3]), Point([4, 5])]
# kmeans = KMeans(2, points)
# kmeans.fit()

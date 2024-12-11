import numpy as np
from sklearn.neighbors import NearestNeighbors

class LocalOutlierFactor:
    """Unsupervised Outlier Detection using Local Outlier Factor (LOF)."""

    def __init__(self, n_neighbors=20, algorithm='auto', leaf_size=30,
                 metric='minkowski', p=2, contamination="auto", novelty=False, n_jobs=None):
        self.n_neighbors = n_neighbors
        self.algorithm = algorithm
        self.leaf_size = leaf_size
        self.metric = metric
        self.p = p
        self.contamination = contamination
        self.novelty = novelty
        self.n_jobs = n_jobs

    def fit(self, X):
        """Fit the model to the training data."""
        self.X_train_ = np.asarray(X)
        n_samples = self.X_train_.shape[0]

        if self.n_neighbors > n_samples:
            self.n_neighbors_ = max(1, n_samples - 1)
        else:
            self.n_neighbors_ = self.n_neighbors

        # Find the k-nearest neighbors
        self.nn_ = NearestNeighbors(n_neighbors=self.n_neighbors_,
                                    algorithm=self.algorithm,
                                    leaf_size=self.leaf_size,
                                    metric=self.metric,
                                    p=self.p,
                                    n_jobs=self.n_jobs).fit(self.X_train_)

        self.distances_, self.indices_ = self.nn_.kneighbors(self.X_train_)

        # Compute the Local Reachability Density (LRD)
        self.lrd_ = self._local_reachability_density()

        # Compute the negative outlier factor (LOF scores)
        lrd_ratios = (self.lrd_[self.indices_] / self.lrd_[:, np.newaxis])
        self.negative_outlier_factor_ = -np.mean(lrd_ratios, axis=1)

        # Set the offset for the contamination level
        if self.contamination == "auto":
            self.offset_ = -1.5
        else:
            self.offset_ = np.percentile(self.negative_outlier_factor_, 100.0 * self.contamination)

        return self

    def _local_reachability_density(self):
        """Compute the local reachability density (LRD) for each sample."""
        # k-distance is the distance to the k-th nearest neighbor
        k_dist = self.distances_[:, -1]

        # Reachability distance: maximum of the distance to a neighbor and the neighbor's k-distance
        reach_dist = np.maximum(self.distances_, k_dist[:, np.newaxis])

        # Local reachability density is the inverse of the average reachability distance
        return 1.0 / (np.mean(reach_dist, axis=1) + 1e-10)

    def fit_predict(self, X):
        """Fit the model and return the predicted labels for the training data."""
        self.fit(X)
        return np.where(self.negative_outlier_factor_ < self.offset_, -1, 1)

    def predict(self, X):
        """Predict labels for new data (only for novelty detection)."""
        if not self.novelty:
            raise AttributeError("predict is only available when novelty=True")

        X = np.asarray(X)
        distances_X, indices_X = self.nn_.kneighbors(X)

        lrd_X = self._local_reachability_density_new_data(distances_X, indices_X)
        lrd_ratios = self.lrd_[indices_X] / lrd_X[:, np.newaxis]

        negative_outlier_factor_X = -np.mean(lrd_ratios, axis=1)
        return np.where(negative_outlier_factor_X < self.offset_, -1, 1)

    def _local_reachability_density_new_data(self, distances_X, indices_X):
        """Compute the LRD for new, unseen data."""
        k_dist = self.distances_[:, -1][indices_X]
        reach_dist = np.maximum(distances_X, k_dist)

        return 1.0 / (np.mean(reach_dist, axis=1) + 1e-10)

# Example Usage
if __name__ == "__main__":
    # Data (toy example with normal and outlier points)
    X = [[-1.1], [0.2], [101.1], [0.3]]
    
    lof = LocalOutlierFactor(n_neighbors=2)
    y_pred = lof.fit_predict(X)
    
    print("Predicted labels (1 for inliers, -1 for outliers):", y_pred)
    print("Negative outlier factor:", lof.negative_outlier_factor_)

import numpy as np
from scipy.stats import chi2

class RobustCovarianceAnomalyDetector:
    def __init__(self, contamination=0.1):
        """
        Initializes the Robust Covariance Anomaly Detector.
        
        Parameters:
        - contamination: The proportion of outliers in the data set. This helps in threshold determination.
        """
        self.contamination = contamination
        self.mean_ = None
        self.covariance_ = None
        self.inv_covariance_ = None
        self.threshold_ = None

    def fit(self, X):
        """
        Fit the model using the Minimum Covariance Determinant (MCD) estimator.
        
        Parameters:
        - X: The input data matrix (n_samples, n_features).
        """
        X = np.asarray(X)
        n_samples, n_features = X.shape

        # Step 1: Calculate MCD (Minimum Covariance Determinant)
        # Randomly choose a subset of points, compute the determinant, and find the subset with the minimum determinant.
        num_subsets = 500
        subset_size = int((1 - self.contamination) * n_samples)
        best_det = np.inf
        best_mean = None
        best_cov = None

        for _ in range(num_subsets):
            subset_indices = np.random.choice(n_samples, subset_size, replace=False)
            subset = X[subset_indices]

            # Compute mean and covariance of the subset
            subset_mean = np.mean(subset, axis=0)
            subset_cov = np.cov(subset, rowvar=False)

            # Calculate the determinant of the covariance matrix
            det_cov = np.linalg.det(subset_cov)

            if det_cov < best_det:
                best_det = det_cov
                best_mean = subset_mean
                best_cov = subset_cov

        # Use the best subset mean and covariance as robust estimates
        self.mean_ = best_mean
        self.covariance_ = best_cov
        self.inv_covariance_ = np.linalg.inv(self.covariance_)

        # Step 2: Calculate the Mahalanobis distance for each point
        distances = self._mahalanobis_distances(X)

        # Step 3: Determine the threshold using chi-squared distribution
        self.threshold_ = chi2.ppf((1 - self.contamination), df=n_features)
    
    def _mahalanobis_distances(self, X):
        """
        Compute the Mahalanobis distance of each sample in X.
        
        Parameters:
        - X: The input data matrix (n_samples, n_features).
        
        Returns:
        - distances: The Mahalanobis distance of each sample.
        """
        X_centered = X - self.mean_
        left_term = np.dot(X_centered, self.inv_covariance_)
        distances = np.einsum('ij,ij->i', left_term, X_centered)
        return distances

    def predict(self, X):
        """
        Predict if a point is an anomaly or not.
        
        Parameters:
        - X: The input data matrix (n_samples, n_features).
        
        Returns:
        - labels: An array where 1 indicates an anomaly and 0 indicates normal.
        """
        distances = self._mahalanobis_distances(X)
        return (distances > self.threshold_).astype(int)

    def decision_function(self, X):
        """
        Compute the Mahalanobis distance of each sample.
        
        Parameters:
        - X: The input data matrix (n_samples, n_features).
        
        Returns:
        - distances: The Mahalanobis distance of each sample.
        """
        return self._mahalanobis_distances(X)

# Example usage
if __name__ == "__main__":
    # Generate synthetic data
    # np.random.seed(42)
    # X = np.random.randn(10, 2)  # 100 samples with 2 features
    # X[:10] += 5  # Injecting some outliers
    # print(X)

    X = [[5.49671415, 4.8617357 ],
        [5.64768854, 6.52302986],
        [4.76584663, 4.76586304],
        [6.57921282, 5.76743473],
        [4.53052561, 5.54256004],
        [4.53658231, 4.53427025],
        [5.24196227, 3.08671976],
        [3.27508217, 4.43771247],
        [3.98716888, 5.31424733],
        [4.09197592, 3.5876963 ]]
    # Initialize and fit the robust covariance anomaly detector
    detector = RobustCovarianceAnomalyDetector(contamination=0.1)
    detector.fit(X)

    # Predict anomalies
    predictions = detector.predict(X)
    print("Anomaly Predictions:", predictions)


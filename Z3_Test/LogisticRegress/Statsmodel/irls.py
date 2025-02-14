import numpy as np

# def sigmoid(z):
#     return 1 / (1 + np.exp(-z))

def sigmoid(z):
    return np.where(z < -10, 0, np.where(z > 10, 1, 0.5 + z / 20))

def irls(X, y, max_iter=1, tol=1e-6):
    """Logistic Regression using IRLS"""
    n_samples, n_features = X.shape
    beta = np.zeros(n_features)  # Initialize coefficients

    for _ in range(max_iter):
        eta = X @ beta  # Linear predictor
        p = sigmoid(eta)  # Predicted probabilities
        W = np.diag(p * (1 - p))  # Weight matrix

        # Compute z (adjusted response)
        z = eta + np.linalg.pinv(W) @ (y - p)
        print("z", z)

        # Update beta using weighted least squares
        beta_new = np.linalg.pinv(X.T @ W @ X) @ (X.T @ W @ z)

        # Check for convergence
        if np.linalg.norm(beta_new - beta) < tol:
            break
        beta = beta_new

    return beta

X = np.array([[1, 2,8], [1, 3,8], [1, 5,0], [1, 7,80], [1, 9,5], [1,8, 11]])
y = np.array([0, 0, 0, 1, 1, 1])

beta_hat = irls(X, y)
print("Estimated Coefficients:", beta_hat)

import numpy as np
from scipy.special import expit

class LogisticRegression:
    def __init__(self, solver='saga', random_state=None, tol=1e-4, max_iter=100, learning_rate=0.01, n_jobs=1):
        self.solver = solver
        self.random_state = random_state
        self.tol = tol
        self.max_iter = max_iter
        self.learning_rate = learning_rate
        self.n_jobs = n_jobs
        self.coef_ = None
        self.intercept_ = None

    def _initialize_params(self, n_features):
        if self.random_state is not None:
            np.random.seed(self.random_state)
        self.coef_ = np.random.randn(n_features)
        self.intercept_ = 0.0

    def _compute_gradient(self, X, y, predictions):
        errors = predictions - y
        grad_w = np.dot(X.T, errors) / len(y)
        grad_b = np.sum(errors) / len(y)
        return grad_w, grad_b

    def _update_params(self, grad_w, grad_b):
        self.coef_ -= self.learning_rate * grad_w
        self.intercept_ -= self.learning_rate * grad_b

    def _optimize(self, X, y):
        for iteration in range(self.max_iter):
            linear_output = np.dot(X, self.coef_) + self.intercept_
            predictions = expit(linear_output)

            grad_w, grad_b = self._compute_gradient(X, y, predictions)

            self._update_params(grad_w, grad_b)

            if np.linalg.norm(grad_w) < self.tol and abs(grad_b) < self.tol:
                print(f"Converged after {iteration + 1} iterations.")
                break

    def fit(self, X, y):
        n_features = X.shape[1]
        self._initialize_params(n_features)

        self._optimize(X, y)

        return self

    def predict_proba(self, X):
        linear_output = np.dot(X, self.coef_) + self.intercept_
        return expit(linear_output)

    def predict(self, X):
        proba = self.predict_proba(X)
        return (proba >= 0.5).astype(int)

if __name__ == "__main__":
    np.random.seed(42)
    X = np.random.randn(100, 2)
    y = (X[:, 0] + X[:, 1] > 0).astype(int)

    model = LogisticRegression(solver='saga', random_state=42, max_iter=500, learning_rate=0.1)
    model.fit(X, y)

    print("Predictions:", model.predict(X))
    print("Coefficients:", model.coef_)
    print("Intercept:", model.intercept_)


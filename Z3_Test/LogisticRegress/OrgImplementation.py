import numpy as np

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

# def sigmoid(z):
#     # print(z)
#     if z < -10:
#         return 0
#     else:
#         if z > 10:
#             return 1
#         else:
#             return 0.5 + z/20


def logistic_regression(X, y, learning_rate=0.01, max_iter=100, tol=1e-4):
    n_features = X.shape[1]
    coef = np.zeros(n_features)
    intercept = 0.0

    for iteration in range(max_iter):
        indices = np.arange(X.shape[0])
        np.random.shuffle(indices)
        X, y = X[indices], y[indices]

        for i in range(len(X)):
            X_batch = X[i:i+1]
            y_batch = y[i:i+1]

            linear_output = np.dot(X_batch, coef) + intercept
            predictions = sigmoid(linear_output)

            errors = predictions - y_batch
            grad_w = np.dot(X_batch.T, errors) / len(y_batch)
            grad_b = np.sum(errors) / len(y_batch)
            coef -= learning_rate * grad_w
            intercept -= learning_rate * grad_b
            # print("Iteration: ", iteration, i)
            # print("\tlinear_output: ", linear_output)
            # print("\tpredictions: ", predictions)
            # print()
            # print(coef)
            # print(intercept)

        if np.linalg.norm(grad_w) < tol and abs(grad_b) < tol:
            print(f"Converged after {iteration + 1} iterations.")
            break

    return coef, intercept

def predict(X, coef, intercept):
    linear_output = np.dot(X, coef) + intercept
    proba = sigmoid(linear_output)
    return (proba >= 0.5).astype(int)

if __name__ == "__main__":
    X = np.random.randn(100, 2)
    y = (X[:, 0] + X[:, 1] > 0).astype(int)

    # X = np.array([[4,2], [1,2], [3,1],[6,5]])
    # y = np.array([0, 0, 0, 0])
    coef, intercept = logistic_regression(X, y, learning_rate=0.1, max_iter=100, tol=1e-4)

    # predictions = predict(X, coef, intercept)
    # print("Predictions:", predictions)
    # print("Coefficients:", coef)
    # print("Intercept:", intercept)

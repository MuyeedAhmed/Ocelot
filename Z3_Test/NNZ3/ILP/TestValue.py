import numpy as np

X = np.array([
    [2, 3], [4, 1], [5, -2], [-3, 6], [7, -4],
    [0, 2], [-1, 5], [3, -3], [2, -5], [4, 0]
])

W1 = np.array([[1, -1], [2, 3]])
b1 = np.array([5.0, -3.0])
W2 = np.array([[0.5], [-1.5]])

b2 = 0

def relu(z):
    return np.maximum(0, z)

Z1 = X @ W1 + b1
# print(Z1)
A1 = relu(Z1)
# print(A1)
Z2 = A1 @ W2 + b2
# print(Z2)
y = Z2

# Print the output
print("Output y:\n", y.reshape(1,-1)[0]>=0)

y_t = [0, 0, 0, 0, 1, 0, 0, 0, 0, 0]
# y_t = [1, 0, 1, 1, 0, 1, 0, 1, 0, 1]
# print(y_t)
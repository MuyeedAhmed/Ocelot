from sklearn.linear_model import LogisticRegression
from sklearn.datasets import make_classification
import numpy as np

def train_model(X, y, random_state):
    # model = LogisticRegression(solver='saga', max_iter=1000)
    model = LogisticRegression(solver='saga')

    model.fit(X, y)
    return model.predict(X)

n_datasets = 1
n_features = 20
n_samples = 500
random_state = 0

flag = True

for i in range(n_datasets):
    X, y = make_classification(n_samples=n_samples, n_features=n_features, random_state=i)
    
    labels_1 = train_model(X, y, random_state)
    # labels_2 = train_model(X, y, random_state)

#     # print(labels_1)
#     # print(labels_2)
#     if not np.array_equal(labels_1, labels_2):
#         print(f"Random State {i}: ND")
#         flag = False
#         break
#     print("Deter")
# if flag:
#     print("Deterministic")



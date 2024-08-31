import numpy as np
from sklearn.cluster import AffinityPropagation
from sklearn import metrics
from sklearn.datasets import make_blobs
import matplotlib.pyplot as plt
from sklearn.metrics import pairwise_distances

X = [[1, 1], [-1, -1], [1, -1]]

affinity_propagation = AffinityPropagation(max_iter=1)
affinity_propagation.fit(X)


# S = np.array([[0, -8, -4],
#               [-8, 0, -4],
#               [-4, -4, 0]], dtype=np.float64)
# for c in range(3):
#     for r in range(3):
#         if r == 0:
#             S[r][c] += (2.220446049250313e-16 * S[r][c] + 2.2250738585072014e-308 * 100) * 100
#         # else:
#         #     S[r][c] += (2.220446049250313e-16 * S[r][c] + 2.2250738585072014e-308 * 100) * -6

# # print(S)

# affinity_propagation = AffinityPropagation(affinity='precomputed')

# affinity_propagation.fit(S)

labels = affinity_propagation.labels_
print(labels)









# squared_distances = pairwise_distances(X)
# print(squared_distances)

# import numpy as np

# S = np.array([[0, -8, -4],
#               [-8, 0, -4],
#               [-4, -4, 0]], dtype=np.float64)




# eps = np.finfo(S.dtype).eps
# tiny = np.finfo(S.dtype).tiny

# # print(eps, tiny)

# n_samples = S.shape[0]



# A = (2.220446049250313e-16 * S + 2.2250738585072014e-308 * 100) * 6
# print(A)



# A = (
#         np.finfo(S.dtype).eps * S + np.finfo(S.dtype).tiny * 100
#     ) * random_state.standard_normal(size=(n_samples, n_samples))



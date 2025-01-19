from sklearn.cluster import AffinityPropagation # type: ignore
import numpy as np # type: ignore
X = np.array([[-1], [2], [3], [4], [5]])
clustering = AffinityPropagation(max_iter=200).fit(X)

print(clustering.labels_)

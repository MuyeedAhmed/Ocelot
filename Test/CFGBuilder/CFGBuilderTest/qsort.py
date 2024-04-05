import numpy as np
from sklearn.cluster import AffinityPropagation

def qsort(a):
    X = np.array([[1, 2], [1, 4], [1, 0],
               [4, 2], [4, 4], [4, 0]])
    clustering = AffinityPropagation(random_state=5).fit(X)
    for i in range(len(X)):
        if i < 7:
            print("k")
        else:
            print(a)
            
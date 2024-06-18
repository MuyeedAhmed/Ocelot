import numpy as np
from sklearn.cluster import AffinityPropagation
from sklearn import metrics


for i in range(100):
    X = np.random.rand(6, 2)
    
    af1 = AffinityPropagation().fit(X)
    labels1 = af1.labels_
    
    af2 = AffinityPropagation().fit(X)
    labels2 = af2.labels_
    
    ari = metrics.adjusted_rand_score(labels1, labels2)
    if ari != 1:
        print(X)
        print(f'Labels from first run: {labels1}')
        print(f'Labels from second run: {labels2}')
        print(f'Adjusted Rand Index between the two runs: {ari:.3f}')


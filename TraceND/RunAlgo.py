import sys
import numpy as np
import pandas as pd

from sklearn.cluster import AffinityPropagation
from sklearn.cluster import SpectralClustering


if __name__ == "__main__":
    args = sys.argv
    # np.random.seed(42)
    # X = np.random.rand(100, 2)
    X = pd.read_csv("/Users/muyeedahmed/Desktop/Gitcode/AD_Attack/Dataset/analcatdata_apnea2.csv")
    if args[1] == "AP":
        clustering = AffinityPropagation().fit(X)
    elif args[1] == "SC":
        clustering = SpectralClustering().fit(X)
    


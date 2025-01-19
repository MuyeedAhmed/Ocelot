import pandas as pd
from z3 import *
import numpy as np
import random

def kmeans(X, num_clusters = 2):
    solver = Solver()
    
    num_points = X.shape[0]
    num_features = X.shape[1]
    
    data = [[Real(f'x_{i}_{j}') for j in range(num_features)] for i in range(num_points)]
    for i in range(num_points):
        for j in range(num_features):
            data[i][j] = X.iloc[i, j]

            
    centroids1 = [[Real(f'c1_{j}_{f}') for f in range(num_features)] for j in range(num_clusters)]
    centroids2 = [[Real(f'c2_{j}_{f}') for f in range(num_features)] for j in range(num_clusters)]
    
    labels1 = [Int(f'label1_{i}') for i in range(num_points)]
    labels2 = [Int(f'label2_{i}') for i in range(num_points)]
    
    for i in range(num_points):
        solver.add(And(labels1[i] >= 0, labels1[i] < num_clusters))
        solver.add(And(labels2[i] >= 0, labels2[i] < num_clusters))

    for i in range(num_points):
        for j in range(num_clusters):
            centroid = centroids1[j]
            distance = Sum([(data[i][f] - centroid[f]) ** 2 for f in range(num_features)])
            solver.add(Implies(labels1[i] == j, And([distance <= Sum([(data[i][f] - centroids1[k][f]) ** 2 for f in range(num_features)]) for k in range(num_clusters) if k != j])))
    
    for i in range(num_points):
        for j in range(num_clusters):
            centroid = centroids2[j]
            distance = Sum([(data[i][f] - centroid[f]) ** 2 for f in range(num_features)])
            solver.add(Implies(labels2[i] == j, And([distance <= Sum([(data[i][f] - centroids2[k][f]) ** 2 for f in range(num_features)]) for k in range(num_clusters) if k != j])))
    
    """ ARI """ 

    # contingency_table = [[Int(f'contingency_{i}_{j}') for j in range(num_clusters)] for i in range(num_clusters)]
    # for i in range(num_clusters):
    #     for j in range(num_clusters):
    #         solver.add(contingency_table[i][j] >= 0)
    
    # for i in range(num_points):
    #     for j in range(num_clusters):
    #         for k in range(num_clusters):
    #             solver.add(If(And(labels1[i] == j, labels2[i] == k), contingency_table[j][k] == contingency_table[j][k] + 1, True))
    
    # a = [Sum([contingency_table[i][j] for j in range(num_clusters)]) for i in range(num_clusters)]
    # b = [Sum([contingency_table[i][j] for i in range(num_clusters)]) for j in range(num_clusters)]
    # sum_comb_c = Sum([Sum([If(contingency_table[i][j] > 1, contingency_table[i][j] * (contingency_table[i][j] - 1) / 2, 0) for j in range(num_clusters)]) for i in range(num_clusters)])
    # sum_comb_a = Sum([If(a[i] > 1, a[i] * (a[i] - 1) / 2, 0) for i in range(num_clusters)])
    # sum_comb_b = Sum([If(b[j] > 1, b[j] * (b[j] - 1) / 2, 0) for j in range(num_clusters)])
    
    # n = num_points
    # sum_comb = n * (n - 1) / 2
    
    # ari = (sum_comb_c - (sum_comb_a * sum_comb_b) / sum_comb) / (0.5 * (sum_comb_a + sum_comb_b) - (sum_comb_a * sum_comb_b) / sum_comb)

    # solver.add(ari < 1)
    ''' Try 2'''
    # all_1 = And([labels1[i] + labels2[i] == 1 for i in range(num_points)])
    # no_1 = And([labels1[i] + labels2[i] != 1 for i in range(num_points)])
    # not_all_sum_2 = Not(And([labels1[i] + labels2[i] == 2 for i in range(num_points)]))
    # not_all_sum_0 = Not(And([labels1[i] + labels2[i] == 0 for i in range(num_points)]))
    
    # solver.add(Not(And(Or(all_1, no_1), not_all_sum_2, not_all_sum_0)))
    '''Try 3'''
    solver.add(
        If(labels1[0] == labels2[0],
           Or([labels1[i] != labels2[i] for i in range(num_points)]),
           Or([labels1[i] == labels2[i] for i in range(num_points)]))
    )
    if solver.check() == sat:
        
        model = solver.model()
        result_labels1 = [model[label].as_long() for label in labels1]
        result_labels2 = [model[label].as_long() for label in labels2]
        print("Labels1:", result_labels1)
        print("Labels2:", result_labels2)
        
        # for i in range(num_points):
        #     point = [model[data[i][j]] for j in range(num_features)]
        #     print(f"{i}: {point}")
    else:
        print("False.")


X = pd.read_csv("/Users/muyeedahmed/Desktop/Gitcode/Datasets/analcatdata_gviolence.csv")
kmeans(X)

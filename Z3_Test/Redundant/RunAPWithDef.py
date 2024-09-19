import numpy as np
import pandas as pd
from sklearn.cluster import AffinityPropagation
from sklearn.metrics import adjusted_rand_score

def Run(mode):
    f = open(mode+"Result.csv", 'w')
    f.write('Dataset,Determinism\n')
    f.close()

    for i in range(200):
        if mode == "Default":
            data = np.random.rand(3, 2)
            pd.DataFrame(data, columns=['Feature1', 'Feature2']).to_csv("Datasets/"+str(i)+".csv", index=False)
        else:
            df = pd.read_csv("Datasets/"+str(i)+".csv")
            data = df.values
        
        deterministic = 1
        labels = []
        for _ in range(500):
            clustering = AffinityPropagation().fit(data)
            if len(labels) == 0:
                labels = clustering.labels_
                continue
            ari = adjusted_rand_score(clustering.labels_, labels)
            if ari != 1:
                deterministic = 0
                break
            labels = clustering.labels_

        f = open(mode+"Result.csv", 'a')
        f.write(f'{i},{deterministic}\n')
        f.close()




def CheckSimilarity():
    default_result_path = 'DefaultResult.csv'
    removed_result_path = 'RemovedResult.csv'

    default_df = pd.read_csv(default_result_path)
    removed_df = pd.read_csv(removed_result_path)

    comparison_df = pd.merge(default_df, removed_df, on='Dataset', suffixes=('_default', '_removed'))

    comparison_df['Different_Determinism'] = comparison_df['Determinism_default'] != comparison_df['Determinism_removed']

    differences = comparison_df[comparison_df['Different_Determinism']]

    print("Datasets with Different Determinism:")
    print(differences[['Dataset', 'Determinism_default', 'Determinism_removed']])



# Run("Default")
Run("Removed")
CheckSimilarity()






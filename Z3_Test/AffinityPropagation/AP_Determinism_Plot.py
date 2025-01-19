from sklearn.cluster import AffinityPropagation
from sklearn.metrics import adjusted_rand_score
from sklearn.manifold import TSNE
import numpy as np
import matplotlib.pyplot as plt


def run_AP_sklearn(X):
    clustering1 = AffinityPropagation(random_state=0).fit(X)
    clustering2 = AffinityPropagation(random_state=2).fit(X)
    l1 = clustering1.labels_
    l2 = clustering2.labels_
    print(l1, l2)
    # for i in range(100):
    #     for j in range(100):
    #         if i == j:
    #             continue
    #         print(i, j)
    #         clustering1 = AffinityPropagation(random_state=i).fit(X)
    #         clustering2 = AffinityPropagation(random_state=j).fit(X)
    #         if adjusted_rand_score(clustering1.labels_, clustering2.labels_) != 1:
    #             print("Random States", i, j)
    #             print(clustering1.labels_, clustering2.labels_)
    #             return

X = [[26843543.5, -0.66128],[-26843548.08666, -1], [-2, -46494386]]
# run_AP_sklearn(X)


X = np.array([[26843543.5, -0.66128], [-26843548.08666, -1], [-2, -46494386]])

tsne = TSNE(n_components=1, random_state=42, perplexity=1, init='pca', learning_rate='auto')
X_embedded_1d = tsne.fit_transform(X)
print(X_embedded_1d)

def plot(X):
    X_R1 = np.array([[-49.046997, 2, -1], [367.94257, 2, -1], [-466.04367, 2, -1],
                              [-49.046997, 1, 0], [367.94257, 1, 0], [-466.04367, 1, 1]])
    X_R2 = np.array([[-49.046997, 2, -1], [367.94257, 2, -1], [-466.04367, 2, -1],
                              [-49.046997, 1, 0], [367.94257, 1, 1], [-466.04367, 1, 2]])


    def plot_data(X, run):
        color_map = {-1: 'gray', 0: 'blue', 1: 'green', 2: 'red'}
        label_names = {-1: "Unassigned", 0: "Cluster 0", 1: "Cluster 1", 2: "Cluster 2"}
        markers = {-1: "o", 0: "v", 1: "^", 2: ">"}
        plt.figure(figsize=(4, 6))
        plotted_labels = set()
        for point in X:
            label = point[2]
            color = color_map.get(label, 'black')
            label_name = label_names.get(label, f"Cluster {label}")
            mark = markers.get(label, 'o')
            
            if label_name not in plotted_labels:
                plt.scatter(point[0], point[1], c=color, s=50, marker=mark, label=label_name)
                plotted_labels.add(label_name)
            else:
                plt.scatter(point[0], point[1], c=color, s=50, marker=mark)

        # plt.xlim([-1, 2])
        plt.ylim([0.5, 2.5])
        plt.xticks(fontsize=14)
        # plt.yticks([])
        plt.yticks([2, 1], ['Iter1', 'Iter2'], fontsize=14)

        # plt.title(title)
        plt.grid(False)
        plt.legend(loc='center right', fontsize=14)
        plt.savefig("/Users/muyeedahmed/Desktop/Gitcode/Trace_ND_Source/Figures/Examples/AP_ND_"+run+".pdf", bbox_inches='tight')

        plt.show()
    
    plot_data(X_R1, '1')
    plot_data(X_R2, '2')
plot(X_embedded_1d)

import json
import networkx as nx
import matplotlib.pyplot as plt

# pycg  --package cluster /Users/muyeedahmed/Desktop/Gitcode/ForkedLibrary/scikit-learn/sklearn/cluster/_affinity_propagation.py -o tmp.json



# Load JSON data from the file
with open('tmp.json', 'r') as file:
    data = json.load(file)

# Create a directed graph
G = nx.DiGraph()

# Add nodes and edges based on JSON data
for node, dependencies in data.items():
    G.add_node(node)
    G.add_edges_from((node, dep) for dep in dependencies)

# Plot the graph
pos = nx.spring_layout(G)
nx.draw(G, pos, with_labels=True, font_size=8, node_size=500, node_color='skyblue', font_color='black', font_weight='bold', arrowsize=10)
plt.show()

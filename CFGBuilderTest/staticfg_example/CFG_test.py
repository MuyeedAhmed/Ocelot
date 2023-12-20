from py2cfg import CFGBuilder

cfg = CFGBuilder().build_from_file('/Users/muyeedahmed/Desktop/Gitcode/ForkedLibrary/scikit-learn/sklearn/cluster/_affinity_propagation.py', '/Users/muyeedahmed/Desktop/Gitcode/ForkedLibrary/scikit-learn/sklearn/cluster/_affinity_propagation.py')

# print(cfg)
# g = cfg.build_visual('exampleCFG', 'pdf', build_own=True)
g = cfg.build_visual('ex', 'svg')


# # Print nodes
# print("Nodes:")
# for node_name, node_label in cfg.graph_attr.nodes.items():
#     print(f"{node_name}: {node_label}")

# # Print edges
# print("\nEdges:")
# for edge_src, edge_dst, edge_attrs in cfg.graph_attr.edges(keys=True):
#     edge_label = edge_attrs.get('label', '')
#     print(f"{edge_src} -> {edge_dst} : {edge_label}")
import xml.etree.ElementTree as ET
import networkx as nx
import matplotlib.pyplot as plt
import re

KEY_titles = ['input', 'call', 'default', 'if', 'for', 'return', 'while', 'try', 'raise']

def parse_svg(svg_file):
    tree = ET.parse(svg_file)
    root = tree.getroot()
    
    g_tags = root.findall('.//{http://www.w3.org/2000/svg}g')
    
    graph = nx.DiGraph()
    
    for index, g_tag in enumerate(g_tags, start=1):
        g_contents = ET.tostring(g_tag, encoding='unicode', method='xml')
        g_class = g_tag.get('class', '')
        title_tag = g_tag.find('.//{http://www.w3.org/2000/svg}title')
        text_tags = g_tag.findall('.//{http://www.w3.org/2000/svg}text')
        
        #Title
        if title_tag is not None and title_tag.text:
            title_content = title_tag.text
        #Text
        text_contents = [text_tag.text for text_tag in text_tags]
        
        if title_content in KEY_titles:
            continue
        
        if 'node' in g_class:
            graph.add_node(title_content, title=title_content, text=text_contents, g_content=g_contents)
    
        elif 'edge' in g_class:
            # Extract source and target nodes from the title content
            edge_match = re.match(r'(\d+)->(\d+)', title_content)
            if edge_match:
                source_node, target_node = map(int, edge_match.groups())
                
                source_candidates = [node for node, data in graph.nodes(data=True) if data['title'] == str(source_node)]
                target_candidates = [node for node, data in graph.nodes(data=True) if data['title'] == str(target_node)]
            
                # Add the edge if matching nodes are found
                if source_candidates and target_candidates:
                    graph.add_edge(source_candidates[0], target_candidates[0], title=title_content, text_contents=text_contents)
                    
                    if "calls" in text_contents:
                    #     print(f"Edge {source_candidates[0]} calls {target_candidates[0]} with text_contents: {text_contents}")
                    #     # Print the text content of the target node
                        print(f"Target Node {target_candidates[0]} text content: {graph.nodes[target_candidates[0]]['text']}")

    # graph_viz(graph)
    return graph


def graph_viz(graph):
    # Visualize the graph
    pos = nx.spring_layout(graph)  # You can use different layout algorithms
    nx.draw(graph, pos, with_labels=True, node_size=700, font_size=8, font_color='black', font_weight='bold')
    node_labels = nx.get_node_attributes(graph, 'title')
    nx.draw_networkx_labels(graph, pos, labels=node_labels)

    edge_labels = nx.get_edge_attributes(graph, 'title')
    nx.draw_networkx_edge_labels(graph, pos, edge_labels=edge_labels)

    # Show the graph
    plt.show()
    
    
if __name__ == "__main__":
    svg_file_path = "qsort_cfg.svg"
    graph = parse_svg(svg_file_path)

    # print("Nodes:")
    # for node, data in graph.nodes(data=True):
    #     print(f"Node {node}: {data}")
    #     print()

    # print("\nEdges:")
    # for source, target, data in graph.edges(data=True):
    #     print(f"Edge {source} -> {target}: {data}")
    print()
    for edge_src, edge_dst, edge_attrs in graph.edges(data=True):
        edge_label = edge_attrs.get('title', '')
        text_contents = edge_attrs.get('text_contents', [])
        if "calls" in text_contents:
            # print(f"Edge {source_candidates[0]} calls {target_candidates[0]} with text_contents: {text_contents}")
            # Print the text content of the target node
            print(f"Target Node {edge_dst} text content: {graph.nodes[edge_dst]['text']}")


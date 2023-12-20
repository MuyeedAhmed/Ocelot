import xml.etree.ElementTree as ET
import networkx as nx
import re
from py2cfg import CFGBuilder
import os

class CFG:
    def __init__(self, FilePath):
        self.CFG = nx.DiGraph()
        self.KEY_titles = ['input', 'call', 'default', 'if', 'for', 'return', 'while', 'try', 'raise']
        self.filename = FilePath
        self.svg_filename = FilePath.split("/")[-1].split(".")[0]
        
    def svg_build(self):
        cfg = CFGBuilder().build_from_file(self.filename, self.filename)
        cfg.build_visual(self.svg_filename, 'svg')
        self.svg_filename = self.svg_filename+".svg"    
        
    def parse_svg(self):
        if not os.path.exists(self.svg_filename):
            return
        tree = ET.parse(self.svg_filename)
        root = tree.getroot()
        
        g_tags = root.findall('.//{http://www.w3.org/2000/svg}g')
                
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
            
            if title_content in self.KEY_titles:
                continue
            
            if 'node' in g_class:
                self.CFG.add_node(title_content, title=title_content, text=text_contents, g_content=g_contents)
        
            elif 'edge' in g_class:
                edge_match = re.match(r'(\d+)->(\d+)', title_content)
                if edge_match:
                    source_node, target_node = map(int, edge_match.groups())
                    
                    source_candidates = [node for node, data in self.CFG.nodes(data=True) if data['title'] == str(source_node)]
                    target_candidates = [node for node, data in self.CFG.nodes(data=True) if data['title'] == str(target_node)]
                
                    if source_candidates and target_candidates:
                        self.CFG.add_edge(source_candidates[0], target_candidates[0], title=title_content, text_contents=text_contents)
                        
                        # if "calls" in text_contents:
                        #     print(f"Edge {source_candidates[0]} calls {target_candidates[0]} with text_contents: {text_contents}")
                        #     print(f"Target Node {target_candidates[0]} text content: {self.CFG.nodes[target_candidates[0]]['text']}")
    
    def get_calls(self):
        for edge_src, edge_dst, edge_attrs in self.CFG.edges(data=True):
            # edge_label = edge_attrs.get('title', '')
            text_contents = edge_attrs.get('text_contents', [])
            if "calls" in text_contents:
                # print(f"Edge {source_candidates[0]} calls {target_candidates[0]} with text_contents: {text_contents}")
                content = self.CFG.nodes[edge_dst]['text'][0]
                line_no = self.search_string_in_file(content)
                print(f"Target Node {edge_dst} text content: {content}, {line_no}")
    
    def search_string_in_file(self, search_string):
        try:
            with open(self.filename, 'r') as file:
                for line_number, line in enumerate(file, start=1):
                    if search_string in line:
                        return line_number
            return -1
    
        except FileNotFoundError:
            return f"File '{self.filename}' not found."
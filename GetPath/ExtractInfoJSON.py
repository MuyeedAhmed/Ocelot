import json
import sys

def extract_issue_details(taint_output_path):
    sink = []
    source = []
    with open(taint_output_path, 'r') as file:
        for line in file:
            try:
                entry = json.loads(line)
                if entry.get("kind") == "issue":
                    issue_data = entry["data"]
                    
                    callable_sink = issue_data["callable"]
                    sink_line = issue_data["line"]
                    sink_start = issue_data["start"]
                    sink_end = issue_data["end"]
                    sink_filepath = issue_data["filename"]

                    sink.append({
                        "callable": callable_sink,
                        "line": sink_line,
                        "start": sink_start,
                        "end": sink_end,
                        "filepath": sink_filepath
                    })

                    if "traces" in issue_data:
                        for trace in issue_data["traces"]:
                            if trace["name"] == "forward":
                                if "call" in trace["roots"][0]:
                                    source_info = trace["roots"][0]["call"]
                                    callable_source = source_info["resolves_to"][0]
                                    source_filepath = source_info["position"]["filename"]
                                    source_line = source_info["position"]["line"]
                                    source_line_start = source_info["position"]["start"]
                                    source_line_end = source_info["position"]["end"]
                                elif "origin" in trace["roots"][0]:
                                    source_info = trace["roots"][0]["origin"]
                                    callable_source = callable_sink
                                    source_filepath = source_info["filename"]
                                    source_line = source_info["line"]
                                    source_line_start = source_info["start"]
                                    source_line_end = source_info["end"]
                                else:
                                    print("Error in trace ExtractInfoJson.py")
                                
                                

                    source.append({
                        "callable": callable_source,
                        "line": source_line,
                        "start": source_line_start,
                        "end": source_line_end,
                        "filepath": source_filepath
                    })          
                                
                    # tito_positions = issue_data.get("tito_positions", []) 
                    
                    # source_line = None
                    # if "traces" in issue_data:
                    #     for trace in issue_data["traces"]:
                    #         for root in trace.get("roots", []):
                    #             if "tito_positions" in root:
                    #                 tito_positions = root["tito_positions"]
                    #             if "origin" in root:
                    #                 source_line = root["origin"]["line"]
                    #                 break
                    #         if source_line:
                    #             break

                    
                    break 
            except json.JSONDecodeError as e:
                print(f"Error decoding JSON: {e}")
                continue

    return source, sink


def extract_model_details(file_path, callable):
    results = []
    with open(file_path, 'r') as file:
        for line in file:
            try:
                entry = json.loads(line)
                if "data" not in entry:
                    continue
                if entry.get("kind") == "model":
                    data = entry["data"]
                    callable_info = data["callable"]
                    if callable_info == callable:
                        titos = data['tito']
                        for tito in titos:
                            port = tito['port']
                            tito_positions = tito["tito_positions"]
                            for tito_pos in tito_positions:
                                line = tito_pos["line"]
                                start = tito_pos["start"]
                                end = tito_pos["end"]


                    
                    sink_line = data["line"]
                    
                    
                    tito_positions = issue_data.get("tito_positions", []) 
                    
                    source_line = None
                    if "traces" in issue_data:
                        for trace in issue_data["traces"]:
                            for root in trace.get("roots", []):
                                if "tito_positions" in root:
                                    tito_positions = root["tito_positions"] 
                                if "origin" in root:
                                    source_line = root["origin"]["line"]
                                    break
                            if source_line:
                                break

                    results.append({
                        "callable": callable_info,
                        "sink_line": sink_line,
                        "source_line": source_line,
                        "tito_positions": tito_positions
                    })
                    break 
            except json.JSONDecodeError as e:
                print(f"Error decoding JSON: {e}")
                continue

    return results


def GetTitoLines(taint_output_path, callable):
    # sink = []
    # source = []
    tito_lines = []
    with open(taint_output_path, 'r') as file:
        for line in file:
            try:
                entry = json.loads(line)
                # print(entry)
                if "data" not in entry:
                    continue
                if entry.get("kind") == "issue":
                    data = entry["data"]
                    callable_info = data["callable"]
                    if callable_info != callable:
                        continue
                    if "traces" in data:
                        for trace in data["traces"]:
                            if trace["name"] == "forward":
                                if "tito_positions" in trace["roots"][0]:
                                    tito_positions = trace["roots"][0]["tito_positions"]
                                    
                                    for tito_position in tito_positions:
                                        # print("line")
                                        line = tito_position["line"]
                                        tito_lines.append(line)
                                    # print(tito_lines)
                                    # return tito_lines
                    break
                elif  entry.get("kind") == "model":
                    data = entry["data"]
                    callable_info = data["callable"]
                    if callable_info == callable:
                        titos = data['tito']
                        
                        for tito in titos:
                            port = tito['port']
                            taint = tito['taint']
                            if "tito_positions" not in taint[0]:
                                continue
                            tito_positions = taint[0]["tito_positions"]
                            for tito_pos in tito_positions:
                                line = tito_pos["line"]
                                tito_lines.append(line)
                        """ Source titos"""
                        if "sources" not in data:
                            continue
                        sources = data['sources']
                        for source in sources:
                            if "taint" not in source:
                                continue

                            taint = source["taint"][0]
                            if "tito_positions" not in taint:
                                continue
                            tito_positions = taint["tito_positions"]
                            for tito_pos in tito_positions:
                                line = tito_pos["line"]
                                tito_lines.append(line)

                        """ Sink titos"""
                        if 'sinks' in data:
                            sinks = data['sinks']
                            for sink in sinks:
                                if "taint" not in sink:
                                    continue
                                taint = sink["taint"][0]
                                if "tito_positions" not in taint:
                                    continue
                                tito_positions = taint["tito_positions"]
                                for tito_pos in tito_positions:
                                    line = tito_pos["line"]
                                    tito_lines.append(line)
                        break 
            except json.JSONDecodeError as e:
                print(f"Error decoding JSON: {e}")
                continue
    return sorted(set(tito_lines))
    # return source, sink

# taint_output_path = "/Users/muyeedahmed/Desktop/Gitcode/Sklearn_pysa/scikit-learn/pysa-runs/taint-output.json"
# callable = "sklearn.cluster._kmeans.KMeans.fit"

# extract_function_calls(taint_output_path, callable)

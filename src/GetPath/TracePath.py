import sys
import os
import json
import argparse
from collections import defaultdict

def load_pysa_output(json_path):
    issues = []
    models = {}
    
    try:
        with open(json_path, 'r') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    obj = json.loads(line)
                    if obj.get("kind") == "issue":
                        issues.append(obj.get("data"))
                    elif obj.get("kind") == "model":
                        data = obj.get("data")
                        models[data.get("callable")] = data
                except json.JSONDecodeError:
                    pass
    except Exception:
        pass
        
    if not issues and not models:
        try:
            with open(json_path, 'r') as f:
                data = json.load(f)
            def process_obj(obj):
                if isinstance(obj, dict):
                    if obj.get("kind") == "issue":
                        issues.append(obj.get("data"))
                    elif obj.get("kind") == "model":
                        d = obj.get("data")
                        models[d.get("callable")] = d
            if isinstance(data, list):
                for item in data:
                    process_obj(item)
            elif isinstance(data, dict):
                process_obj(data)
        except Exception:
            pass
            
    return issues, models

def trace_callable(callable_name, port, models, visited=None):
    if visited is None:
        visited = set()
    if callable_name in visited:
        return []
    visited.add(callable_name)
    
    model = models.get(callable_name)
    if not model:
        return []
        
    steps = []
    for source in model.get("sources", []):
        if source.get("port") == port:
            for taint in source.get("taint", []):
                if "origin" in taint:
                    steps.append({
                        "type": "origin",
                        "callable": callable_name,
                        "filename": taint["origin"]["filename"],
                        "line": taint["origin"]["line"],
                        "start": taint["origin"]["start"],
                        "end": taint["origin"]["end"]
                    })
                elif "call" in taint:
                    call_info = taint["call"]
                    steps.append({
                        "type": "call",
                        "callable": callable_name,
                        "filename": call_info["position"]["filename"],
                        "line": call_info["position"]["line"],
                        "start": call_info["position"]["start"],
                        "end": call_info["position"]["end"],
                        "resolves_to": call_info.get("resolves_to", []),
                        "port": call_info.get("port")
                    })
                    for res in call_info.get("resolves_to", []):
                        steps.extend(trace_callable(res, call_info["port"], models, visited.copy()))
                        
                for tito in taint.get("tito_positions", []):
                    steps.append({
                        "type": "tito",
                        "callable": callable_name,
                        "filename": model.get("filename") or (taint.get("origin", {}).get("filename")),
                        "line": tito["line"],
                        "start": tito["start"],
                        "end": tito["end"]
                    })
    return steps

def trace_issue(issue, models):
    path = []
    
    forward_trace = next((t for t in issue.get("traces", []) if t.get("name") == "forward"), None)
    if forward_trace:
        for root in forward_trace.get("roots", []):
            if "origin" in root:
                orig = root["origin"]
                path.append({
                    "type": "origin",
                    "filename": orig["filename"],
                    "line": orig["line"],
                    "start": orig["start"],
                    "end": orig["end"],
                    "callable": issue.get("callable")
                })
            elif "call" in root:
                call_info = root["call"]
                pos = call_info["position"]
                path.append({
                    "type": "call",
                    "filename": pos["filename"],
                    "line": pos["line"],
                    "start": pos["start"],
                    "end": pos["end"],
                    "callable": issue.get("callable"),
                    "resolves_to": call_info.get("resolves_to", []),
                    "port": call_info.get("port")
                })
                for res in call_info.get("resolves_to", []):
                    path.extend(trace_callable(res, call_info["port"], models))
            
            for tito in root.get("tito_positions", []):
                filename = issue.get("filename")
                if "origin" in root:
                    filename = root["origin"]["filename"]
                elif "call" in root:
                    filename = root["call"]["position"]["filename"]
                
                path.append({
                    "type": "tito",
                    "filename": filename,
                    "line": tito["line"],
                    "start": tito["start"],
                    "end": tito["end"],
                    "callable": issue.get("callable")
                })
                
    backward_trace = next((t for t in issue.get("traces", []) if t.get("name") == "backward"), None)
    if backward_trace:
        for root in backward_trace.get("roots", []):
            if "origin" in root:
                orig = root["origin"]
                path.append({
                    "type": "sink",
                    "filename": orig["filename"],
                    "line": orig["line"],
                    "start": orig["start"],
                    "end": orig["end"],
                    "callable": issue.get("callable")
                })
            elif "call" in root:
                call_info = root["call"]
                pos = call_info["position"]
                path.append({
                    "type": "sink",
                    "filename": pos["filename"],
                    "line": pos["line"],
                    "start": pos["start"],
                    "end": pos["end"],
                    "callable": issue.get("callable")
                })
    else:
        path.append({
            "type": "sink",
            "filename": issue.get("filename"),
            "line": issue.get("line"),
            "start": issue.get("start"),
            "end": issue.get("end"),
            "callable": issue.get("callable")
        })
        
    return path

def get_line_content(project_root, filename, line_no, start_col=None, end_col=None):
    path = os.path.join(project_root, filename) if project_root else filename
    if not os.path.exists(path):
        if os.path.exists(filename):
            path = filename
        else:
            return None, None
    try:
        with open(path, 'r', encoding='utf-8', errors='ignore') as f:
            lines = f.readlines()
            if 0 < line_no <= len(lines):
                line = lines[line_no - 1]
                substring = None
                if start_col is not None and end_col is not None:
                    substring = line[start_col:end_col].strip()
                return line.strip(), substring
    except Exception:
        pass
    return None, None

def print_path(path, project_root):
    print("=" * 80)
    print("Taint Path Trace")
    print("=" * 80)
    for idx, step in enumerate(path):
        step_type = step["type"].upper()
        filename = step["filename"]
        line = step["line"]
        start = step["start"]
        end = step["end"]
        
        line_content, var_str = get_line_content(project_root, filename, line, start, end)
        
        info = f"[{step_type}] {filename}:{line}"
        if var_str:
            info += f" -> (Variable/Expr: {var_str})"
        print(info)
        if line_content:
            print(f"  Code: {line_content}")
        print("-" * 80)

def annotate_files(path_steps, project_root):
    grouped = defaultdict(list)
    for step in path_steps:
        filename = step["filename"]
        path = os.path.join(project_root, filename) if project_root else filename
        if os.path.exists(path):
            grouped[os.path.abspath(path)].append(step)
        elif os.path.exists(filename):
            grouped[os.path.abspath(filename)].append(step)
            
    for path, steps in grouped.items():
        with open(path, 'r', encoding='utf-8', errors='ignore') as f:
            lines = f.readlines()
            
        steps_by_line = defaultdict(list)
        for step in steps:
            steps_by_line[step["line"]].append(step)
            
        new_lines = []
        for idx, line in enumerate(lines):
            line_no = idx + 1
            if line_no in steps_by_line:
                line_steps = steps_by_line[line_no]
                annotations = []
                for s in line_steps:
                    start, end = s["start"], s["end"]
                    var_str = line[start:end].strip()
                    annotations.append(f"[{s['type']}] {var_str}")
                
                comment = " # ndtrace: " + ", ".join(annotations)
                new_line = line.rstrip('\n') + comment + '\n'
                new_lines.append(new_line)
            else:
                new_lines.append(line)
                
        dir_name, file_name = os.path.split(path)
        base, ext = os.path.splitext(file_name)
        new_path = os.path.join(dir_name, f"{base}_ndtrace{ext}")
        with open(new_path, 'w', encoding='utf-8') as f:
            f.writelines(new_lines)
        print(f"Annotated file written to: {new_path}")

def main():
    parser = argparse.ArgumentParser(description="Trace PySA taint path from source to sink")
    parser.add_argument("--taint-output", required=True, nargs="+", help="Path to one or more taint-output JSON files")
    parser.add_argument("--project-root", help="Path to project root directory")
    parser.add_argument("--annotate", action="store_true", help="Generate annotated _ndtrace.py source files")
    
    args = parser.parse_args()
    
    issues = []
    models = {}
    for path in args.taint_output:
        if not os.path.exists(path):
            print(f"Error: taint-output file not found at {path}")
            sys.exit(1)
        file_issues, file_models = load_pysa_output(path)
        issues.extend(file_issues)
        models.update(file_models)
        
    if not issues:
        print("No issues found in the taint output.")
        sys.exit(0)
        
    print(f"Found {len(issues)} issue(s) and {len(models)} model(s).")
    
    for idx, issue in enumerate(issues):
        print(f"\nIssue #{idx + 1}: {issue.get('message')}")
        path = trace_issue(issue, models)
        print_path(path, args.project_root)
        if args.annotate:
            annotate_files(path, args.project_root)

if __name__ == "__main__":
    main()

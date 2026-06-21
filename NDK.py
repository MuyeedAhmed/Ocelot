#!/usr/bin/env python3
import sys
import os
import shutil
import json
import subprocess
import argparse
from collections import defaultdict

def run_cmd(cmd, cwd=None, python_path=None):
    env = os.environ.copy()
    if python_path:
        # Add target project directory and Checker root to PYTHONPATH
        checker_root = os.path.dirname(os.path.abspath(__file__))
        env["PYTHONPATH"] = os.path.pathsep.join(filter(None, [
            os.path.abspath(python_path),
            checker_root,
            env.get("PYTHONPATH", "")
        ]))
    subprocess.run(cmd, cwd=cwd, env=env, check=True)

def setup_pysa_models(project_dir):
    pyre_config_path = os.path.join(project_dir, ".pyre_configuration")
    pyre_config_data = {
        "source_directories": [
            "."
        ],
        "taint_models_path": [
            "taint_models"
        ]
    }
    with open(pyre_config_path, 'w') as f:
        json.dump(pyre_config_data, f, indent=2)
        
    models_dir = os.path.join(project_dir, "taint_models")
    os.makedirs(models_dir, exist_ok=True)
    
    config_path = os.path.join(models_dir, "taint.config")
    config_data = {
        "sources": [
            { "name": "UserControlled" }
        ],
        "sinks": [
            { "name": "ShellExecution" }
        ],
        "rules": [
            {
                "name": "UserControlled to ShellExecution",
                "code": 5000,
                "sources": [ "UserControlled" ],
                "sinks": [ "ShellExecution" ],
                "message_format": "Data from [UserControlled] source(s) may reach [ShellExecution] sink(s)"
            }
        ]
    }
    with open(config_path, 'w') as f:
        json.dump(config_data, f, indent=2)
        
    models_pysa_path = os.path.join(models_dir, "models.pysa")
    models_pysa_content = "def input(prompt = ..., /) -> TaintSource[UserControlled]: ...\n"
    with open(models_pysa_path, 'w') as f:
        f.write(models_pysa_content)
        
    sinks_path = os.path.join(models_dir, "sinks.pysa")
    sinks_content = "def subprocess.getoutput(cmd: TaintSink[ShellExecution]): ...\n"
    with open(sinks_path, 'w') as f:
        f.write(sinks_content)

def load_pysa_output(json_path):
    issues = []
    models = {}
    if not os.path.exists(json_path):
        return issues, models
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
                        "filename": taint["origin"].get("filename") or model.get("filename") or "*",
                        "line": taint["origin"]["line"],
                        "start": taint["origin"]["start"],
                        "end": taint["origin"]["end"]
                    })
                elif "call" in taint:
                    call_info = taint["call"]
                    steps.append({
                        "type": "call",
                        "callable": callable_name,
                        "filename": call_info["position"].get("filename") or model.get("filename") or "*",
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
                        "filename": model.get("filename") or (taint.get("origin", {}).get("filename")) or "*",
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
                    "filename": orig.get("filename") or issue.get("filename") or "*",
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
                    "filename": pos.get("filename") or issue.get("filename") or "*",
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
                    filename = root["origin"].get("filename") or issue.get("filename")
                elif "call" in root:
                    filename = root["call"]["position"].get("filename") or issue.get("filename")
                path.append({
                    "type": "tito",
                    "filename": filename or "*",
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
                    "filename": orig.get("filename") or issue.get("filename") or "*",
                    "line": orig["line"],
                    "start": orig["start"],
                    "end": orig["end"],
                    "callable": issue.get("callable")
                })
    else:
        path.append({
            "type": "sink",
            "filename": issue.get("filename") or "*",
            "line": issue.get("line"),
            "start": issue.get("start"),
            "end": issue.get("end"),
            "callable": issue.get("callable")
        })
    return path

def extract_kernel(path_steps, project_root, output_dir):
    os.makedirs(output_dir, exist_ok=True)
    grouped = defaultdict(list)
    for step in path_steps:
        filename = step["filename"]
        path = os.path.join(project_root, filename) if project_root else filename
        if os.path.exists(path):
            grouped[os.path.abspath(path)].append(step)
            
    for path, steps in grouped.items():
        original_backup = path[:-3] + "_Original.py"
        
        # Read instrumented file to resolve variable strings
        with open(path, 'r', encoding='utf-8', errors='ignore') as f:
            inst_lines = f.readlines()
            
        if os.path.exists(original_backup):
            with open(original_backup, 'r', encoding='utf-8', errors='ignore') as f:
                lines = f.readlines()
                
            # Construct mapping from instrumented lines to original lines
            mapping = {}
            orig_line_no = 0
            for idx, line in enumerate(inst_lines):
                line_no = idx + 1
                if line_no <= 45:
                    mapping[line_no] = None
                elif "#Taint" in line:
                    mapping[line_no] = None
                else:
                    orig_line_no += 1
                    mapping[line_no] = orig_line_no
        else:
            lines = inst_lines
            mapping = {i+1: i+1 for i in range(len(lines))}
            
        steps_by_orig_line = defaultdict(list)
        for step in steps:
            line_no = step["line"]
            if line_no not in mapping:
                continue
            orig_line = mapping[line_no]
            if orig_line is None:
                # Find nearest preceding original line
                for l in range(line_no - 1, 0, -1):
                    if l in mapping and mapping[l] is not None:
                        orig_line = mapping[l]
                        break
            if orig_line is not None:
                # Extract variable string from the instrumented line
                inst_line = inst_lines[line_no - 1]
                start, end = step["start"], step["end"]
                var_str = inst_line[start:end].strip()
                
                # Clean up _add_taint wrapper calls
                if var_str.startswith("_add_taint("):
                    content = var_str[len("_add_taint("):]
                    if content.endswith(")"):
                        content = content[:-1]
                    parts = content.split(",")
                    var_str = parts[0].strip()
                    
                steps_by_orig_line[orig_line].append((step["type"], var_str))
                
        new_lines = []
        for idx, line in enumerate(lines):
            line_no = idx + 1
            if line_no in steps_by_orig_line:
                line_steps = steps_by_orig_line[line_no]
                annotations = []
                # Deduplicate same annotations on the same line
                seen = set()
                for stype, var_str in line_steps:
                    key = (stype, var_str)
                    if key not in seen:
                        seen.add(key)
                        annotations.append(f"[{stype}] {var_str}")
                comment = " # ndtrace: " + ", ".join(annotations)
                new_lines.append(line.rstrip('\n') + comment + '\n')
            else:
                new_lines.append(line)
                
        _, file_name = os.path.split(path)
        base, ext = os.path.splitext(file_name)
        new_path = os.path.join(output_dir, f"{base}_ndtrace{ext}")
        with open(new_path, 'w', encoding='utf-8') as f:
            f.writelines(new_lines)
        print(f"[+] Kernel file written to: {new_path}")


def main():
    parser = argparse.ArgumentParser(description="End-to-end Nondeterminism and Taint Propagation Runner")
    parser.add_argument("--target", required=True, help="Dotted name of function/method to analyze")
    parser.add_argument("--project-dir", required=True, help="Directory containing the target project code")
    parser.add_argument("--test-arg", help="Custom argument passed to RunAlgo_Test.py (if using test script instead of RunAlgo.py)")
    
    args = parser.parse_args()
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    src_dir = os.path.join(script_dir, "src")
    
    modify_runs_path = os.path.join(src_dir, "ModifyBetweenRuns.py")
    run_algo_path = os.path.join(src_dir, "RunAlgo.py")
    test_algo_path = os.path.join(src_dir, "TaintAdd", "RunAlgo_Test.py")
    inject_taint_path = os.path.join(src_dir, "TaintAdd", "InjectTaint.py")
    
    try:
        sys.path.insert(0, src_dir)
        from GetLibraryPath import ResolveSourcePath
        sys.path.pop(0)
        # Ensure target's path is resolved relative to args.project_dir
        sys.path.insert(0, os.path.abspath(args.project_dir))
        libFile = ResolveSourcePath(args.target)
        sys.path.pop(0)
    except Exception as e:
        print(f"[-] Error resolving target: {e}")
        sys.exit(1)
        
    original_backup = libFile[:-3] + "_Original.py"
    if os.path.exists(original_backup):
        print("[*] Found dirty state from previous failed run. Restoring original file...")
        if os.path.exists(libFile):
            os.remove(libFile)
        os.rename(original_backup, libFile)
        
    print("[*] Phase 1: Running Nondeterminism Detection...")
    run_cmd([sys.executable, modify_runs_path, args.target, "R1"], python_path=args.project_dir)
    if args.test_arg:
        run_cmd([sys.executable, test_algo_path, args.test_arg], python_path=args.project_dir)
    else:
        run_cmd([sys.executable, run_algo_path, args.target], python_path=args.project_dir)
        
    run_cmd([sys.executable, modify_runs_path, args.target, "R2"], python_path=args.project_dir)
    if args.test_arg:
        run_cmd([sys.executable, test_algo_path, args.test_arg], python_path=args.project_dir)
    else:
        run_cmd([sys.executable, run_algo_path, args.target], python_path=args.project_dir)
        
    run_cmd([sys.executable, modify_runs_path, args.target, "Reset"], python_path=args.project_dir)
    print("[+] Nondeterminism trace generated in TraceOutput/.")
    
    print("[*] Phase 2: Injecting Taints...")
    run_cmd([sys.executable, inject_taint_path, args.target, "Taint"], python_path=args.project_dir)
    print("[+] Taints injected successfully.")
    
    print("[*] Phase 3: Setup PySA and running Static Analysis...")
    setup_pysa_models(args.project_dir)
    pysa_out_dir = os.path.join(args.project_dir, ".pyre", "pysa-runs")
    os.makedirs(pysa_out_dir, exist_ok=True)
    pysa_out_path = os.path.join(pysa_out_dir, "taint-output.json")
    try:
        run_cmd(["pyre", "analyze", "--no-verify", "--save-results-to", ".pyre/pysa-runs"], cwd=args.project_dir)
    except subprocess.CalledProcessError as e:
        print(f"[-] PySA analysis returned warning/non-zero code: {e}")
                
    if not os.path.exists(pysa_out_path) or os.path.getsize(pysa_out_path) == 0:
        print(f"[-] Error: PySA output not found or empty at {pysa_out_path}")
        sys.exit(1)
        
    print("[*] Phase 4: Tracing Taint Paths...")
    issues, models = load_pysa_output(pysa_out_path)
    if not issues:
        print("[-] No propagation paths found.")
        run_cmd([sys.executable, inject_taint_path, args.target, "Reset"], python_path=args.project_dir)
        sys.exit(0)
        
    all_steps = []
    for issue in issues:
        steps = trace_issue(issue, models)
        all_steps.extend(steps)
        
    print("[*] Phase 5: Extracting Sliced Kernel...")
    kernel_dir = os.path.join(script_dir, "KernelOutput")
    extract_kernel(all_steps, args.project_dir, kernel_dir)
    
    print("[*] Cleaning up taint instrumentation...")
    run_cmd([sys.executable, inject_taint_path, args.target, "Reset"], python_path=args.project_dir)
    
    print("[+] Execution completed successfully.")

if __name__ == "__main__":
    main()

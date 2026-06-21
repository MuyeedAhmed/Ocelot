#!/usr/bin/env python3
import sys
import os
import subprocess
import argparse

def main():
    parser = argparse.ArgumentParser(description="Variable Determinism Checker CLI Tool")
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    detect_parser = subparsers.add_parser("detect", help="Detect nondeterminism in library functions")
    detect_parser.add_argument("dotted_name", help="Dotted name of library function (e.g., numpy.bartlett)")
    
    taint_parser = subparsers.add_parser("taint", help="Inject/Remove taint tracking comments")
    taint_parser.add_argument("target", help="Dotted name or file path of library function")
    taint_parser.add_argument("action", choices=["Taint", "Reset"], help="Taint or Reset action")
    
    trace_parser = subparsers.add_parser("trace", help="Trace taint paths from PySA JSON outputs")
    trace_parser.add_argument("--taint-output", required=True, nargs="+", help="Path to one or more taint-output JSON files")
    trace_parser.add_argument("--project-root", help="Path to project root directory")
    trace_parser.add_argument("--annotate", action="store_true", help="Generate annotated _ndtrace.py source files")
    
    args = parser.parse_known_args()[0]
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    if args.command == "detect":
        modify_runs_path = os.path.join(script_dir, "ModifyBetweenRuns.py")
        run_algo_path = os.path.join(script_dir, "RunAlgo.py")
        
        subprocess.run([sys.executable, modify_runs_path, args.dotted_name, "R1"], check=True)
        subprocess.run([sys.executable, run_algo_path, args.dotted_name], check=True)
        subprocess.run([sys.executable, modify_runs_path, args.dotted_name, "R2"], check=True)
        subprocess.run([sys.executable, run_algo_path, args.dotted_name], check=True)
        subprocess.run([sys.executable, modify_runs_path, args.dotted_name, "Reset"], check=True)
        
    elif args.command == "taint":
        main_taint_path = os.path.join(script_dir, "TaintAdd", "InjectTaint.py")
        subprocess.run([sys.executable, main_taint_path, args.target, args.action], check=True)
        
    elif args.command == "trace":
        get_path_path = os.path.join(script_dir, "GetPath", "TracePath.py")
        cmd = [sys.executable, get_path_path, "--taint-output"] + args.taint_output
        if args.project_root:
            cmd += ["--project-root", args.project_root]
        if args.annotate:
            cmd += ["--annotate"]
        subprocess.run(cmd, check=True)

if __name__ == "__main__":
    main()

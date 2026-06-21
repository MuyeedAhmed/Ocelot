import sys
import os
import pandas as pd

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from ImportedModules import ImportedModules
from AddTaint import AddTaint
from GetLibraryPath import ResolveSourcePath

def AddTaintToAllFiles(libFile, trace_file):
    im = ImportedModules(FilePath=libFile)
    imported_modules = im.getImportedMethods()
    
    mlf = AddTaint(FilePath=libFile, ndTrace=trace_file)
    mlf.fit()
    
    if len(imported_modules) > 0:
        imported_modules = pd.DataFrame(imported_modules)
        imported_modules_path = list(set(imported_modules["Path"].to_numpy()))
        if "" in imported_modules_path:
            imported_modules_path.remove("")
        for p in imported_modules_path:
            if p and os.path.exists(p):
                mlf = AddTaint(FilePath=p, ndTrace=trace_file)
                mlf.fit()

def Reset(libFile):
    mlf = AddTaint(FilePath=libFile)
    mlf.reset()
        
    im = ImportedModules(FilePath=libFile)
    imported_modules = im.getImportedMethods()
    if len(imported_modules) == 0:
        return
    imported_modules = pd.DataFrame(imported_modules)
    imported_modules_path = imported_modules["Path"].to_numpy().tolist()
    imported_modules_path = [s.replace("_Original", "") for s in imported_modules_path]
    imported_modules_path = list(set(imported_modules_path))
    if "" in imported_modules_path:
        imported_modules_path.remove("")
    
    for p in imported_modules_path:
        if p and os.path.exists(p[:-3] + "_Original.py"):
            mlf = AddTaint(FilePath=p)
            mlf.reset()

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python3 InjectTaint.py <dotted_name_or_file_path> <Taint/Reset>")
        sys.exit(1)
        
    target = sys.argv[1]
    action = sys.argv[2]
    
    if os.path.exists(target):
        libFile = os.path.abspath(target)
        basename = os.path.basename(libFile).replace(".py", "")
        trace_file = f"TraceOutput/Trace_{basename}.csv"
        if os.path.exists("TraceOutput"):
            for f in os.listdir("TraceOutput"):
                if basename in f and f.endswith(".csv"):
                    trace_file = os.path.join("TraceOutput", f)
                    break
    else:
        try:
            libFile = ResolveSourcePath(target)
            trace_file = f"TraceOutput/Trace_{target}.csv"
        except Exception as e:
            print(f"Error resolving target '{target}': {e}")
            sys.exit(1)
            
    if action == "Taint":
        AddTaintToAllFiles(libFile, trace_file)
        print(f"Successfully added taint instrumentation to {libFile}")
    elif action == "Reset":
        Reset(libFile)
        print(f"Successfully reset taint instrumentation for {libFile}")
    else:
        print(f"Unknown action: {action}")
        sys.exit(1)

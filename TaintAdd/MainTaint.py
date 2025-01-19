import sys
import os
import pandas as pd


from ImportedModules import ImportedModules
from AddTaint import AddTaint



def AddTaintToAllFiles(libFile):
    im = ImportedModules(FilePath=libFile)
    imported_modules = im.getImportedMethods()
    
    NDTraceFilePath = "../TraceND/TraceOutput/Trace_"+libFile.split("/")[-1].split(".")[0]+".csv"

    if len(imported_modules) == 0:
        mlf = AddTaint(FilePath=libFile, ndTrace=NDTraceFilePath)
        mlf.fit()
        return
    imported_modules = pd.DataFrame(imported_modules)
    imported_modules_path = list(set(imported_modules["Path"].to_numpy()))
    imported_modules_path.remove("")
    
    mlf = AddTaint(FilePath=libFile, ndTrace=NDTraceFilePath)
    mlf.fit()
    
    for p in imported_modules_path:
        # try:
        mlf = AddTaint(FilePath=p, ndTrace=NDTraceFilePath)
        mlf.fit()
        # except:
        #     print("Error in", p)
        
    
    
def Reset(libFile):
    mlf = AddTaint(FilePath=libFile)
    mlf.reset()
        
    im = ImportedModules(FilePath=libFile)
    imported_modules = im.getImportedMethods()
    if len(imported_modules) == 0:
        return
    imported_modules = pd.DataFrame(imported_modules)
    imported_modules_path = imported_modules["Path"].to_numpy().tolist()
    imported_modules_path = [s.replace("_Original","") for s in imported_modules_path]
    imported_modules_path = list(set(imported_modules_path))
    imported_modules_path.remove("")
    
    for p in imported_modules_path:
        # try:
        mlf = AddTaint(FilePath=p)
        mlf.reset()
        # except:
        #     print("Error in", p)


if __name__ == "__main__":
    libFile = ""
    args = sys.argv
    if os.path.exists(args[1]):
        libFile = args[1]
    else:
        if args[1] == "AP":
            libFile = "/Users/muyeedahmed/Desktop/Gitcode/Sklearn_pysa/scikit-learn/sklearn/cluster/_affinity_propagation.py"
        elif args[1] == "SC":
            libFile = "/Users/muyeedahmed/Desktop/Gitcode/Sklearn_pysa/scikit-learn/sklearn/cluster/_spectral.py"
        elif args[1] == "KM":
            libFile = "/Users/muyeedahmed/Desktop/Gitcode/Sklearn_pysa/scikit-learn/sklearn/cluster/_kmeans.py"
        elif args[1] == "GM":
            libFile = "/Users/muyeedahmed/Desktop/Gitcode/Sklearn_pysa/scikit-learn/sklearn/mixture/_base.py"
        elif args[1] == "IF":
            libFile = "/Users/muyeedahmed/Desktop/Gitcode/Sklearn_pysa/scikit-learn/sklearn/ensemble/_iforest.py"
        elif args[1] == "test":
            libFile = "/Users/muyeedahmed/Desktop/Gitcode/Trace_ND_Source/Script_Test/File.py"
        
    if libFile == "":
        print("Invalid source code directory")
        sys.exit()
        
    if args[2] == "Taint":
        AddTaintToAllFiles(libFile)
    elif args[2] == "Reset":
        Reset(libFile)
    
        
    
    
    





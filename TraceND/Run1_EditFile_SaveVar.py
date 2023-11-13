import sys
import os
import subprocess


from ImportedModules import ImportedModules
from ModifyLibraryFile import ModifyLibraryFile



if __name__ == "__main__":
    args = sys.argv
    if os.path.exists(args[1]):
        libFile = args[1]
    else:
        if args[0] == "AP":
            libFile = "/Users/muyeedahmed/Desktop/Gitcode/ForkedLibrary/scikit-learn/sklearn/cluster/_affinity_propagation.py"
        elif args[0] == "SC":
            libFile = "/Users/muyeedahmed/Desktop/Gitcode/ForkedLibrary/scikit-learn/sklearn/cluster/_spectral.py"

    im = ImportedModules(FilePath=libFile)
    imported_modules = im.getImportedMethods()
    
    mlf = ModifyLibraryFile(FilePath=libFile)
    mlf.CreateNewFileWithDecorator()
    
        
    
    
    





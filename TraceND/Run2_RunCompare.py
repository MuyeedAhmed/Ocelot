import sys
import os
import subprocess


from ImportedModules import ImportedModules
from ModifyLibraryFile import ModifyLibraryFile

def editFileForRun2(file):
    newFilePath = file[:-3]+'New.py'

    file1 = open(file, 'r')
    Lines = file1.readlines()
    
    newFile = open(newFilePath, 'w')

    for line in Lines:
        line = line.replace('#<SecondRun>', '')
        if '#<FirstRun>' not in line:
            newFile.write(line)
    os.remove(file)
    os.rename(newFilePath, file)

if __name__ == "__main__":
    args = sys.argv
    if os.path.exists(args[1]):
        libFile = args[1]
    else:
        if args[0] == "AP":
            libFile = "/Users/muyeedahmed/Desktop/Gitcode/ForkedLibrary/scikit-learn/sklearn/cluster/_affinity_propagation.py"
        elif args[0] == "SC":
            libFile = "/Users/muyeedahmed/Desktop/Gitcode/ForkedLibrary/scikit-learn/sklearn/cluster/_spectral.py"
    
    editFileForRun2(libFile)
    
    
    





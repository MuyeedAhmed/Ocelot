import ast
import re
from itertools import islice
import linecache
import os
import fnmatch


# testFile = '/Users/muyeedahmed/Desktop/Gitcode/ForkedLibrary/scikit-learn/sklearn/cluster/_spectral.py'
testFile = 'TestScript/File.py'

# from ImportedModules import ImportedModules

# IMod = ImportedModules(testFile)

# imported_modules = IMod.getImportedMethods()

# for im in imported_modules:
#     print(im)

from AddTrace import ModifyLibraryFile

MLF = ModifyLibraryFile(testFile)

MLF.CreateNewFileWithDecorator()



# with open(testFile, "r") as file:
#     script = file.read()

# # with open(file_path, 'r') as file:
# #         # Using islice to efficiently read the nth line
# #         from itertools import islice
# #         nth_line = next(islice(file, n-1, n), None)

# def getImportedMethodNames(code):
#     tree = ast.parse(code)
#     imported_modules_3rd = set()
#     imported_methods_pkg = []
    
    
#     for node in ast.walk(tree):
#         if isinstance(node, ast.Import):
#             for name in node.names:
#                 imported_modules_3rd.add(name.name)
#         elif isinstance(node, ast.ImportFrom):
#             lineNumber = node.lineno
#             line = linecache.getline(testFile, lineNumber).strip()            
            
#             for name in node.names:
#                 if node.module:
#                     module_path = findImportPath(line, name.name)
#                     row = {"LineNo": lineNumber, "Line": line, "LineNo": lineNumber, 
#                            "ModuleName": node.module, "MethodName": name.name, "Path": module_path}                    
#                     imported_methods_pkg.append(row)
#                 else:
#                     imported_modules_3rd.add(name.name)
                
#     # print(imported_methods_pkg) 
#     return imported_modules_3rd
     
# im = getImportedMethodNames(script)

# def findImportPath(s, imported_classOrMethod_name):
#     moduleStr = s.split('import')[0].split('from')[1].replace(" ", "")
#     items = moduleStr.split('.')
#     dots = items.count('')
#     if dots == 0:
#         return ""
#     mods = len(items)-dots 
#     mod_path = testFile.split("/")
#     mod_path = mod_path[:-1*dots] + items
        
#     mod_path = "/"+os.path.join(*filter(None, mod_path))+".py"

#     if os.path.exists(mod_path):
#         return mod_path
#     else:
#         mod_folder = mod_path[:-3]
#         for root, dirs, files in os.walk(mod_folder):
#             for file in fnmatch.filter(files, '*.py'):
#                 file_path = os.path.join(root, file)
#                 with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
#                     content = f.read()
#                 if imported_classOrMethod_name in content:
#                     t = ast.parse(content)
#                     for node in ast.walk(t):
#                         if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
#                             if node.name == imported_classOrMethod_name:
#                                 mod_path = mod_folder+"/"+file
#                                 return mod_path
#         else:
#             print(imported_classOrMethod_name, "not found")
    

                
        
        
        
        
# line="from ..utils._param_.validation import Interval, StrOptions, validate_params"
# findImportPath(line)


# def find_lhs_variables(code):
#     imported_methods = getImportedMethodNames(code)
#     lhs_variables = set()

#     tree = ast.parse(code)

#     for node in ast.walk(tree):
#         if isinstance(node, ast.Assign):
#             # Look for assignment statements
#             for target in node.targets:
#                 if isinstance(target, ast.Name):
#                     # If the target is a Name node, it's a potential LHS variable
#                     lhs_variables.add(target.id)
#         elif isinstance(node, ast.Call):
#             if isinstance(node.func, ast.Name):
#                 if node.func.id in imported_methods:
#                     print(f"{node.func.id} is imported.")
#                 # Check if the call is to a method (a simple function, not an attribute or class method)
#                 # print(f"Line {node.lineno}: Method call to {node.func.id}")
                

#     return lhs_variables


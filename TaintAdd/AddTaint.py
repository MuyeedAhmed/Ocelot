import os
import ast
import shutil
import pandas as pd

class AddTaint:
    def __init__(self, FilePath):
        self.FilePath = FilePath
        self.OriginalCodeTemporaryPath = self.FilePath[:-3]+"_Original.py"
        self.OutputFilePath = self.FilePath[:-3]+"_Output.py"
        
        self.VariableDF = pd.DataFrame()
            
    def reset(self):
        os.remove(self.FilePath)
        os.rename(self.OriginalCodeTemporaryPath, self.FilePath)
                 
        
    def add_taint(self, spaces, functionName, variableName, lineCount):
        self.NewFile.write(f"{spaces}{variableName}={variableName}*input(\"\")#Taint\n")

    def GetVariableNamesAndLineNumber(self):
        var_dict = {'LineNumber': [], 'VariableName': []}
        # function_name = None
        for node in ast.walk(self.tree):
            # if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            #     function_name = node.name
            #     print("FuntionName: ", function_name)
                
            if isinstance(node, ast.Assign):
                for target in node.targets:
                    if isinstance(target, ast.Name):
                        var_dict['LineNumber'].append(node.end_lineno)
                        var_dict['VariableName'].append(target.id)
                    elif isinstance(target, ast.Attribute) and isinstance(target.value, ast.Name):
                        if target.value.id == 'self':
                            s = f'self.{target.attr}'
                        else:
                            s = f'{target.value.id}.{target.attr}'
                        var_dict['LineNumber'].append(node.end_lineno)
                        var_dict['VariableName'].append(s)
                    elif isinstance(target, ast.Subscript):
                        # e[:, it % convergence_iter] = E
                        if isinstance(target.value, ast.Name):
                            var_dict['LineNumber'].append(node.end_lineno)
                            var_dict['VariableName'].append(target.value.id)
                        # S.flat[:: (n_samples + 1)] = preference
                        elif isinstance(target.value.value, ast.Name):
                            var_dict['LineNumber'].append(node.end_lineno)
                            var_dict['VariableName'].append(target.value.value.id)

                    # a, b = 5, 7
                    else:
                        try:
                            variable_names = [target.id for target in node.targets[0].elts if isinstance(target, ast.Name)]
                            for v in variable_names:
                                var_dict['LineNumber'].append(node.end_lineno)
                                var_dict['VariableName'].append(v)
                        except:
                            print("Error in ", node.lineno, self.FilePath)
                            pass
            elif isinstance(node, ast.AugAssign):
                if isinstance(node.target, ast.Name):
                    var_dict['LineNumber'].append(node.end_lineno)
                    var_dict['VariableName'].append(node.target.id)
            
            
        self.VariableDF = pd.DataFrame(var_dict)
        # print(self.VariableDF)
        
    def CreateNewFileWithDecorator(self):
        self.GetVariableNamesAndLineNumber()
                
        '''Read Source File'''
        OrginalFile = open(self.OriginalCodeTemporaryPath, 'r')
        OrginalFileLines = OrginalFile.readlines()
        OFLines = iter(OrginalFileLines)
        
        lineCount = 0
        for line in OFLines:
            self.NewFile.write(line)
            lineCount+=1
            filtered_df = self.VariableDF[self.VariableDF["LineNumber"] == lineCount]
            if filtered_df.shape[0] > 0:
                num_spaces = len(line) - len(line.lstrip(' '))
                spaces = ' ' * num_spaces
                for index, row in filtered_df.iterrows():
                    self.add_taint(spaces, "Global", row["VariableName"], row["LineNumber"])

                
    
    def fit(self):
        ''' Save Original Source Code '''
        if os.path.exists(self.OriginalCodeTemporaryPath) == 0:
            shutil.copy(self.FilePath, self.OriginalCodeTemporaryPath)
            
        '''Read File And Create Tree'''
        with open(self.FilePath, 'r') as file:
            self.code = file.read()
        self.tree = ast.parse(self.code)
        
        self.NewFile = open(self.OutputFilePath, 'w')
        
        self.CreateNewFileWithDecorator()
        
        os.remove(self.FilePath)
        os.rename(self.OutputFilePath, self.FilePath)
        

        
        
        
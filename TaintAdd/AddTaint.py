import os
import ast
import shutil
import pandas as pd

class AddTaint:
    def __init__(self, FilePath, ndTrace = ""):
        self.FilePath = FilePath
        self.OriginalCodeTemporaryPath = self.FilePath[:-3]+"_Original.py"
        self.OutputFilePath = self.FilePath[:-3]+"_Output.py"
        self.NDTrace = pd.DataFrame([])
        if os.path.exists(ndTrace):
            self.NDTrace = pd.read_csv(ndTrace, header=None)
            self.NDTrace.columns = ["VariableName", "FileName", "LineNo", "Iteration", "ND"]
        self.VariableDF = pd.DataFrame()
            
    def reset(self):
        os.remove(self.FilePath)
        os.rename(self.OriginalCodeTemporaryPath, self.FilePath)
    
    def init_decorator(self):
        self.NewFile.write("import pandas as pd\n")
        self.NewFile.write("import numpy\n\n")

        self.NewFile.write("def _add_taint(variable, name):\n")
        self.NewFile.write("    def get_user_input():\n")
        self.NewFile.write("        return input("")\n")
        self.NewFile.write("    if isinstance(variable, int) or isinstance(variable, numpy.int64):\n")
        self.NewFile.write("        variable += int(get_user_input())\n")
        self.NewFile.write("    elif isinstance(variable, float) or isinstance(variable, numpy.float64):\n")
        self.NewFile.write("        variable += float(get_user_input())\n")
        self.NewFile.write("    elif isinstance(variable, complex):\n")
        self.NewFile.write("        real_part = float(get_user_input())\n")
        self.NewFile.write("        imag_part = float(get_user_input())\n")
        self.NewFile.write("        variable += complex(real_part, imag_part)\n")
        self.NewFile.write("    elif isinstance(variable, str):\n")
        self.NewFile.write("        variable += get_user_input()\n")
        self.NewFile.write("    elif isinstance(variable, list):\n")
        self.NewFile.write("        item = get_user_input()\n")
        self.NewFile.write("        variable.append(item)\n")
        self.NewFile.write("    elif isinstance(variable, tuple):\n")
        self.NewFile.write("        item = get_user_input()\n")
        self.NewFile.write("        variable = tuple(list(variable) + [item])\n")
        self.NewFile.write("    elif isinstance(variable, dict):\n")
        self.NewFile.write("        key = get_user_input()\n")
        self.NewFile.write("        value = get_user_input()\n")
        self.NewFile.write("        variable[key] = value\n")
        self.NewFile.write("    elif isinstance(variable, set):\n")
        self.NewFile.write("        item = get_user_input()\n")
        self.NewFile.write("        variable.add(item)\n")
        self.NewFile.write("    elif isinstance(variable, bytes):\n")
        self.NewFile.write("        new_bytes = bytes(get_user_input(), 'utf-8')\n")
        self.NewFile.write("        variable += new_bytes\n")
        self.NewFile.write("    elif isinstance(variable, bytearray):\n")
        self.NewFile.write("        new_bytes = bytearray(get_user_input(), 'utf-8')\n")
        self.NewFile.write("        variable += new_bytes\n")
        self.NewFile.write("    elif isinstance(variable, bool) or isinstance(variable, numpy.bool_):\n")
        self.NewFile.write("        new_bool = bool(get_user_input())\n")
        self.NewFile.write("        variable = variable or new_bool\n")
        self.NewFile.write("    elif isinstance(variable, pd.DataFrame):\n")
        self.NewFile.write("        new_data = eval(get_user_input())\n")
        self.NewFile.write("        variable = variable.append(new_data, ignore_index=True)\n")
        self.NewFile.write("    elif isinstance(variable, numpy.ndarray):\n")
        self.NewFile.write("        element = eval(get_user_input())\n")
        self.NewFile.write("        variable = numpy.append(variable, element)\n")
        # self.NewFile.write("    elif isinstance(variable, inspect.BoundArguments):\n")
        # self.NewFile.write("        variable.arguments['added_info'] = get_user_input()\n")
        self.NewFile.write("    return variable\n")            
    
    
    # def init_decorator(self):
    #     self.NewFile.write("import pandas as pd\n")
    #     self.NewFile.write("import os\n")
    #     self.NewFile.write("import numpy\n\n")

    #     self.NewFile.write("def _add_taint(variable, name, lineCount):\n")
        
    #     self.NewFile.write("    T = type(variable)\n")
    #     # self.NewFile.write("    print(name, T)\n")
    #     self.NewFile.write("    if isinstance(variable, int) or isinstance(variable, numpy.int64):\n")
    #     self.NewFile.write("        return variable\n")
    #     self.NewFile.write("    elif isinstance(variable, float) or isinstance(variable, numpy.float64):\n")
    #     self.NewFile.write("        return variable\n")
    #     self.NewFile.write("    elif isinstance(variable, complex):\n")
    #     self.NewFile.write("        return variable\n")
    #     self.NewFile.write("    elif isinstance(variable, str):\n")
    #     self.NewFile.write("        return variable\n")
    #     self.NewFile.write("    elif isinstance(variable, list):\n")
    #     self.NewFile.write("        return variable\n")
    #     self.NewFile.write("    elif isinstance(variable, tuple):\n")
    #     self.NewFile.write("        return variable\n")
    #     self.NewFile.write("    elif isinstance(variable, dict):\n")
    #     self.NewFile.write("        return variable\n")
    #     self.NewFile.write("    elif isinstance(variable, set):\n")
    #     self.NewFile.write("        return variable\n")
    #     self.NewFile.write("    elif isinstance(variable, bytes):\n")
    #     self.NewFile.write("        return variable\n")
    #     self.NewFile.write("    elif isinstance(variable, bytearray):\n")
    #     self.NewFile.write("        return variable\n")
    #     self.NewFile.write("    elif isinstance(variable, bool) or isinstance(variable, numpy.bool_):\n")
    #     self.NewFile.write("        return variable\n")
    #     self.NewFile.write("    elif isinstance(variable, pd.DataFrame):\n")
    #     self.NewFile.write("        return variable\n")
    #     self.NewFile.write("    elif isinstance(variable, numpy.ndarray):\n")
    #     self.NewFile.write("        return variable\n")
    #     # self.NewFile.write("    elif isinstance(variable, inspect.BoundArguments):\n")
    #     # self.NewFile.write("        return variable\n")
        
    #     self.NewFile.write("    elif isinstance(variable, type(None)) or isinstance(variable, type):\n")
    #     self.NewFile.write("        return variable\n")


    #     self.NewFile.write("    else:\n")
    #     self.NewFile.write("        print(T)\n")
    #     # self.NewFile.write("        print(name, T, lineCount, os.path.basename(__file__))\n")
    #     self.NewFile.write("    return variable\n")



        
    



    def add_taint(self, spaces, functionName, variableName, lineCount):
        self.NewFile.write(f"{spaces}{variableName} = _add_taint({variableName}, \'{variableName}\', {lineCount})#Taint\n")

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
        self.init_decorator()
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
                    libFileName = self.FilePath.split("/")[-1]
                    nd = self.NDTrace[(self.NDTrace["VariableName"] == row["VariableName"]) & (self.NDTrace["FileName"] == libFileName)] # For IF I had to remove LineNumber # Need to Fix
                    if nd.empty == 0:
                        # print(row["VariableName"], libFileName, row["LineNumber"])
                        if nd['ND'].iloc[-1] == 0: # Check the last value of the iteration
                            self.add_taint(spaces, "Global", row["VariableName"], row["LineNumber"])
                    # else:
                    #     print(row["VariableName"], libFileName, row["LineNumber"])
                        

                
    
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
        

        
        
        
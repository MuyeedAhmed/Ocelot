import ast
import json
import os
import shutil
import re


from ExtractInfoJSON import extract_issue_details, GetTitoLines
from FilterJSON import filterJ
from GetFunctionDef import TypeAwareCallVisitor

ProjectPath = "/Users/muyeedahmed/Desktop/Gitcode/Sklearn_pysa/scikit-learn/"
# ProjectPath = "/Users/muyeedahmed/Desktop/Gitcode/PA/py38/pyre-check/documentation/pysa_tutorial/SimpleExample/"
# ProjectPath = "/Users/muyeedahmed/Desktop/Gitcode/PA/py38/pyre-check/documentation/pysa_tutorial/SimpleExample2/"
    

class SourceToSink:
    def __init__(self, ProjectName, ProjectPath):
        self.ProjectName = ProjectName
        self.ProjectPath = ProjectPath
        self.taint_output_path = self.ProjectPath+"pysa-runs/taint-output.json"
        self.call_graph_path = self.ProjectPath+"pysa-runs/call-graph.json"
        self.dependency_graph_path = self.ProjectPath+"pysa-runs/dependency-graph.json"

        self.JsonClean = False # To keep track if json contains entries that does not belong to the project 

    def RemoveRedundantJsonEntry(self):
        if self.JsonClean:
            return
        filterJ(self.call_graph_path, self.ProjectName)
        filterJ(self.taint_output_path, self.ProjectName)
        self.JsonClean = True

    def getFunctionCalls(self, callable):
        with open(self.dependency_graph_path, 'r') as file:
            data = json.load(file)

        FunctionCalls = []
        for key, values in data.items():
            if callable in values and self.ProjectName in key:
                FunctionCalls.append(key)
        
        return FunctionCalls
    
    def getFunctionCallPath(self, FunctionCall):
        Path = self.ProjectPath + FunctionCall.replace(".", "/")
        FunctionCallPath = Path
        Found = False
        while(True):
            PathSplit = FunctionCallPath.split('/')
            defName = PathSplit[-1]
            remaing_parts = PathSplit[:-1]
            FunctionCallPath = '/'.join(remaing_parts)
            if FunctionCallPath == "":
                break
            if os.path.exists(FunctionCallPath+'.py'):
                FunctionCallPath = FunctionCallPath
                Found = True
                break
        if Found:
            class_function_name = Path.replace(FunctionCallPath, "")
        else:
            FunctionCallPath = Path
            PathSplit = FunctionCallPath.split('/')
            defName = PathSplit[-1]
            remaing_parts = PathSplit[:-1]
            FunctionCallPath = '/'.join(remaing_parts) + "/__init__"
            
            if not os.path.exists(FunctionCallPath+".py"):
                print("Error. File not found: ", FunctionCallPath, FunctionCall)
                return None, None
            # print(FunctionCallPath, defName)
            return FunctionCallPath+".py", "/"+defName

        
        return FunctionCallPath+".py", class_function_name

    def CreateNewCodeFile(self, code_file_path):
        directory, filename = os.path.split(code_file_path)
        name, ext = os.path.splitext(filename)
        new_filename = f"{name}_ndtrace{ext}"
        new_filepath = os.path.join(directory, new_filename)
        if os.path.exists(new_filepath):
            # print("File already exists.")
            return new_filepath
        else:
            shutil.copyfile(code_file_path, new_filepath)
        return new_filepath

    def ExtractModelDetails_EditSourceCode(self, code_file_path, callable):
        new_code_file_path = self.CreateNewCodeFile(code_file_path)
        with open(new_code_file_path, 'r') as file:
            code_lines = file.readlines()

        with open(self.taint_output_path, 'r') as file:
            for json_line in file:
                entry = json.loads(json_line)
                if "data" not in entry:
                    continue
                if entry.get("kind") == "model":
                    data = entry["data"]
                    callable_info = data["callable"]
                    if callable_info == callable:
                        titos = data['tito']
                        
                        for tito in titos:
                            port = tito['port']
                            taint = tito['taint']
                            if "tito_positions" not in taint[0]:
                                continue
                            tito_positions = taint[0]["tito_positions"]
                            for tito_pos in tito_positions:
                                line = tito_pos["line"]-1
                                start = tito_pos["start"]
                                end = tito_pos["end"]
                                try:
                                    code_line = code_lines[line]
                                    variable_string = code_line[start:end]
                                    comment_taint = f" # {port}: {variable_string}"
                                    if comment_taint not in code_lines[line]:
                                        code_lines[line] = code_line.rstrip('\n') + comment_taint + '\n'
                                except:
                                    print("Error:", code_lines)                            
        with open(new_code_file_path, 'w') as file:
            file.writelines(code_lines)            

    def EditCalledFunctions(self, FunctionCalls_callables):
        for f_callable in FunctionCalls_callables:
            if "Ovr{" in f_callable:
                f_callable = re.sub(r'Ovr\{([^}]*)\}', r'\1', f_callable)

            fc_path, class_function_name = self.getFunctionCallPath(f_callable)
            if fc_path == None:
                continue
            class_function_name_split = class_function_name.split("/")
            if len(class_function_name_split)==2:
                class_name = "Global"
                function_name = class_function_name_split[1]
            elif len(class_function_name_split)==3:
                class_name = class_function_name_split[1]
                function_name = class_function_name_split[2]
            elif len(class_function_name_split) == 4:
                class_name = class_function_name_split[1]
                function_name = class_function_name_split[2]
                nested_function_name = class_function_name_split[3]
            else:
                print("Error: more than 3. Callable:", f_callable, len(class_function_name_split))
            # print(fc_path, f_callable)
            self.ExtractModelDetails_EditSourceCode(fc_path, f_callable)
            
            FunctionCalls = self.getFunctionCalls(f_callable)
            self.EditCalledFunctions(FunctionCalls)

    def GetSourceToSink(self):
        source, sink = extract_issue_details(self.taint_output_path)        
        print(source, sink)
        source_callable = source[0]["callable"]
        source_filepath, source_class_function = self.getFunctionCallPath(source_callable)
        FunctionCalls = self.getFunctionCalls(source_callable)
        print("FunctionCalls")
        print(FunctionCalls)
        # Edit source code
        self.ExtractModelDetails_EditSourceCode(source_filepath, source_callable)
        self.EditCalledFunctions(FunctionCalls)

    """
    
    Get method sequence from source to sink

    """
    def GetMethodSequence(self):
        source, sink = extract_issue_details(self.taint_output_path)
        print(source)
        self.NextMethod(source[0]["callable"], 0)

    def NextMethod(self, callable, space):
        filePath = self.getFunctionCallPath(callable)[0]
        functionCalls = self.getFunctionCalls(callable)
        tito_lines = GetTitoLines(self.taint_output_path, callable)
        # print(tito_lines)
        
        if len(tito_lines) == 0:
            return
        
        results = self.check_line_in_function_call(filePath, tito_lines)
        
        unique_results = {}
        seen_values = set()
        for key, value in results.items():
            if value not in seen_values:
                unique_results[key] = value
                seen_values.add(value)
                
        for line_number, (is_in_call, func_name, func_line) in unique_results.items():
            if is_in_call and func_name is not None:
                found = False
                for functionCall in functionCalls:
                    functionName = functionCall.split('.')[-1]
                    if func_name == functionName:
                        found=True
                        print(space*" ", functionCall)
                        self.NextMethod(functionCall, space+4)
                        break
                if not found:
                    with open(self.call_graph_path, 'r') as file:
                        for line in file:
                            entry = json.loads(line)
                            if "data" not in entry:
                                continue
                            data = entry["data"]
                            calls = data["calls"]
                            for key, value in calls.items():
                                lines = key.split("-")
                                if len(lines) != 2:
                                    continue
                                start_line = lines[0].split(":")[0]
                                end_line = lines[1].split(":")[0]
                                if int(start_line) <= line_number <= int(end_line):
                                    if 'singleton' in value and 'call' in value['singleton'] and 'calls' in value['singleton']['call']:
                                        for call in value['singleton']['call']['calls']:
                                            target = call['target']
                                            if target in functionCalls:
                                                print(space*" ", target)
                                                self.NextMethod(target, space+4)
                                    break


                    # # print("Error: Function not found in the dependency_graph.json.",callable, func_name, line_number)
                    # for functionCall in functionCalls:
                    #     functionName = functionCall.split('.')[-1]
                    #     if func_name in functionName:
                    #         print(""*24, "Error: Function found through substring matching.")
                    #         print(space*" ", functionCall)
                    #         found=True
                    #         self.NextMethod(functionCall, space+4)
               
    def check_line_in_function_call(self, filePath, line_numbers):
        with open(filePath, 'r') as file:
            code = file.read()
        tree = ast.parse(code)
        results = {}
        for line_number in line_numbers:
            for node in ast.walk(tree):
                if isinstance(node, ast.Call):
                    start_line = getattr(node, 'lineno', None)
                    end_line = getattr(node, 'end_lineno', None)
                    if start_line and end_line and start_line <= line_number <= end_line:
                        if isinstance(node.func, ast.Name):
                            func_name = getattr(node.func, 'id', None)
                        elif isinstance(node.func, ast.Attribute):
                            func_name = node.func.attr  # self.method()
                        else:
                            func_name = None
                        func_line = getattr(node.func, 'lineno', None)
                        results[line_number] = (True, func_name, func_line)
                        break
            else:
                results[line_number] = (False, None, None)
        return results
    """
    
    End - Get method sequence from source to sink 

    """
        
s2s = SourceToSink("sklearn", ProjectPath)
s2s.GetSourceToSink()
# s2s.RemoveRedundantJsonEntry()
# s2s.GetMethodSequence()


    

    
def getCode(FilePath):
    with open(FilePath, 'r') as file:
        code = file.read()
    return code

def analyze_specific_lines(code, lines):
    
    tree = ast.parse(code)
    visitor = TypeAwareCallVisitor(lines)
    visitor.visit(tree)
    return visitor.calls


def Main():
    source, sink = GetSourceToSink()
    
    lines_of_interest = tito_lines
    lines_of_interest.append(521)
    FilePath = "/Users/muyeedahmed/Desktop/Gitcode/Sklearn_pysa/scikit-learn/sklearn/cluster/_affinity_propagation.py"
    code = getCode(FilePath)

    calls_on_lines = analyze_specific_lines(code, lines_of_interest)
    print("Function/Method Calls on Specific Lines:")
    for line, call in calls_on_lines.items():
        print(f"Line {line}: {call}")


# Main()

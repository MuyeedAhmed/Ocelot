import ast
import json
import os


from ExtractInfoJSON import extract_issue_details, extract_model_details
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
        while(True):
            PathSplit = FunctionCallPath.split('/')
            defName = PathSplit[-1]
            remaing_parts = PathSplit[:-1]
            FunctionCallPath = '/'.join(remaing_parts)
            if os.path.exists(FunctionCallPath+'.py'):
                FunctionCallPath = FunctionCallPath
                break
        functionName = Path.replace(FunctionCallPath, "")

        return FunctionCallPath+".py", functionName

    



    def ExtractJSON(self):
        source, sink = extract_issue_details(self.taint_output_path)
        
        source_callable =source[0]["callable"]
        print(source_callable)
        FunctionCalls = self.getFunctionCalls(source_callable)
        print(FunctionCalls)
        for fc in FunctionCalls:
            fc_path = self.getFunctionCallPath(fc)
            # titos = extract_model_details(fc)
            print(fc)
        
        # print("Source", source)
        # print()
        # print("Sink", sink)








s2s = SourceToSink("sklearn", ProjectPath)
# print(s2s.getFunctionCallPath("sklearn.cluster._affinity_propagation.AffinityPropagation.fit"))
s2s.ExtractJSON()


    

    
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
    source, sink = ExtractJSON()
    
    lines_of_interest = tito_lines
    lines_of_interest.append(521)
    FilePath = "/Users/muyeedahmed/Desktop/Gitcode/Sklearn_pysa/scikit-learn/sklearn/cluster/_affinity_propagation.py"
    code = getCode(FilePath)

    calls_on_lines = analyze_specific_lines(code, lines_of_interest)
    print("Function/Method Calls on Specific Lines:")
    for line, call in calls_on_lines.items():
        print(f"Line {line}: {call}")


# Main()
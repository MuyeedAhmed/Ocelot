import json


def getFunctionCalls(dependency_file_path, callable):
    # dependency_file_path = '/Users/muyeedahmed/Desktop/Gitcode/Sklearn_pysa/scikit-learn/pysa-runs/dependency-graph.json'
    with open(dependency_file_path, 'r') as file:
        data = json.load(file)

    keys_with_value = []
    for key, values in data.items():
        if callable in values:
            keys_with_value.append(key)
    return keys_with_value


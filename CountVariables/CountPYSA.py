import difflib

def compare_files(file1, file2):
    with open(file1, 'r') as f1, open(file2, 'r') as f2:
        file1_lines = f1.readlines()
        file2_lines = f2.readlines()

    diff = difflib.unified_diff(file1_lines, file2_lines, lineterm='')
    edited_lines = [line for line in diff if line.startswith('+ ') or line.startswith('- ')]

    # Counting only the modified lines (ignoring lines that appear as context)
    modified_count = len([line for line in edited_lines if not line.startswith(('+++', '---'))])

    return modified_count

# file1_path = '/Users/muyeedahmed/Desktop/Gitcode/Sklearn_pysa/scikit-learn/sklearn/cluster/_kmeans.py'
# file2_path = '/Users/muyeedahmed/Desktop/Gitcode/Sklearn_pysa/scikit-learn/sklearn/cluster/_kmeans_ndtrace.py'

root = "/Users/muyeedahmed/Desktop/Gitcode/Sklearn_pysa/scikit-learn/"
r1 = '.py'
r2 = '_ndtrace.py'


files = [
    'sklearn/_config',
	'sklearn/ensemble/_iforest',
	'sklearn/externals/_packaging/version',
	'sklearn/utils/_array_api',
	'sklearn/utils/validation'
]


total = 0
for file in files:
    file1_path = root+file+r1
    file2_path = root+file+r2

    edited_lines_count = compare_files(file1_path, file2_path)
    total += edited_lines_count
    print(edited_lines_count)
print("Total", total)






# ap_files =[
#     'sklearn/_config',
# 	'sklearn/base',
# 	'sklearn/cluster/_affinity_propagation',
# 	'sklearn/externals/_packaging/version',
# 	'sklearn/metrics/__init__',
# 	'sklearn/utils/_array_api',
# 	'sklearn/utils/fixes',
# 	'sklearn/utils/validation'
# ]
# kmeans_files = [
#     'sklearn/_config',
# 	'sklearn/base',
# 	'sklearn/cluster/_kmeans',
# 	'sklearn/externals/_packaging/version',
# 	'sklearn/metrics/pairwise',
# 	'sklearn/utils/__init__',
# 	'sklearn/utils/_array_api',
# 	'sklearn/utils/extmath',
# 	'sklearn/utils/fixes',
# 	'sklearn/utils/sparsefuncs',
# 	'sklearn/utils/validation',
# ]
import pandas as pd

algo = '_affinity_propagation'
algo = '_kmeans'
algo = '_spectral'
algo = '_base'
file_path = '/Users/muyeedahmed/Desktop/Gitcode/Trace_ND_Source/CountVariables/TraceOutput/Trace_'+algo+'.csv'
df = pd.read_csv(file_path)

grouped_df = df.groupby(['VarName', 'FileName']).agg(
    unique_variables=('VarName', 'size'),
    has_nd_zero=('ND', lambda x: (x == 0).any())
).reset_index()

print(grouped_df)
nd_zero_count = grouped_df['has_nd_zero'].sum()

print("Total number of unique variables where ND was 0 at least once:", nd_zero_count)

# import pandas as pd

# # Sample DataFrame
# data = {
#     'VarName': ['A', 'A', 'A', 'B', 'A', 'B', 'C'],
#     'FileName': ['file1.py', 'file1.py', 'file1.py', 'file2.py', 'file1.py', 'file2.py', 'file3.py'],
#     'ND': [0, 0, 1, 0, 0, 1, 1],
#     'Line': [1, 3, 1, 2, 3, 2, 5]
# }

# df = pd.DataFrame(data)

# # Grouping the DataFrame and counting unique lines where ND is 0
# grouped_df = df[df['ND'] == 0].groupby(['VarName', 'FileName']).agg(
#     nd_zero_count=('Line', 'nunique'),  # Count unique lines where ND is 0
#     line_count=('Line', 'nunique')  # Count the unique lines each variable appears on
# ).reset_index()

# print(grouped_df)

# total_nd_zero_count = grouped_df['nd_zero_count'].sum()

# print("Total number of unique lines where ND was 0 at least once:", total_nd_zero_count)


data = pd.read_csv(file_path)
nd_zero_count = data[data['ND'] == 1].groupby(['VarName', 'FileName', 'Line']).size().reset_index(name='ND_zero_count')

print(nd_zero_count)
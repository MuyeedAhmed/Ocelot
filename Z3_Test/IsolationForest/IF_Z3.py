from z3 import *
import math

solver = Solver()

sample_size = 5
threshold = Real('threshold')  # Threshold for anomaly detection

c_value = If(sample_size > 2,
             2 * (math.log(sample_size - 1) + 0.5772156649) - 2 * (sample_size - 1) / sample_size,
             If(sample_size == 2, 1, 0))

x1, x2, x3, x4, x5, x6 = Reals('x1 x2 x3 x4 x5 x6')


def symbolic_path_length(x1, x2, splitAtt, splitVal):
    return If(x1 < splitVal, 1 + c_value, 2 + c_value)


path_lengths = []
for i in range(3):  
    splitAtt = Real(f'splitAtt_{i}')  # symbolic split attribute
    splitVal = Real(f'splitVal_{i}')  # symbolic split value
    
    # Path length calculation for each tree
    path_len_1 = symbolic_path_length(x1, x2, splitAtt, splitVal)
    path_len_2 = symbolic_path_length(x3, x4, splitAtt, splitVal)
    path_len_3 = symbolic_path_length(x5, x6, splitAtt, splitVal)
    
    path_lengths.append((path_len_1, path_len_2, path_len_3))

# Compute anomaly scores for each data point
scores = [Real(f'score_{i}') for i in range(3)]
for i, path_len in enumerate(path_lengths):
    # Average path length calculation
    avg_path_length = (path_len[0] + path_len[1] + path_len[2]) / 3
    # Anomaly score calculation
    solver.add(scores[i] == 2 ** (-avg_path_length / c_value))

# Define the prediction conditions for each point to be zero
predictions = [If(scores[i] >= threshold, 1, 0) for i in range(3)]

# Add constraints to check if all predictions are zero
# solver.add(predictions[0] == 0, predictions[1] == 0, predictions[2] == 1)

# Solve the model
if solver.check() == sat:
    model = solver.model()
    print("Solution found where all labels are zero:")
    print(f"x1: {model[x1]}, x2: {model[x2]}, x3: {model[x3]}, x4: {model[x4]}, x5: {model[x5]}, x6: {model[x6]}")
    print(f"threshold: {model[threshold]}")
else:
    print("No solution found; it's impossible for all labels to be zero under the current conditions.")

from z3 import *

# Define a recursive Min function to find the minimum value from a list of Z3 variables
def Min(values):
    if len(values) == 1:
        return values[0]
    else:
        return If(values[0] < Min(values[1:]), values[0], Min(values[1:]))

def SecondMin(values, min_val):
    if values[0] == min_val:
        if len(values) == 1:
            return 9999999
        else:
            return SecondMin(values[1:], min_val)
    
    if len(values) == 1:
        return values[0]
    else:
        # return If(And(values[0] < SecondMin(values[1:], min_val), values[0] != min_val), values[0], SecondMin(values[1:], min_val))
        return If(values[0] < SecondMin(values[1:], min_val), values[0], SecondMin(values[1:], min_val))


def pairwise_knn(X, k):
    s = Solver()
    
    num_points = len(X)

    distances = [[Real(f'distance_{i}_{j}') for j in range(num_points)] for i in range(num_points)]

    for i in range(num_points):
        s.add(distances[i][i] == 9999999) 
        for j in range(i + 1, num_points):
            dist = (X[i][0] - X[j][0])**2 
            s.add(distances[i][j] == dist)
            s.add(distances[j][i] == dist)

    MinI = [Real(f'MinI_{i}') for i in range(num_points)]

    MinI_indices = [Int(f'MinI_index_{i}') for i in range(num_points)]
    MinI2 = [Real(f'MinI2_{i}') for i in range(num_points)]
    
    MinI2_indices = [Int(f'MinI2_index_{i}') for i in range(num_points)]

    for i in range(num_points):
        s.add(MinI[i] == Min(distances[i]))
        for j in range(num_points):
            if j != i:
                s.add(Implies(MinI[i] == distances[i][j], MinI_indices[i] == j))
        
        
        s.add(MinI2[i] == SecondMin(distances[i], MinI[i]))
        for j in range(num_points):
            if j != i:
                s.add(Implies(MinI2[i] == distances[i][j], MinI2_indices[i] == j))

    if s.check() == sat:
        model = s.model()
        min_distances = [model.evaluate(MinI[i]).as_decimal(6) for i in range(num_points)]
        min_indices = [model.evaluate(MinI_indices[i]) for i in range(num_points)]
        
        print("Minimum distances for each point:", min_distances)
        print("Indices of the minimum distances:", min_indices)

        min_distances = [model.evaluate(MinI2[i]).as_decimal(6) for i in range(num_points)]
        min_indices = [model.evaluate(MinI2_indices[i]) for i in range(num_points)]
        
        print("Minimum distances for each point:", min_distances)
        print("Indices of the minimum distances:", min_indices)
    else:
        print("No solution found.")

X = [[1], [3], [100], [4]]
k = 2

pairwise_knn(X, k)

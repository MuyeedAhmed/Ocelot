from z3 import *
import numpy as np # type: ignore
import time


def Max(*args):
    max_val = args[0]
    for i in range(1, len(args)):
        max_val = If(args[i] > max_val, args[i], max_val)
    return max_val

def Min(a, b):
    return If(a < b, a, b)

def funct(n_samples, dimension, max_iter=1, damping=0.5):
    s = Solver()

    Sdist = [[Real(f'Sdist_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    preference = Real('preference')

    for i in range(n_samples):
        for j in range(n_samples):
            if i != j:
                s.add(Sdist[i][j] == Sdist[j][i])
            else:
                s.add(Sdist[i][j] == 0)
    
    dist_values = []
    for i in range(n_samples):
        for j in range(i + 1, n_samples):
            dist_values.append(Sdist[i][j])

    num_elements = len(dist_values)
    s.add(Sum([If(dist_values[k] <= preference, 1, 0) for k in range(num_elements)]) >= (num_elements + 1) // 2)
    s.add(Sum([If(dist_values[k] >= preference, 1, 0) for k in range(num_elements)]) >= (num_elements + 1) // 2)
    

    S = [[Real(f'S_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    # noise = [[Real(f'noise_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    
    for i in range(n_samples):
        for j in range(n_samples):
            # s.add(S[i][j] == Sdist[i][j] + noise[i][j])            
            # s.add(Or(noise[i][j] == (2.220446049250313e-16 * S[i][j] + 2.2250738585072014e-308 * 100) * -6, noise[i][j] == (2.220446049250313e-16 * S[i][j] + 2.2250738585072014e-308 * 100) * 6))
            if i != j:
                s.add(S[i][j] == Sdist[i][j])            
            else:
                s.add(S[i][j] == preference)

    A = [[[Real(f'A_{i}_{j}_{iter}') for j in range(n_samples)] for i in range(n_samples)] for iter in range(max_iter+2)]
    R = [[[Real(f'R_{i}_{j}_{iter}') for j in range(n_samples)] for i in range(n_samples)] for iter in range(max_iter+2)]
    
    for i in range(n_samples):
        for j in range(n_samples):
            A[0][i][j] = RealVal(0)
            R[0][i][j] = RealVal(0)
            
       
    # for iteration in range(max_iter):
    #     for i in range(n_samples):
    #         for k in range(n_samples):
    #             max_AS = Max(*[A[iteration][i][kk] + S[i][kk] for kk in range(n_samples) if kk != k])
    #             new_responsibility = S[i][k] - max_AS
    #             R[iteration+1][i][k] = damping * R[iteration][i][k] + (1 - damping) * new_responsibility        
    #     for i in range(n_samples):
    #         for k in range(n_samples):   
    #             R_positive = [Max(R[iteration+1][j][k], 0) for j in range(n_samples) if j != i]
    #             sum_Rp = Sum(R_positive)
    #             if i != k:
    #                 sum_Rp = If(0 < R[iteration+1][k][k] + sum_Rp, 0, R[iteration+1][k][k] + sum_Rp)

    #             A[iteration+1][i][k] = damping * A[iteration][i][k] + (1 - damping) * sum_Rp
    #     if iteration > 10 and iteration < 22:
    #         s.add(A[iteration][0][0] + R[iteration][0][0] > 0)
    #     if iteration == 22:
    #         s.add(A[iteration][0][0] + R[iteration][0][0] <= 0)





    # exemplars_sk = [Bool(f'exemplar_sk_{i}') for i in range(n_samples)]
    # exemplars_R = [Bool(f'exemplar_R_{i}') for i in range(n_samples)]
    
    # for i in range(n_samples):
    #     exemplars_sk[i] = (A[iteration][i][i] + R[iteration][i][i] > 0)
    #     exemplars_R[i] = (A[iteration+1][i][i] + R[iteration+1][i][i] > 0)

    # s.add(Or([exemplars_sk[i] != exemplars_R[i] for i in range(n_samples)]))

    if s.check() == sat:
        # print(f"Iteration {iteration + 1}: Exemplars are different.")
        m = s.model()
        result_Sd = np.array([[m.evaluate(Sdist[i][j]).as_decimal(5) for j in range(n_samples)] for i in range(n_samples)])
        print("Sd:")
        print(result_Sd)

        result_S = np.array([[m.evaluate(S[i][j]).as_decimal(5) for j in range(n_samples)] for i in range(n_samples)])
        print("S:")
        print(result_S)

        print("preference:", m.evaluate(preference).as_decimal(5))

        # result_X = np.array([[m.evaluate(X[i][j]).as_decimal(5) for j in range(dimension)] for i in range(n_samples)])
        # print("X:")
        # print(result_X)
        
        # for iter in range(max_iter+2):
        #     print(f"Iteration {iter}:")
        #     print([[m.evaluate(A[iter][i][j]) for j in range(n_samples)] for i in range(n_samples)])
        
        # exemplars1_values = [i for i in range(n_samples) if m.eval(exemplars_sk[i])]
        # exemplars2_values = [i for i in range(n_samples) if m.eval(exemplars_R[i])]
        # print(f"Exemplars 1: {exemplars1_values}")
        # print(f"Exemplars 2: {exemplars2_values}")

    else:
        print(f"Iteration {iteration + 1}: Exemplars are the same.")


# t0 = time.time()
# # funct(4, 1, max_iter=25)
# print(time.time()-t0)


from sklearn.cluster import AffinityPropagation
import numpy as np
# X = np.array([[9], [11], [15], [23], [35]])
X = np.array([[0, 0], [2, 0], [1, 2]])
clustering = AffinityPropagation(max_iter=40).fit(X)
print(clustering.labels_)

# for i in range(10):
#     X = np.array([[10], [11+i], [15+i+1], [18+i*2+3], [21+i*3+5]])
#     clustering = AffinityPropagation(max_iter=1).fit(X)


# def funct(n_samples, dimension, max_iter=1, damping=0.5):
#     s = Solver()

#     # Define X as symbolic variables
#     X = [[Real(f'x_{i}_{j}') for j in range(dimension)] for i in range(n_samples)]

#     # Sdist is the symbolic distance matrix
#     Sdist = [[Real(f'Sdist_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    
#     # Define the symbolic Euclidean distance
#     for i in range(n_samples):
#         for j in range(n_samples):
#             Sdist[i][j] = Sum([(X[i][k] - X[j][k])**2 for k in range(dimension)])
    
    
#     for i in range(n_samples):
#         for j in range(n_samples):
#             if i != j:
#                 s.add(Sdist[i][j] == Sdist[j][i])
#             else:
#                 s.add(Sdist[i][j] == 0)
    
#     # S = np.array([[0., 4., 16., 25.],
#     #               [4., 0., 4., 9.],
#     #               [16., 4., 0., 1.],
#     #               [25., 9., 1., 0.]])
#     # for i in range(n_samples):
#     #     for j in range(n_samples):
#     #         s.add(Sdist[i][j] == S[i][j])

#     if s.check() == sat:
#         m = s.model()
        
#         # Print the values of X
#         result_X = np.array([[m.evaluate(X[i][j]).as_decimal(5) for j in range(dimension)] for i in range(n_samples)])
#         print("X:")
#         print(result_X)

#         result_S = np.array([[m.evaluate(Sdist[i][j]).as_decimal(5) for j in range(n_samples)] for i in range(n_samples)])
#         print("S:")
#         print(result_S)
#     else:
#         print("Unsat")

# funct(4, 2)



# # import numpy as np

# # def euclidean_distances(X):
# #     n = X.shape[0]  # Number of points
# #     distances = np.zeros((n, n))  # Initialize a matrix to store the distances
    
# #     for i in range(n):
# #         for j in range(n):
# #             # Calculate the Euclidean distance for any dimension d
# #             dist = np.sum((X[i] - X[j]) ** 2)
# #             distances[i, j] = dist  # Store the distance in the matrix
            
# #     return distances

# # # # Example usage
# # X = np.array([[0.125, -0.5],
# #  [0.5, -2.46452],
# #  [0.875, -4.42905],
# #  [1.0625, -5.41132]])
# # # X = np.array([[1], [3], [5], [6]]) 
# # dist_matrix = euclidean_distances(X)
# # print(dist_matrix)

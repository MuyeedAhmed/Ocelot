from z3 import *
import numpy as np

def funct(n_samples, dimension, max_iter, convergence_iter, damping):
    s = Solver()

    X = [[Real(f'x_{i}_{j}') for j in range(dimension)] for i in range(n_samples)]
    S1 = [[Real(f'S1_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    S2 = [[Real(f'S2_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    
    
    noise1 = [[Real(f'noise_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    noise2 = [[Real(f'noise_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]

    for i in range(n_samples):
        for j in range(n_samples):
            s.add(noise1[i][j] >= -0.000001)
            s.add(noise1[i][j] <= 0.000001)
            s.add(noise2[i][j] >= -0.000001)
            s.add(noise2[i][j] <= 0.000001)
            
            distance = sum([(X[i][k] - X[j][k])**2 for k in range(dimension)])
            
            s.add(S1[i][j] == distance + noise1[i][j])
            s.add(S2[i][j] == distance + noise2[i][j])


    
    A1 = [[Real(f'A1_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    A2 = [[Real(f'A2_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    R1 = [[Real(f'R1_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    R2 = [[Real(f'R2_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    tmp1 = [[Real(f'tmp1_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    tmp2 = [[Real(f'tmp2_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    
    for i in range(n_samples):
        for j in range(n_samples):
            A1[i][j] = 0
            A2[i][j] = 0
            R1[i][j] = 0
            R2[i][j] = 0
            tmp1[i][j] = 0
            tmp2[i][j] = 0

    

    e1 = [[Real(f'e1_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    e2 = [[Real(f'e2_{i}_{j}') for j in range(n_samples)] for i in range(n_samples)]
    
    for i in range(n_samples):
        for j in range(convergence_iter):
            e1[i][j] = 0
            e2[i][j] = 0
    
    ind1 = [Real(f'ind1_{i}_{j}') for j in range(n_samples)]
    ind2 = [Real(f'ind2_{i}_{j}') for j in range(n_samples)]

    for i in range(n_samples):
        ind1[i] = i
        ind2[i] = i
    """
    
    Main loop
    
    """
    for it in range(max_iter):
        """ np.add(A, S, tmp) """
        for i in range(n_samples):
            for j in range(n_samples):
                tmp1[i][j] = A1[i][j] + S1[i][j]
                tmp2[i][j] = A2[i][j] + S2[i][j]
        
        """
        I = np.argmax(tmp, axis=1)
        Y = tmp[ind, I]  # np.max(A + S, axis=1)
        """
        I1 = [Int(f'I1_{i}') for i in range(n_samples)]
        I2 = [Int(f'I2_{i}') for i in range(n_samples)]
        Y1 = [Real(f'Y1_{i}') for i in range(n_samples)]
        Y2 = [Real(f'Y2_{i}') for i in range(n_samples)]
        for i in range(n_samples):
            max_val1 = tmp1[i][0]
            max_val2 = tmp2[i][0]
            I1[i] = 0
            I2[i] = 0
            for j in range(1, n_samples):
                I1[i] = If(tmp1[i][j] > max_val1, j, I1[i])
                I2[i] = If(tmp2[i][j] > max_val2, j, I2[i])
                max_val1 = If(tmp1[i][j] > max_val1, tmp1[i][j], max_val1)
                max_val2 = If(tmp2[i][j] > max_val2, tmp2[i][j], max_val2)
            Y1[i] = max_val1
            Y2[i] = max_val2
        
        """
        tmp[ind, I] = -np.inf
        """
        for i in range(n_samples):
            for j in range(n_samples):
                tmp1[i][j] = If(j == I1[i], -1000000, tmp1[i][j])
                tmp2[i][j] = If(j == I2[i], -1000000, tmp2[i][j])
        """        
        Y2 = np.max(tmp, axis=1)
        """
        Y21 = [Real(f'Y21_{i}') for i in range(n_samples)]
        Y22 = [Real(f'Y22_{i}') for i in range(n_samples)]
        for i in range(n_samples):
            max_val1 = tmp1[i][0]
            max_val2 = tmp2[i][0]
            for j in range(1, n_samples):
                max_val1 = If(tmp1[i][j] > max_val1, tmp1[i][j], max_val1)
                max_val2 = If(tmp2[i][j] > max_val2, tmp2[i][j], max_val2)
            Y21[i] = max_val1
            Y22[i] = max_val2
        
        """
        np.subtract(S, Y[:, None], tmp)
        """
        for i in range(n_samples):
            for j in range(n_samples):
                tmp1[i][j] = S1[i][j] - Y1[i]
                tmp2[i][j] = S2[i][j] - Y2[i]
        """
        tmp[ind, I] = S[ind, I] - Y2
        """
        for i in range(n_samples):
            tmp1[i][I1[i]] = S1[i][I1[i]] - Y21[i]
            tmp2[i][I2[i]] = S2[i][I2[i]] - Y22[i]

        """
        # # Damping
        # tmp *= 1 - damping
        # R *= damping
        # R += tmp
        """
        for i in range(n_samples):
            for j in range(n_samples):
                tmp1[i][j] = tmp1[i][j] * (1-damping)
                tmp2[i][j] = tmp2[i][j] * (1-damping)
                R1[i][j] = R1[i][j] * damping
                R2[i][j] = R2[i][j] * damping
                R1[i][j] = R1[i][j] + tmp1[i][j]
                R2[i][j] = R2[i][j] + tmp2[i][j]
        
        # tmp = Rp; compute availabilities
        """
        np.maximum(R, 0, tmp)
        """
        for i in range(n_samples):
            for j in range(n_samples):
                tmp1[i][j] = If(R1[i][j] > 0, R1[i][j], 0)
                tmp2[i][j] = If(R2[i][j] > 0, R2[i][j], 0)
        """                
        tmp.flat[:: n_samples + 1] = R.flat[:: n_samples + 1]
        """
        for i in range(n_samples):
            tmp1[i][i] = R1[i][i]
            tmp2[i][i] = R2[i][i]

        # tmp = -Anew
        """
        tmp -= np.sum(tmp, axis=0)
        """
        sum_tmp_cols1 = [Sum([tmp1[i][j] for i in range(n_samples)]) for j in range(n_samples)]
        sum_tmp_cols2 = [Sum([tmp2[i][j] for i in range(n_samples)]) for j in range(n_samples)]
        for j in range(n_samples):
            for i in range(n_samples):
                tmp1[i][j] = tmp1[i][j] - sum_tmp_cols1[j] 
                tmp2[i][j] = tmp2[i][j] - sum_tmp_cols2[j]        

        """
        dA = np.diag(tmp).copy()
        """
        dA1 = [tmp1[i][i] for i in range(n_samples)]
        dA2 = [tmp2[i][i] for i in range(n_samples)]


        """
        tmp.clip(0, np.inf, tmp)
        """
        for i in range(n_samples):
            for j in range(n_samples):
                tmp1[i][j] = If(tmp1[i][j] > 0, tmp1[i][j], 0)
                tmp2[i][j] = If(tmp2[i][j] > 0, tmp2[i][j], 0)
        """
        tmp.flat[:: n_samples + 1] = dA
        """
        for i in range(n_samples):
            tmp1[i][i] = dA1[i]
            tmp2[i][i] = dA2[i]

        """
        # # Damping
        # tmp *= 1 - damping
        # A *= damping
        # A -= tmp
        """
        for i in range(n_samples):
            for j in range(n_samples):
                tmp1[i][j] = tmp1[i][j] * (1-damping)
                tmp2[i][j] = tmp2[i][j] * (1-damping)
                A1[i][j] = A1[i][j] * damping
                A2[i][j] = A2[i][j] * damping
                A1[i][j] = A1[i][j] - tmp1[i][j]
                A2[i][j] = A2[i][j] - tmp2[i][j]

        # # Check for convergence
        """
        E = (np.diag(A) + np.diag(R)) > 0
        """
        E1 = [Bool(f'E1_{i}') for i in range(n_samples)]
        E2 = [Bool(f'E2_{i}') for i in range(n_samples)]
        for i in range(n_samples):
            diag_sum1 = A1[i][i] + R1[i][i]
            diag_sum2 = A2[i][i] + R2[i][i]
            s.add(E1[i] == (diag_sum1 > 0))
            s.add(E2[i] == (diag_sum2 > 0))
        """
        e[:, it % convergence_iter] = E
        """
        for i in range(n_samples):
            e1[i][it % convergence_iter] = E1[i]
            e2[i][it % convergence_iter] = E2[i]
        """
        K = np.sum(E, axis=0)
        """
        K1 = Sum([If(E1[i], 1, 0) for i in range(n_samples)])
        K2 = Sum([If(E2[i], 1, 0) for i in range(n_samples)])
        
    
        
        # if it >= convergence_iter:
        #     se = np.sum(e, axis=1)
        #     unconverged = np.sum((se == convergence_iter) + (se == 0)) != n_samples
        #     if (not unconverged and (K > 0)) or (it == max_iter):
        #         never_converged = False
        #         break

        # never_converged = Bool('never_converged')
        # never_converged = True

        # if it >= convergence_iter:
        #     # se = np.sum(e, axis=1)
        #     se = [Sum([If(e[i][j], 1, 0) for j in range(convergence_iter)]) for i in range(n_samples)]
            
        #     # unconverged = np.sum((se == convergence_iter) + (se == 0)) != n_samples
        #     unconverged_conditions = [Or(se[i] == convergence_iter, se[i] == 0) for i in range(n_samples)]
        #     unconverged_count = Sum([If(cond, 1, 0) for cond in unconverged_conditions])
        #     unconverged = unconverged_count != n_samples
            
        #     # Check the break condition
        #     if (not unconverged and K > 0) or it == max_iter - 1:
        #         s.add(never_converged == False)
        #         break

    """
    I = np.flatnonzero(E)
    K = I.size
    """
    I1 = [i for i in range(n_samples) if E1[i]]
    I2 = [i for i in range(n_samples) if E2[i]]
    K1 = len(I1)
    K2 = len(I2)
    
    solver.add(K1 != K2)

    
    # """
    # if K > 0:
    #     c = np.argmax(S[:, I], axis=1)
    #     c[I] = np.arange(K)  # Identify clusters
    #     # Refine the final set of exemplars and clusters and return results
    #     for k in range(K):
    #         ii = np.where(c == k)[0]
    #         j = np.argmax(np.sum(S[ii[:, np.newaxis], ii], axis=0))
    #         I[k] = ii[j]

    #     c = np.argmax(S[:, I], axis=1)
    #     c[I] = np.arange(K)
    #     labels = I[c]
    #     # Reduce labels to a sorted, gapless, list
    #     cluster_centers_indices = np.unique(labels)
    #     labels = np.searchsorted(cluster_centers_indices, labels)
    # """
    # s.add(And(K1 > 0, K2 > 0))
    # c = [Int(f'c_{i}') for i in range(n)]
    
    # for i in range(n):
    #     max_value = Int(f'max_value_{i}')
    #     max_index = Int(f'max_index_{i}')
    #     s.add(max_value == Max([S[i][I[k]] for k in range(K)]))
    #     s.add(Or([And(max_index == k, S[i][I[k]] == max_value) for k in range(K)]))
    #     s.add(c[i] == max_index)
        
    # for k in range(K):
    #     s.add(c[I[k]] == k)
    
    # for k in range(K):
    #     ii = [i for i in range(n) if s.model().eval(c[i]).as_long() == k]
    #     if ii:
    #         max_sum_index = Int(f'max_sum_index_{k}')
    #         sums = [Sum([S[ii[j]][ii[l]] for l in range(len(ii))]) for j in range(len(ii))]
    #         max_sum = Max(sums)
    #         s.add(Or([And(max_sum_index == j, sums[j] == max_sum) for j in range(len(ii))]))
    #         s.add(I[k] == ii[max_sum_index])
    
    # # Update c based on the new I
    # for i in range(n):
    #     max_value = Int(f'max_value_{i}_final')
    #     max_index = Int(f'max_index_{i}_final')
    #     s.add(max_value == Max([S[i][I[k]] for k in range(K)]))
    #     s.add(Or([And(max_index == k, S[i][I[k]] == max_value) for k in range(K)]))
    #     s.add(c[i] == max_index)
    
    # # Constraints for c[I] = np.arange(K) again
    # for k in range(K):
    #     s.add(c[I[k]] == k)
    
    # # Calculate labels
    # labels = [Int(f'label_{i}') for i in range(n)]
    # for i in range(n):
    #     s.add(labels[i] == I[c[i]])
    
    # # Constraints to reduce labels to a sorted, gapless list
    # cluster_centers_indices = list(set(s.model().eval(label).as_long() for label in labels))
    # cluster_centers_indices.sort()
    
    # # Adjust labels to be gapless
    # for i in range(n):
    #     for idx, center in enumerate(cluster_centers_indices):
    #         s.add(Implies(labels[i] == center, labels[i] == idx))
    
    
    # s.add(Or([S1[i][j] != S2[i][j] for i in range(n_samples) for j in range(n_samples)]))

    # total_S = Sum([S[i][j] for i in range(n_samples) for j in range(n_samples)])
    # s.add(total_S == 0)

    if s.check() == sat:
        print("Sat: True")
        m = s.model()
        result_X = np.array([[m.evaluate(X[i][j]).as_decimal(5) for j in range(dimension)] for i in range(n_samples)])
        print(result_X)
    else:
        print("Sat: False")

funct(15, 15, 200, 15, 0.5)




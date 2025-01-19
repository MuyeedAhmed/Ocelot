from z3 import *

def split(X, rows, thr):
    left = [Real(f'left_{i}') for i in range(rows)]
    right = [Real(f'right_{i}') for i in range(rows)]
    for i in range(rows):
        left[i] = If(X[i] < thr, 1, 0)
        right[i] = If(X[i] >= thr, 1, 0)
        



def IF():
    rows = 5
    solver = Solver()

    X = [Real(f'X_{i}') for i in range(rows)]
    solver.add(X[0] > 0)
    for i in range(rows - 1):
        solver.add(X[i] < X[i + 1])

    thr = [Real(f'thr_{i}') for i in range(rows-1)]
    for i in range(rows - 1):
        solver.add(thr[i] > X[i], thr[i] < X[i + 1])
    
    """ Run 1"""
    split_thr1 = [[Real(f'split_thr1_{i}_{j}') for i in range(rows)] for j in range(rows-1)]
    depth_run_1 = [[Int(f'depth_run_1_{i}_{j}') for i in range(rows)] for j in range(rows-1)]

    iter = 0
    for j in range(rows - 1):
    # for j in range(rows - 2, -1, -1):
        if iter == 0:
            for i in range(rows):
                solver.add(If(X[i] < thr[j], split_thr1[iter][i] == -1*thr[j], split_thr1[iter][i] == thr[j]))
                solver.add(If(X[i] < thr[j], depth_run_1[iter][i] == 1, depth_run_1[iter][i] == 1))

            iter+=1
            continue
        
        min_t_if_chain = X[0]
        for i in range(1, rows):
            min_t_if_chain = If(And(X[i] < thr[j], X[i] >= min_t_if_chain), X[i], min_t_if_chain)
        min_t = Real(f'min_t_{iter}')
        solver.add(min_t == min_t_if_chain)
        
        min_value = Real(f"min_value_{iter}")
        for i in range(rows):
            solver.add(Implies(X[i] == min_t, min_value == split_thr1[iter-1][i]))    

        # if solver.check() == sat:
        #     m1 = solver.model()
        #     min_t_value = m1.eval(min_t, model_completion=True)
        #     min_v_value = m1.eval(min_value, model_completion=True)

        #     print("Min t", min_t_value.as_decimal(3))
        #     print("Min v", min_v_value.as_decimal(3))

        for i in range(rows):
            solver.add(split_thr1[iter][i] == If(X[i] < thr[j], 
                                            If(min_value == split_thr1[iter-1][i], -1*thr[j], split_thr1[iter-1][i]), 
                                            If(min_value == split_thr1[iter-1][i], thr[j], split_thr1[iter-1][i])))
            solver.add(depth_run_1[iter][i] == If(X[i] < thr[j], 
                                            If(min_value == split_thr1[iter-1][i], depth_run_1[iter-1][i]+1, depth_run_1[iter-1][i]), 
                                            If(min_value == split_thr1[iter-1][i], depth_run_1[iter-1][i]+1, depth_run_1[iter-1][i])))
        iter += 1

    depth_1 = depth_run_1[-1]
    
    """ Run 2"""
    split_thr2 = [[Real(f'split_thr2_{i}_{j}') for i in range(rows)] for j in range(rows-1)]
    depth_run_2 = [[Int(f'depth_run_2_{i}_{j}') for i in range(rows)] for j in range(rows-1)]

    iter = 0
    # for j in range(rows - 1):
    for j in range(rows - 2, -1, -1):
        if iter == 0:
            for i in range(rows):
                solver.add(If(X[i] < thr[j], split_thr2[iter][i] == -1*thr[j], split_thr2[iter][i] == thr[j]))
                solver.add(If(X[i] < thr[j], depth_run_2[iter][i] == 1, depth_run_2[iter][i] == 1))

            iter+=1
            continue
        
        min_t_if_chain = X[0]
        for i in range(1, rows):
            min_t_if_chain = If(And(X[i] < thr[j], X[i] >= min_t_if_chain), X[i], min_t_if_chain)
        min_t = Real(f'min_t_2_{iter}')
        solver.add(min_t == min_t_if_chain)
        
        min_value = Real(f"min_value_2_{iter}")
        for i in range(rows):
            solver.add(Implies(X[i] == min_t, min_value == split_thr2[iter-1][i]))    

        # if solver.check() == sat:
        #     m1 = solver.model()
        #     min_t_value = m1.eval(min_t, model_completion=True)
        #     min_v_value = m1.eval(min_value, model_completion=True)

        #     print("Min t", min_t_value.as_decimal(3))
        #     print("Min v", min_v_value.as_decimal(3))

        for i in range(rows):
            solver.add(split_thr2[iter][i] == If(X[i] < thr[j], 
                                            If(min_value == split_thr2[iter-1][i], -1*thr[j], split_thr2[iter-1][i]), 
                                            If(min_value == split_thr2[iter-1][i], thr[j], split_thr2[iter-1][i])))
            solver.add(depth_run_2[iter][i] == If(X[i] < thr[j], 
                                            If(min_value == split_thr2[iter-1][i], depth_run_2[iter-1][i]+1, depth_run_2[iter-1][i]), 
                                            If(min_value == split_thr2[iter-1][i], depth_run_2[iter-1][i]+1, depth_run_2[iter-1][i])))
        iter += 1

    depth_1 = depth_run_1[-1]
    depth_2 = depth_run_2[-1]
    



    solver.add(Or([depth_1[i] != depth_2[i] for i in range(rows)]))

    if solver.check() == sat:
        model = solver.model()
        
        X_result = [model[x].as_decimal(3) for x in X]
        print("X:", X_result)
        
        thr_result = [model[t].as_decimal(3) for t in thr]
        print("thr:", thr_result)          
        
        split_thr1_result = [[model[split_thr1[j][i]].as_decimal(3) for i in range(rows)] for j in range(rows-1)]
        print(split_thr1_result)

        depth_run_1_result = [[model[depth_run_1[j][i]] for i in range(rows)] for j in range(rows-1)]
        print(depth_run_1_result)

        depth_1_result = [model[s1].as_long() for s1 in depth_1]
        print("Depth 1:", depth_1_result)      

        depth_2_result = [model[s2].as_long() for s2 in depth_2]
        print("Depth 1:", depth_2_result)          
        # R2_result = [model[s2].as_long() for s2 in Score_r2_abs]
        # print("R2:", R2_result)          
        
    else:
        print("No solution")

IF()

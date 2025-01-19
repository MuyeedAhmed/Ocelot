from z3 import *

def IF():
    rows = 5
    solver = Solver()

    X = [Real(f'X_{i}') for i in range(rows)]
    for i in range(rows - 1):
        solver.add(X[i] < X[i + 1])

    thr = [Real(f'thr_{i}') for i in range(rows-1)]
    for i in range(rows - 1):
        solver.add(thr[i] > X[i], thr[i] < X[i + 1])

    """ Run 1"""
    Score_r1 = [Real(f'Score_r1_{i}') for i in range(rows)]
    for i in range(rows):
        solver.add(Score_r1[i] == 0)
    depth = 1
    for j in range(rows - 1):
        left_size = Sum([If(X[i] < thr[j], 1, 0) for i in range(rows)])
        right_size = Sum([If(X[i] >= thr[j], 1, 0) for i in range(rows)])

        updated_rank1 = [Real(f'updated_rank1_{i}_{j}') for i in range(rows)]

        for i in range(rows):
            solver.add(updated_rank1[i] == If(X[i] < thr[j], Score_r1[i] + left_size*depth*-1, Score_r1[i] + right_size*depth))
        depth += 1
        Score_r1 = updated_rank1
    
    Score_r1_abs = [Real(f'Score_r1_abs_{i}') for i in range(rows)]
    for i in range(rows):
        solver.add(Score_r1_abs[i] == If(Score_r1[i] < 0, Score_r1[i]*-1, Score_r1[i]))

    """ Run 2"""
    Score_r2 = [Real(f'Score_r2_{i}') for i in range(rows)]
    for i in range(rows):
        solver.add(Score_r2[i] == 0)
    depth = 1
    for j in range(rows - 2, -1, -1):
        left_size = Sum([If(X[i] < thr[j], 1, 0) for i in range(rows)])
        right_size = Sum([If(X[i] >= thr[j], 1, 0) for i in range(rows)])

        updated_rank2 = [Real(f'updated_rank2_{i}_{j}') for i in range(rows)]

        for i in range(rows):
            solver.add(updated_rank2[i] == If(X[i] < thr[j], Score_r2[i] + left_size*depth*-1, Score_r2[i] + right_size*depth))
        depth += 1
        Score_r2 = updated_rank2

    Score_r2_abs = [Real(f'Score_r2_abs_{i}') for i in range(rows)]
    for i in range(rows):
        solver.add(Score_r2_abs[i] == If(Score_r2[i] < 0, Score_r2[i]*-1, Score_r2[i]))

    solver.add(Or([Score_r1_abs[i] != Score_r2_abs[i] for i in range(rows)]))

    if solver.check() == sat:
        model = solver.model()
        
        X_result = [model[x].as_decimal(3) for x in X]
        print("X:", X_result)
        
        thr_result = [model[t].as_decimal(3) for t in thr]
        print("thr:", thr_result)          
        
        R1_result = [model[s1].as_long() for s1 in Score_r1_abs]
        print("R1:", R1_result)          
        R2_result = [model[s2].as_long() for s2 in Score_r2_abs]
        print("R2:", R2_result)          
        
    else:
        print("No solution")

IF()

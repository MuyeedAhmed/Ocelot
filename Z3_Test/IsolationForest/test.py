from z3 import *

def RunIF(solver, X, rows, columns, n_trees, start, end):
    Rank = [[Int(f'Rank_{i}_{it}') for it in range(n_trees)] for i in range(rows)]
    rank_accumulated = [Int(f'Rank_accumulated_{i}') for i in range(rows)]

    for i in range(rows):
        for it in range(n_trees):
            solver.add(Rank[i][it] == 0)

    for it in range(n_trees):
        # solver.push()
        thr = [Real(f'thr_{i}_{it}') for i in range(rows-1)]
        for j in range(rows-1):
            solver.add(thr[j] >= start, thr[j] <= end)

        for i in range(rows):
            rank_expr = Sum([If(X[i] > thr[j], 1, -1) for j in range(rows-1)])
            updated_rank = Int(f'Updated_Rank_Expr_{i}_{it}')
            solver.add(updated_rank == Rank[i][it] + rank_expr)
            Rank[i][it] = updated_rank

        # solver.pop()

    for i in range(rows):
        solver.add(rank_accumulated[i] == sum([Rank[i][it] for it in range(n_trees)]))

    return rank_accumulated

def IF(rows, columns, n_trees):
    solver = Solver()

    X = [Real(f'X_{i}') for i in range(rows)]
    for i in range(rows):
        solver.add(X[i] >= 1, X[i] <= 10)
    solver.add(X[1] != X[2])

    run1 = RunIF(solver, X, rows, columns, n_trees, 3, 5)
    run2 = RunIF(solver, X, rows, columns, n_trees, 5, 9)

    solver.push()
    solver.add(Or([run1[i] != run2[i] for i in range(rows)]))

    if solver.check() == sat:
        model = solver.model()
        print("X Values:")
        for i in range(rows):
            print(f"  X[{i}] = {model[X[i]]}")

        print("Run 1 Results:")
        for i in range(rows):
            print(f"  Rank[{i}] = {model[run1[i]]}")
        
        print("Run 2 Results:")
        for i in range(rows):
            print(f"  Rank[{i}] = {model[run2[i]]}")
    else:
        print("False")
    solver.pop()

IF(4, 1, 10)

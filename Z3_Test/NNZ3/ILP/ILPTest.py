from pulp import LpMaximize, LpProblem, LpVariable, lpSum, LpBinary

model = LpProblem(name="binary-output-lp", sense=LpMaximize)

x1 = LpVariable(name="x1", lowBound=0, cat="Continuous")
x2 = LpVariable(name="x2", lowBound=0, cat="Continuous")
y1 = LpVariable(name="y1", cat=LpBinary)
y2 = LpVariable(name="y2", cat=LpBinary)

model += lpSum([5 * x1, 4 * x2]), "Total Profit"

model += (2 * x1 + 3 * x2 <= 10), "Machine 1 Capacity"
model += (4 * x1 + x2 <= 8), "Machine 2 Capacity"
model += (x1 <= 5 * y1), "Binary Constraint for x1"
model += (x2 <= 4 * y2), "Binary Constraint for x2"

model.solve()

print(f"Status: {model.status}")
print(f"x1 (Units of P1 produced): {x1.varValue}")
print(f"x2 (Units of P2 produced): {x2.varValue}")
print(f"y1 (Is P1 produced?): {y1.varValue}")
print(f"y2 (Is P2 produced?): {y2.varValue}")
print(f"Total Profit: {model.objective.value()}")

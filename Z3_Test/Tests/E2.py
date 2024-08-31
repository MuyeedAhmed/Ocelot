from z3 import *

# Use I as an alias for IntSort()
I = IntSort()
# A is an array from integer to integer
A = Array('A', I, I)
x = Int('x')
print (A[x])
print (Select(A, x))
print (Store(A, x, 10))
print (simplify(Select(Store(A, 2, x+1), 2)))

# x = Int('x')
# print ((x + 1).hash())
# print ((1 + x).hash())
# print (x.sort().hash())

# x, y = Ints('x y')
# f    = Function('f', IntSort(), IntSort(), IntSort())
# g    = Function('g', IntSort(), IntSort())
# n    = f(f(g(x), g(g(x))), g(g(y)))
# print (n)
# # substitute g(g(x)) with y and g(y) with x + 1
# print (substitute(n, (g(g(x)), y), (g(y), x + 1)))
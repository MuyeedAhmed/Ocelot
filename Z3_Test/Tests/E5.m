syms x y z

expr = (x^2 - y^2) / (x - y) + sin(x)^2 + cos(x)^2 + exp(x)*exp(-x);

simplifiedExpr = simplify(expr);
disp(expr);
disp(simplifiedExpr);

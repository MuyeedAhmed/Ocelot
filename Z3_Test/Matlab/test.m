function test()
    nonlcon = @(vars) deal([], vars(1)^2 + vars(2)^2+1); 
    initial_guess = [1; 1];
    
    A = [];
    b = [];
    Aeq = [];
    beq = [];
    lb = [];
    ub = [];
    
    objective = @(vars) 0;
    
    options = optimoptions('fmincon', 'Display', 'iter', 'Algorithm', 'sqp');
    
    [solution, fval, exitflag, output] = fmincon(objective, initial_guess, A, b, Aeq, beq, lb, ub, nonlcon, options);
    
    if exitflag <= 0
        disp('Unsat');
    else
        disp('Sat');
    end
end


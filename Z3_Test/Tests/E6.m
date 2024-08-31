function E6(n)
    initial_guesses = 0.5 * ones(3*n, 1);
    objFun = @(vars) 0;
    nonlcon = @(vars) nonlinear_constraints(vars, n);
    options = optimoptions('fmincon', 'Display', 'iter', 'Algorithm', 'sqp', ...
        'StepTolerance', 1e-12, 'ConstraintTolerance', 1e-6, 'OptimalityTolerance', 1e-6);
    
    [solution, ~, exitflag] = fmincon(objFun, initial_guesses, [], [], [], [], [], [], nonlcon, options);
    
    if exitflag > 0
        fprintf('Sat\n');
        disp('Solution:');
        disp(solution);
    else
        fprintf('Unsat\n');
    end
end

function [c, ceq] = nonlinear_constraints(vars, n)
    x = vars(1:n);
    y = vars(n+1:2*n);
    z = vars(2*n+1:3*n);
    c = [];
    ceq = [];
    
    % x(i)^2 + y(i)^2 + z(i)^2 == 1
    for i = 1:n
        ceq = [ceq; x(i)^2 + y(i)^2 + z(i)^2 - 1];
    end
    
    % x(i)^3 + y(i)^3 == z(i)^3
    for i = 1:n
        ceq = [ceq; x(i)^3 + y(i)^3 - z(i)^3];
    end
    
    % x(i) + y(j) > 1 for i != j
    for i = 1:n
        for j = i+1:n
            c = [c; 1 - (x(i) + y(j))];
        end
    end
    
    % z(i) - x(j) < 0.5 for i != j
    for i = 1:n
        for j = i+1:n
            c = [c; (z(i) - x(j)) - 0.5];
        end
    end
    
    % Sum(x(i)*y(i) + z(i)) == n/2
    ceq = [ceq; sum(x .* y + z) - n/2];
end
